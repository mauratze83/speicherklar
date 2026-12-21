/* Speicherklar Pro – Kauf und Freischaltung über Stripe Checkout (Manuel ist Verkäufer, Stripe nur Zahlungsdienst).
   Läuft als Cloudflare Worker. Der Lizenzschlüssel enthält die Stripe-Checkout-ID und eine Signatur.

   POST /checkout  {}                  → { url }            Bezahlseite (Einführungs- oder Normalpreis nach Datum)
   POST /verify    { session, device } → { key, email }     nach dem Kauf: bezahlt? Schlüssel ausgeben, Gerät eintragen, Mail auslösen
   POST /validate  { key, device }     → { ok, email, until } Schlüssel prüfen: Signatur, bezahlt, nicht erstattet, nicht gesperrt, nicht abgelaufen, Gerätelimit
   POST /recover   { email }           → { ok }             Schlüssel noch einmal per Mail an diese Adresse (Antwort verrät nichts)

   Bewertungen (seit 09.12.2026 auch für Rechner und kostenlose Ampel; erst nach Freigabe durch Manuel sichtbar):
   POST /review/status { key }                         → { can, done }    darf dieser Schlüssel bewerten? schon bewertet?
   POST /review        { key, stars, text, name, ok }  → { ok }           Käufer: Bewertung zu Speicherklar Pro speichern, Status "offen", eine je Kauf
   POST /review        { art, stars, text, name, ok, hp, ms } → { ok }   art "rechner" oder "ampel", ohne Schlüssel. Text ist freiwillig:
                       ohne Text zählen nur die Sterne in stat:bew:JJJJ-MM (nie öffentlich), mit Text Bewertung rev:f-<rid> mit Status "offen".
                       Spam-Schutz: hp (verstecktes Feld) muss leer sein, ms (Zeit seit Formularanfang) mindestens MIN_MS,
                       höchstens FREE_PER_IP je Tag und Anschluss (Hash der IP-Adresse, 1 Tag gespeichert), höchstens FREE_PER_DAY insgesamt"
   POST /wunsch        { ort }                         → { ok }           Klick „Upload würde ich nutzen“ (ort pro/rechner/start), nur Zähler stat:upl:JJJJ-MM
   POST /reviews       {}                              → { reviews: [..], offen } freigegebene Bewertungen (ohne Kauf-ID) und Zahl der offenen; liest der Workflow "Bewertungen" und der Umsatz-Review
   POST /admin/reviews {}            + Authorization: Bearer REVIEW_ADMIN_KEY → { reviews: [..] } alle Bewertungen mit Status
   POST /admin/review  { rid, status } + Authorization                         → { ok, build }  "frei" oder "ab"; startet den Workflow "Bewertungen"

   Laufzeit: ACCESS_DAYS Tage ab der ersten Freischaltung (activatedAt, gesetzt beim ersten /verify oder /validate).
   Danach antwortet /validate mit 410 { error: "expired", until }. Der PDF-Bericht des Käufers bleibt davon unberührt.

   KV LICENSES:  "lic:<checkout-id>" → { devices: [..], email: "m•••@gmx.de", mailed: true, blocked: false,
                                         activatedAt: "2026-12-03T10:00:00.000Z", until: "2027-06-30" (optional) }
                 "rec:<email>:<tag>" → Zähler gegen Missbrauch von /recover
                 "rev:<checkout-id>" → { rid, art: "pro", stars, text, name, date: "2026-11-24", status: "offen"|"frei"|"ab", decided }  (text "" = nur Sterne)
                 "rev:f-<rid>"       → { rid, art: "rechner"|"ampel", stars, text, name, date, status, decided }
                 "stat:bew:<JJJJ-MM>" → { rechner: { n, sum }, ampel: { n, sum } }   Sterne ohne Text von Rechner und Ampel
                 "rl:<hash>"         → Zähler je Anschluss und Tag (Hash aus IP, Datum und LICENSE_SECRET), "rlday:<datum>" → Zähler je Tag
   Sperren: im Cloudflare-Dashboard unter Workers KV den Eintrag lic:<checkout-id> öffnen und "blocked": true setzen.
   Verlängern: dort "until": "JJJJ-MM-TT" setzen (letzter gültiger Tag); das ersetzt das berechnete Ende.

   Variablen (wrangler.toml): SITE, ALLOWED_ORIGINS, PRICE_INTRO, PRICE_REGULAR, INTRO_UNTIL, STRIPE_VERSION, MAX_DEVICES, ACCESS_DAYS, ML_GROUP_BUYERS, ML_GROUP_RESEND
   Geheimnisse: STRIPE_SECRET_KEY, LICENSE_SECRET, MAILERLITE_API_KEY (ohne diesen wird keine Mail verschickt),
                REVIEW_ADMIN_KEY (ohne: Freigabe-Endpunkte antworten 404), GH_DISPATCH_TOKEN (ohne: Freigabe klappt, Website wird aber nicht neu gebaut) */

const enc = new TextEncoder();

function cors(req, env) {
  const origin = req.headers.get("Origin") || "";
  const allowed = (env.ALLOWED_ORIGINS || env.SITE).split(",").map((s) => s.trim());
  return {
    "Access-Control-Allow-Origin": allowed.includes(origin) ? origin : allowed[0],
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type, Authorization",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}
const json = (req, env, body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors(req, env) } });

async function stripe(env, method, path, params) {
  const headers = { Authorization: `Bearer ${env.STRIPE_SECRET_KEY}` };
  if (env.STRIPE_VERSION) headers["Stripe-Version"] = env.STRIPE_VERSION;
  let url = `https://api.stripe.com/v1/${path}`, body;
  if (params) {
    const form = new URLSearchParams(params).toString();
    if (method === "GET") url += `?${form}`;
    else { body = form; headers["Content-Type"] = "application/x-www-form-urlencoded"; }
  }
  const r = await fetch(url, { method, headers, body });
  const data = await r.json();
  if (!r.ok) throw Object.assign(new Error(data.error?.message || `Stripe ${r.status}`), { status: r.status });
  return data;
}

async function sign(env, text) {
  const key = await crypto.subtle.importKey("raw", enc.encode(env.LICENSE_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(text)));
  return btoa(String.fromCharCode(...mac.slice(0, 12))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
const makeKey = async (env, sessionId) => `SK.${sessionId}.${await sign(env, sessionId)}`;
// Freischlüssel (z. B. Familie und Freunde): gelten ohne Kauf, ohne Gerätelimit und ohne Ablauf.
// Im Repo steht nur der SHA-256-Hash (FREE_KEYS in wrangler.toml). Sperren: Hash dort löschen und pushen.
async function isFreeKey(env, key) {
  const list = String(env.FREE_KEYS || "").split(",").map((x) => x.trim()).filter(Boolean);
  if (!list.length || !key) return false;
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(String(key).trim()));
  const hex = [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
  return list.includes(hex);
}
// Testschlüssel (seit 15.12.2026, z. B. für Forennutzer gegen Feedback): ohne Kauf, aber wie gekaufte
// mit Gerätelimit (MAX_DEVICES) und Laufzeit (ACCESS_DAYS ab erster Freischaltung). Im Repo nur der SHA-256-Hash
// (TEST_KEYS in wrangler.toml). Liefert die KV-ID "test-<Hash-Anfang>" oder null. Bewerten können sie nicht.
async function testKeyId(env, key) {
  const list = String(env.TEST_KEYS || "").split(",").map((x) => x.trim()).filter(Boolean);
  if (!list.length || !key) return null;
  const hex = await sha(String(key).trim());
  return list.includes(hex) ? `test-${hex.slice(0, 16)}` : null;
}
// Für /freigabe/: Stand der Testschlüssel in der Reihenfolge von TEST_KEYS (Nr. 1, 2, …), ohne Schlüssel und Geräte-IDs
async function testStats(env) {
  const list = String(env.TEST_KEYS || "").split(",").map((x) => x.trim()).filter(Boolean);
  const out = [];
  for (let i = 0; i < list.length; i++) {
    const lic = env.LICENSES ? await env.LICENSES.get(`lic:test-${list[i].slice(0, 16)}`, "json") : null;
    if (!lic || !lic.activatedAt) { out.push({ nr: i + 1, aktiviert: "", geraete: 0, bis: "" }); continue; }
    out.push({ nr: i + 1, aktiviert: lic.activatedAt.slice(0, 10), geraete: (lic.devices || []).length, bis: access(env, { ...lic }) });
  }
  return out;
}
async function parseKey(env, key) {
  const m = /^SK\.(cs_[A-Za-z0-9_]+)\.([A-Za-z0-9_-]{16})$/.exec(String(key || "").trim());
  if (!m) return null;
  return (await sign(env, m[1])) === m[2] ? m[1] : null;
}

// m•••@gmx.de: erkennbar für den Käufer, für andere nicht vollständig lesbar
function maskEmail(e) {
  const [u, d] = String(e || "").split("@");
  return u && d ? `${u[0]}•••@${d}` : "";
}
const validDevice = (d) => /^[A-Za-z0-9-]{8,64}$/.test(String(d || ""));

// Bezahlt, nicht erstattet und ohne Rückbuchung (Streitfall)? Liefert auch die Käufer-Adresse.
async function paidSession(env, id) {
  let s;
  try { s = await stripe(env, "GET", `checkout/sessions/${encodeURIComponent(id)}`, { "expand[]": "payment_intent.latest_charge" }); }
  catch (e) { if (e.status === 404) return { ok: false, reason: "unknown" }; throw e; }
  if (s.payment_status !== "paid") return { ok: false, reason: "unpaid" };
  const charge = s.payment_intent && s.payment_intent.latest_charge;
  if (charge && (charge.refunded || charge.disputed)) return { ok: false, reason: "refunded" };
  return { ok: true, email: (s.customer_details && s.customer_details.email) || "" };
}

async function getLic(env, id) {
  if (!env.LICENSES) return { devices: [] };
  return (await env.LICENSES.get(`lic:${id}`, "json")) || { devices: [] };
}
const putLic = (env, id, lic) => env.LICENSES ? env.LICENSES.put(`lic:${id}`, JSON.stringify(lic)) : null;

// Gerät eintragen, solange das Limit nicht erreicht ist
function admit(env, lic, device) {
  const max = Number(env.MAX_DEVICES || 3);
  if (lic.blocked) return "blocked";
  if (!validDevice(device) || lic.devices.includes(device)) return "ok";
  if (lic.devices.length >= max) return "limit";
  lic.devices.push(device); lic.changed = true;
  return "ok";
}

// MailerLite: Käufer mit Schlüssel in eine Gruppe eintragen; die Automatisierung dort verschickt die Mail
async function mailKey(env, email, key, group) {
  if (!env.MAILERLITE_API_KEY || !group || !email) return false;
  const h = { Authorization: `Bearer ${env.MAILERLITE_API_KEY}`, "Content-Type": "application/json", Accept: "application/json" };
  const r = await fetch("https://connect.mailerlite.com/api/subscribers", { method: "POST", headers: h, body: JSON.stringify({ email, fields: { lizenz: key } }) });
  if (!r.ok) return false;
  const sub = (await r.json()).data;
  // Erst austragen, dann eintragen: so startet die Automatisierung auch beim zweiten Mal
  await fetch(`https://connect.mailerlite.com/api/subscribers/${sub.id}/groups/${group}`, { method: "DELETE", headers: h });
  const g = await fetch(`https://connect.mailerlite.com/api/subscribers/${sub.id}/groups/${group}`, { method: "POST", headers: h });
  return g.ok;
}

const today = () => new Date().toISOString().slice(0, 10);

// Laufzeit ab der ersten Freischaltung. Setzt activatedAt beim ersten Aufruf und liefert den letzten gültigen Tag (JJJJ-MM-TT).
function access(env, lic) {
  if (!lic.activatedAt) { lic.activatedAt = new Date().toISOString(); lic.changed = true; }
  if (lic.until) return lic.until;
  const days = Number(env.ACCESS_DAYS || 90);
  return new Date(Date.parse(lic.activatedAt) + (days - 1) * 86400000).toISOString().slice(0, 10);
}

// ---------- Bewertungen ----------
const REVIEW_MIN = 20, REVIEW_MAX = 1000, NAME_MAX = 40;
const sha = async (t) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", enc.encode(String(t))))].map((b) => b.toString(16).padStart(2, "0")).join("");
// Admin-Schlüssel vergleichen (über Hashes, damit die Laufzeit nichts verrät)
async function isAdmin(req, env) {
  const m = /^Bearer (.+)$/.exec(req.headers.get("Authorization") || "");
  return !!(env.REVIEW_ADMIN_KEY && m && (await sha(m[1])) === (await sha(env.REVIEW_ADMIN_KEY)));
}
// Darf dieser Schlüssel bewerten? Nur gekaufte, bezahlte, nicht erstattete und nicht gesperrte Schlüssel; Freischlüssel nicht.
async function reviewer(env, key) {
  const id = await parseKey(env, key);
  if (!id) return { ok: false, reason: "unknown" };
  const p = await paidSession(env, id);
  if (!p.ok) return { ok: false, reason: p.reason };
  const lic = await getLic(env, id);
  if (lic.blocked) return { ok: false, reason: "blocked" };
  return { ok: true, id };
}
// Text ist freiwillig (seit 09.12.2026): ohne Text zählen nur die Sterne, Name und Einwilligung entfallen dann.
function cleanReview(body) {
  const stars = Number(body.stars), text = String(body.text || "").replace(/\r/g, "").replace(/\n{3,}/g, "\n\n").trim();
  const name = String(body.name || "").replace(/\s+/g, " ").trim();
  if (!Number.isInteger(stars) || stars < 1 || stars > 5) return { error: "Bitte wähl 1 bis 5 Sterne." };
  if (!text) return { stars, text: "", name: "" };
  if (text.length < REVIEW_MIN) return { error: `Bitte schreib mindestens ${REVIEW_MIN} Zeichen.` };
  if (text.length > REVIEW_MAX) return { error: `Bitte höchstens ${REVIEW_MAX} Zeichen.` };
  if (name.length > NAME_MAX) return { error: `Der Name darf höchstens ${NAME_MAX} Zeichen haben.` };
  // Keine Links und keine Mailadressen: gegen Spam und damit keine Kontaktdaten öffentlich werden
  if (/https?:|www\.|@/i.test(text + " " + name)) return { error: "Bitte ohne Links und Mailadressen." };
  if (body.ok !== true) return { error: "Bitte bestätige, dass ich die Bewertung veröffentlichen darf." };
  return { stars, text, name };
}
const publicReview = (r) => ({ rid: r.rid, art: r.art || "pro", stars: r.stars, text: r.text, name: r.name, date: r.date });
const ARTEN = ["rechner", "ampel"];
const MIN_MS = 3000, FREE_PER_IP = 3, FREE_PER_DAY = 60;
// Zähler mit Grenze; true = Grenze erreicht
async function overLimit(env, k, max) {
  const n = Number((await env.LICENSES.get(k)) || 0);
  if (n >= max) return true;
  await env.LICENSES.put(k, String(n + 1), { expirationTtl: 172800 });
  return false;
}
// Bewertung ohne Kauf (Rechner, kostenlose Ampel). Bots bekommen ein stilles ok, damit sie nicht nachbessern.
async function freeReview(req, env, body) {
  const art = String(body.art);
  const c = cleanReview(body);
  if (c.error) return { s: 400, j: { error: c.error } };
  if (!env.LICENSES) return { s: 500, j: { error: "Speicher fehlt" } };
  if (String(body.hp || "") !== "" || !(Number(body.ms) >= MIN_MS)) return { s: 200, j: { ok: true } };
  const ip = req.headers.get("CF-Connecting-IP") || "";
  if (await overLimit(env, `rl:${await sha(ip + "|" + today() + "|" + env.LICENSE_SECRET)}`, FREE_PER_IP)) return { s: 429, j: { error: "Von diesem Anschluss kamen heute schon mehrere Bewertungen. Bitte versuch es morgen wieder." } };
  if (await overLimit(env, `rlday:${today()}`, FREE_PER_DAY)) return { s: 429, j: { error: "Heute kamen schon sehr viele Bewertungen. Bitte versuch es morgen wieder." } };
  if (!c.text) {
    const k = `stat:bew:${today().slice(0, 7)}`, st = (await env.LICENSES.get(k, "json")) || {};
    const a = st[art] || { n: 0, sum: 0 }; a.n++; a.sum += c.stars; st[art] = a;
    await env.LICENSES.put(k, JSON.stringify(st));
    return { s: 200, j: { ok: true } };
  }
  const rid = [...crypto.getRandomValues(new Uint8Array(6))].map((b) => b.toString(16).padStart(2, "0")).join("");
  await env.LICENSES.put(`rev:f-${rid}`, JSON.stringify({ rid, art, ...c, date: today(), status: "offen" }));
  return { s: 200, j: { ok: true } };
}
// Nachfrage-Test Angebots-Upload (17.12.2026): zählt nur Klicks je Ort und Monat, speichert nichts zur Person
const UPLOAD_ORTE = ["pro", "rechner", "start"], UPLOAD_PER_DAY = 500;
async function uploadWish(env, body) {
  const ort = String(body.ort || "");
  if (!UPLOAD_ORTE.includes(ort)) return { s: 400, j: { error: "Unbekannter Ort" } };
  if (!env.LICENSES) return { s: 500, j: { error: "Speicher fehlt" } };
  if (await overLimit(env, `rlupl:${today()}`, UPLOAD_PER_DAY)) return { s: 200, j: { ok: true } };
  const k = `stat:upl:${today().slice(0, 7)}`, st = (await env.LICENSES.get(k, "json")) || {};
  st[ort] = (st[ort] || 0) + 1;
  await env.LICENSES.put(k, JSON.stringify(st));
  return { s: 200, j: { ok: true } };
}
async function uploadStats(env) {
  if (!env.LICENSES) return [];
  const l = await env.LICENSES.list({ prefix: "stat:upl:" }), out = [];
  for (const k of l.keys) out.push({ monat: k.name.slice(9), ...((await env.LICENSES.get(k.name, "json")) || {}) });
  return out.sort((a, b) => b.monat.localeCompare(a.monat)).slice(0, 12);
}
// Sterne ohne Text von Rechner und Ampel, die letzten 12 Monate (nur für die Freigabeseite)
async function starStats(env) {
  if (!env.LICENSES) return [];
  const l = await env.LICENSES.list({ prefix: "stat:bew:" }), out = [];
  for (const k of l.keys) out.push({ monat: k.name.slice(9), ...((await env.LICENSES.get(k.name, "json")) || {}) });
  return out.sort((a, b) => b.monat.localeCompare(a.monat)).slice(0, 12);
}
async function allReviews(env) {
  if (!env.LICENSES) return [];
  const out = [];
  let cursor;
  do {
    const l = await env.LICENSES.list({ prefix: "rev:", cursor });
    for (const k of l.keys) { const r = await env.LICENSES.get(k.name, "json"); if (r) out.push({ ...r, _k: k.name }); }
    cursor = l.list_complete ? null : l.cursor;
  } while (cursor);
  return out.sort((a, b) => (b.date || "").localeCompare(a.date || ""));
}
// Workflow "Bewertungen" starten: holt die freigegebenen Bewertungen, baut /pro/ neu und veröffentlicht
async function dispatchBuild(env) {
  if (!env.GH_DISPATCH_TOKEN || !env.GH_REPO) return false;
  const r = await fetch(`https://api.github.com/repos/${env.GH_REPO}/actions/workflows/bewertungen.yml/dispatches`, {
    method: "POST",
    headers: { Authorization: `Bearer ${env.GH_DISPATCH_TOKEN}`, Accept: "application/vnd.github+json", "User-Agent": "speicherklar-pro", "Content-Type": "application/json" },
    body: JSON.stringify({ ref: "main" }),
  });
  return r.status === 204;
}

export default {
  async fetch(req, env) {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(req, env) });
    if (req.method !== "POST") return json(req, env, { error: "Nur POST" }, 405);
    const path = new URL(req.url).pathname;
    let body = {};
    try { body = await req.json(); } catch (e) {}
    try {
      if (path === "/checkout") {
        const price = env.PRICE_INTRO && env.INTRO_UNTIL && today() <= env.INTRO_UNTIL ? env.PRICE_INTRO : env.PRICE_REGULAR;
        const s = await stripe(env, "POST", "checkout/sessions", {
          mode: "payment",
          "line_items[0][price]": price,
          "line_items[0][quantity]": "1",
          // Manuel verkauft selbst (Kleinunternehmer, § 19 UStG); Stripe ist nur Zahlungsdienst.
          // Zahlungsarten (Karte, Apple/Google Pay, PayPal) kommen aus den Einstellungen im Stripe-Dashboard.
          // Managed Payments ist im Stripe-Konto Standard, deshalb ausdrücklich aus.
          "managed_payments[enabled]": "false",
          locale: "de",
          submit_type: "pay",
          // Pflicht-Häkchen: sofortige Freischaltung, Widerrufsrecht erlischt (§ 356 Abs. 5 BGB).
          // Braucht im Stripe-Dashboard unter „Öffentliche Details“ die Adresse der AGB.
          "consent_collection[terms_of_service]": "required",
          "custom_text[terms_of_service_acceptance][message]": `Ich möchte, dass Speicherklar Pro sofort freigeschaltet wird, und weiß, dass mein [Widerrufsrecht](${env.SITE}/widerruf.html) damit erlischt. Es gelten die [AGB](${env.SITE}/agb.html).`,
          "custom_text[submit][message]": "Mit „Bezahlen“ bestellst du Speicherklar Pro zahlungspflichtig. Verkäufer ist Manuel Maurer, Krefeld (Kleinunternehmer, keine Umsatzsteuer nach § 19 UStG).",
          success_url: `${env.SITE}/pro/?kauf={CHECKOUT_SESSION_ID}`,
          cancel_url: `${env.SITE}/pro/`,
        });
        return json(req, env, { url: s.url });
      }

      if (path === "/verify") {
        const id = String(body.session || "");
        if (!/^cs_[A-Za-z0-9_]+$/.test(id)) return json(req, env, { error: "Ungültige Kauf-ID" }, 400);
        const p = await paidSession(env, id);
        if (!p.ok) {
          const msg = { unknown: "Diesen Kauf finden wir nicht.", refunded: "Dieser Kauf wurde erstattet.", unpaid: "Die Zahlung ist noch nicht abgeschlossen." }[p.reason];
          return json(req, env, { error: msg }, p.reason === "unknown" ? 404 : 402);
        }
        const key = await makeKey(env, id), lic = await getLic(env, id);
        const st = admit(env, lic, body.device);
        const until = access(env, lic);
        if (!lic.email) { lic.email = maskEmail(p.email); lic.changed = true; }
        if (!lic.mailed && await mailKey(env, p.email, key, env.ML_GROUP_BUYERS)) { lic.mailed = true; lic.changed = true; }
        if (lic.changed) { delete lic.changed; await putLic(env, id, lic); }
        if (st === "blocked") return json(req, env, { error: "Dieser Schlüssel ist gesperrt." }, 410);
        if (today() > until) return json(req, env, { error: "Dieser Schlüssel ist abgelaufen.", until }, 410);
        return json(req, env, { key, email: lic.email, mailed: !!lic.mailed, limit: st === "limit", until });
      }

      if (path === "/validate") {
        if (await isFreeKey(env, body.key)) return json(req, env, { ok: true, email: "" });
        const tid = await testKeyId(env, body.key);
        const id = tid || await parseKey(env, body.key);
        if (!id) return json(req, env, { ok: false, error: "unknown" }, 404);
        const p = tid ? { ok: true, email: "" } : await paidSession(env, id);
        if (!p.ok) return json(req, env, { ok: false, error: p.reason }, p.reason === "unknown" ? 404 : 410);
        const lic = await getLic(env, id);
        const until = access(env, lic);
        // Abgelaufen: kein neues Gerät mehr eintragen
        const st = today() > until ? (lic.blocked ? "blocked" : "expired") : admit(env, lic, body.device);
        if (!lic.email) { lic.email = maskEmail(p.email); lic.changed = true; }
        if (lic.changed) { delete lic.changed; await putLic(env, id, lic); }
        if (st === "blocked") return json(req, env, { ok: false, error: "blocked" }, 410);
        if (st === "expired") return json(req, env, { ok: false, error: "expired", until }, 410);
        if (st === "limit") return json(req, env, { ok: false, error: "limit", max: Number(env.MAX_DEVICES || 3) }, 409);
        return json(req, env, { ok: true, email: lic.email, until });
      }

      if (path === "/recover") {
        const email = String(body.email || "").trim().toLowerCase();
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 200) return json(req, env, { error: "Bitte gib eine gültige E-Mail-Adresse ein." }, 400);
        // höchstens 3 Anfragen pro Adresse und Tag
        if (env.LICENSES) {
          const rk = `rec:${email}:${today()}`, n = Number((await env.LICENSES.get(rk)) || 0);
          if (n >= 3) return json(req, env, { ok: true });
          await env.LICENSES.put(rk, String(n + 1), { expirationTtl: 172800 });
        }
        const list = await stripe(env, "GET", "checkout/sessions", { "customer_details[email]": email, status: "complete", limit: "10" });
        const paid = (list.data || []).filter((s) => s.payment_status === "paid");
        if (paid.length) await mailKey(env, email, await makeKey(env, paid[0].id), env.ML_GROUP_RESEND || env.ML_GROUP_BUYERS);
        return json(req, env, { ok: true });
      }

      if (path === "/review/status") {
        const v = await reviewer(env, body.key);
        if (!v.ok) return json(req, env, { can: false });
        const done = !!(env.LICENSES && await env.LICENSES.get(`rev:${v.id}`));
        return json(req, env, { can: true, done });
      }

      if (path === "/review" && ARTEN.includes(body.art) && !body.key) {
        const r = await freeReview(req, env, body);
        return json(req, env, r.j, r.s);
      }

      if (path === "/wunsch") {
        const r = await uploadWish(env, body);
        return json(req, env, r.j, r.s);
      }

      if (path === "/review") {
        const v = await reviewer(env, body.key);
        if (!v.ok) return json(req, env, { error: "Bewerten kann nur, wer Speicherklar Pro gekauft hat." }, 403);
        const c = cleanReview(body);
        if (c.error) return json(req, env, { error: c.error }, 400);
        if (!env.LICENSES) return json(req, env, { error: "Speicher fehlt" }, 500);
        if (await env.LICENSES.get(`rev:${v.id}`)) return json(req, env, { error: "Zu diesem Kauf gibt es schon eine Bewertung." }, 409);
        const rid = [...crypto.getRandomValues(new Uint8Array(6))].map((b) => b.toString(16).padStart(2, "0")).join("");
        await env.LICENSES.put(`rev:${v.id}`, JSON.stringify({ rid, art: "pro", ...c, date: today(), status: "offen" }));
        return json(req, env, { ok: true });
      }

      if (path === "/reviews") {
        // Nur die Zahl der offenen Bewertungen, keine Inhalte (liest der Umsatz-Review)
        const all = await allReviews(env);
        return json(req, env, { reviews: all.filter((r) => r.status === "frei").map(publicReview), offen: all.filter((r) => r.status === "offen").length });
      }

      if (path === "/admin/reviews" || path === "/admin/review") {
        if (!env.REVIEW_ADMIN_KEY) return json(req, env, { error: "Unbekannter Pfad" }, 404);
        if (!(await isAdmin(req, env))) return json(req, env, { error: "Falscher Schlüssel" }, 401);
        const list = await allReviews(env);
        if (path === "/admin/reviews") return json(req, env, { reviews: list.map((r) => ({ ...publicReview(r), status: r.status, decided: r.decided || "" })), sterne: await starStats(env), tests: await testStats(env), upload: await uploadStats(env) });
        const status = String(body.status || "");
        if (!["frei", "ab"].includes(status)) return json(req, env, { error: "Status muss frei oder ab sein" }, 400);
        const r = list.find((x) => x.rid === body.rid);
        if (!r) return json(req, env, { error: "Bewertung nicht gefunden" }, 404);
        const wasPublic = r.status === "frei";
        const k = r._k; delete r._k;
        r.status = status; r.decided = today();
        await env.LICENSES.put(k, JSON.stringify(r));
        // Neu bauen nur, wenn sich an den sichtbaren Bewertungen etwas ändert
        const build = (status === "frei" || wasPublic) ? await dispatchBuild(env).catch(() => false) : false;
        return json(req, env, { ok: true, build });
      }

      return json(req, env, { error: "Unbekannter Pfad" }, 404);
    } catch (e) {
      return json(req, env, { error: "Stripe nicht erreichbar", detail: e.message }, 502);
    }
  },
};
