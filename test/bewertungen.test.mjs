// Tests für die Bewertungen im Bezahl-Worker (worker/index.js) ohne echtes Stripe, KV und GitHub.
// Aufruf: node test/bewertungen.test.mjs
import assert from "node:assert/strict";
import W from "../worker/index.js";

const ORIGIN = "https://speicherklar.de";
function kv() {
  const m = new Map();
  return { m,
    async get(k, t) { const v = m.get(k); return v == null ? null : t === "json" ? JSON.parse(v) : v; },
    async put(k, v) { m.set(k, v); },
    async list({ prefix }) { return { keys: [...m.keys()].filter((k) => k.startsWith(prefix)).map((name) => ({ name })), list_complete: true }; } };
}
const env = (o = {}) => ({ SITE: ORIGIN, ALLOWED_ORIGINS: ORIGIN, LICENSE_SECRET: "geheim", STRIPE_SECRET_KEY: "sk_test", LICENSES: kv(),
  REVIEW_ADMIN_KEY: "admin-123", GH_DISPATCH_TOKEN: "gh-token", GH_REPO: "mauratze83/speicherklar", FREE_KEYS: "", ...o });
const req = (path, body, auth) => new Request("https://w.test" + path, { method: "POST", headers: { Origin: ORIGIN, "Content-Type": "application/json", ...(auth ? { Authorization: "Bearer " + auth } : {}) }, body: JSON.stringify(body || {}) });
const call = async (e, path, body, auth) => { const r = await W.fetch(req(path, body, auth), e); return { s: r.status, j: await r.json(), h: r.headers }; };

// Stripe und GitHub nachbauen
const SESS = { cs_paid: { payment_status: "paid", payment_intent: { latest_charge: { refunded: false } }, customer_details: { email: "a@b.de" } },
  cs_refund: { payment_status: "paid", payment_intent: { latest_charge: { refunded: true } }, customer_details: { email: "c@d.de" } } };
let dispatches = 0;
globalThis.fetch = async (url, init) => {
  url = String(url);
  if (url.startsWith("https://api.stripe.com/v1/checkout/sessions/")) {
    const id = decodeURIComponent(url.split("/sessions/")[1].split("?")[0]);
    return SESS[id] ? new Response(JSON.stringify(SESS[id]), { status: 200 }) : new Response(JSON.stringify({ error: { message: "nope" } }), { status: 404 });
  }
  if (url.includes("/actions/workflows/bewertungen.yml/dispatches")) {
    assert.equal(init.headers.Authorization, "Bearer gh-token"); assert.equal(JSON.parse(init.body).ref, "main");
    dispatches++; return new Response(null, { status: 204 });
  }
  throw new Error("unerwarteter Aufruf " + url);
};
// Schlüssel wie der Worker ihn baut (HMAC über die Checkout-ID)
async function key(id, secret = "geheim") {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(id)));
  return `SK.${id}.` + btoa(String.fromCharCode(...mac.slice(0, 12))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
const GOOD = { stars: 5, text: "Der Bericht hat mir gezeigt, dass 6 kWh reichen.", name: "Petra", ok: true };
let n = 0; const ok = (t) => { n++; console.log("ok", t); };

const e = env(), K = await key("cs_paid");

// CORS erlaubt den Authorization-Kopf
{ const r = await W.fetch(new Request("https://w.test/admin/reviews", { method: "OPTIONS", headers: { Origin: ORIGIN } }), e);
  assert.match(r.headers.get("Access-Control-Allow-Headers"), /Authorization/); ok("CORS mit Authorization"); }

// Status: gültiger Kauf darf, falscher/erstatteter/Freischlüssel nicht
assert.deepEqual((await call(e, "/review/status", { key: K })).j, { can: true, done: false }); ok("Käufer darf bewerten");
assert.equal((await call(e, "/review/status", { key: "SK.cs_paid.AAAAAAAAAAAAAAAA" })).j.can, false); ok("falsche Signatur nicht");
assert.equal((await call(e, "/review/status", { key: await key("cs_refund") })).j.can, false); ok("erstatteter Kauf nicht");
{ const fe = env({ FREE_KEYS: "" }); assert.equal((await call(fe, "/review/status", { key: "familie-1" })).j.can, false); ok("Freischlüssel nicht"); }
{ const be = env(); await be.LICENSES.put("lic:cs_paid", JSON.stringify({ devices: [], blocked: true }));
  assert.equal((await call(be, "/review/status", { key: K })).j.can, false); ok("gesperrter Schlüssel nicht"); }

// Eingaben prüfen
for (const [b, frag] of [[{ ...GOOD, stars: 0 }, "Sterne"], [{ ...GOOD, stars: 4.5 }, "Sterne"], [{ ...GOOD, text: "kurz" }, "mindestens"],
  [{ ...GOOD, text: "x".repeat(1001) }, "höchstens"], [{ ...GOOD, name: "n".repeat(41) }, "Name"], [{ ...GOOD, text: "Super, schaut auf www.example.com vorbei!!" }, "Links"],
  [{ ...GOOD, name: "petra@mail.de" }, "Links"], [{ ...GOOD, ok: false }, "bestätige"]]) {
  const r = await call(e, "/review", { key: K, ...b }); assert.equal(r.s, 400); assert.match(r.j.error, new RegExp(frag));
}
ok("ungültige Bewertungen abgelehnt");
assert.equal((await call(e, "/review", { key: await key("cs_refund"), ...GOOD })).s, 403); ok("Nicht-Käufer 403");

// Speichern, einmal je Kauf
assert.equal((await call(e, "/review", { key: K, ...GOOD })).j.ok, true);
const saved = JSON.parse(e.LICENSES.m.get("rev:cs_paid"));
assert.equal(saved.status, "offen"); assert.match(saved.rid, /^[0-9a-f]{12}$/); assert.equal(saved.name, "Petra"); ok("Bewertung gespeichert, Status offen");
assert.equal((await call(e, "/review", { key: K, ...GOOD })).s, 409); ok("zweite Bewertung je Kauf abgelehnt");
assert.equal((await call(e, "/review/status", { key: K })).j.done, true); ok("Status meldet schon bewertet");

// Öffentlich nur freigegebene, ohne Kauf-ID
{ const r = (await call(e, "/reviews")).j; assert.deepEqual(r.reviews, []); assert.equal(r.offen, 1); ok("offene Bewertung nicht öffentlich, nur gezählt"); }

// Admin: ohne/falscher Schlüssel, ohne Secret
assert.equal((await call(e, "/admin/reviews")).s, 401);
assert.equal((await call(e, "/admin/reviews", {}, "falsch")).s, 401); ok("Admin ohne richtigen Schlüssel 401");
assert.equal((await call(env({ REVIEW_ADMIN_KEY: "" }), "/admin/reviews", {}, "admin-123")).s, 404); ok("ohne Secret 404");
{ const r = await call(e, "/admin/reviews", {}, "admin-123");
  assert.equal(r.j.reviews.length, 1); assert.equal(r.j.reviews[0].status, "offen"); assert.ok(!JSON.stringify(r.j).includes("cs_paid")); ok("Admin-Liste ohne Kauf-ID"); }

// Freigeben startet den Neubau, Ablehnen einer offenen nicht, Entfernen einer freigegebenen schon
assert.equal((await call(e, "/admin/review", { rid: saved.rid, status: "weg" }, "admin-123")).s, 400);
assert.equal((await call(e, "/admin/review", { rid: "000000000000", status: "frei" }, "admin-123")).s, 404); ok("ungültige Freigabe abgelehnt");
{ const r = await call(e, "/admin/review", { rid: saved.rid, status: "frei" }, "admin-123"); assert.deepEqual(r.j, { ok: true, build: true }); assert.equal(dispatches, 1); }
{ assert.equal((await call(e, "/reviews")).j.offen, 0); const pub = (await call(e, "/reviews")).j.reviews; assert.equal(pub.length, 1); assert.deepEqual(Object.keys(pub[0]).sort(), ["art", "date", "name", "rid", "stars", "text"]); assert.equal(pub[0].art, "pro");
  assert.ok(!JSON.parse(e.LICENSES.m.get("rev:cs_paid"))._k); ok("freigegeben: öffentlich, nur erlaubte Felder, Neubau gestartet"); }
{ const r = await call(e, "/admin/review", { rid: saved.rid, status: "ab" }, "admin-123"); assert.equal(r.j.build, true); assert.equal(dispatches, 2);
  assert.deepEqual((await call(e, "/reviews")).j.reviews, []); ok("wieder entfernt: Neubau, nicht mehr öffentlich"); }
{ const e2 = env(); await call(e2, "/review", { key: K, ...GOOD }); const rid = JSON.parse(e2.LICENSES.m.get("rev:cs_paid")).rid;
  const r = await call(e2, "/admin/review", { rid, status: "ab" }, "admin-123"); assert.equal(r.j.build, false); assert.equal(dispatches, 2); ok("offene ablehnen: kein Neubau"); }
{ const e3 = env({ GH_DISPATCH_TOKEN: "" }); await call(e3, "/review", { key: K, ...GOOD }); const rid = JSON.parse(e3.LICENSES.m.get("rev:cs_paid")).rid;
  const r = await call(e3, "/admin/review", { rid, status: "frei" }, "admin-123"); assert.deepEqual(r.j, { ok: true, build: false }); ok("ohne GitHub-Schlüssel: gespeichert, build false"); }

// Käufer: nur Sterne ohne Text geht (Name und Einwilligung entfallen)
{ const e4 = env(); const r = await call(e4, "/review", { key: K, stars: 4, text: "", name: "Petra" });
  assert.equal(r.j.ok, true); const sv = JSON.parse(e4.LICENSES.m.get("rev:cs_paid"));
  assert.equal(sv.text, ""); assert.equal(sv.name, ""); assert.equal(sv.art, "pro"); assert.equal(sv.status, "offen"); ok("Käufer: nur Sterne gespeichert"); }

// Rechner und Ampel ohne Schlüssel (seit 09.12.2026)
const reqIp = (path, body, ip) => new Request("https://w.test" + path, { method: "POST", headers: { Origin: ORIGIN, "Content-Type": "application/json", "CF-Connecting-IP": ip }, body: JSON.stringify(body) });
const callIp = async (e, body, ip = "1.2.3.4") => { const r = await W.fetch(reqIp("/review", body, ip), e); return { s: r.status, j: await r.json() }; };
const FREE = { art: "rechner", stars: 4, text: "Der Rechner hat mir gezeigt, welche Größe passt.", name: "Jens", ok: true, hp: "", ms: 8000 };
{ const f = env();
  assert.equal((await callIp(f, FREE)).j.ok, true);
  const k = [...f.LICENSES.m.keys()].find((x) => x.startsWith("rev:f-")); const sv = JSON.parse(f.LICENSES.m.get(k));
  assert.equal(sv.art, "rechner"); assert.equal(sv.status, "offen"); assert.equal(k, "rev:f-" + sv.rid); ok("Rechner: Bewertung mit Text offen gespeichert");
  // Spam: verstecktes Feld oder zu schnell → stilles ok, nichts gespeichert
  const before = [...f.LICENSES.m.keys()].filter((x) => x.startsWith("rev:")).length;
  assert.equal((await callIp(f, { ...FREE, hp: "http://spam" }, "9.9.9.1")).j.ok, true);
  assert.equal((await callIp(f, { ...FREE, ms: 500 }, "9.9.9.2")).j.ok, true);
  assert.equal((await callIp(f, { ...FREE, ms: undefined }, "9.9.9.3")).j.ok, true);
  assert.equal([...f.LICENSES.m.keys()].filter((x) => x.startsWith("rev:")).length, before); ok("Bots: stilles ok, nichts gespeichert");
  // Nur Sterne → Statistik, keine Bewertung
  assert.equal((await callIp(f, { art: "ampel", stars: 5, hp: "", ms: 4000 }, "5.5.5.5")).j.ok, true);
  assert.equal((await callIp(f, { art: "ampel", stars: 3, text: "  ", hp: "", ms: 4000 }, "5.5.5.6")).j.ok, true);
  const st = JSON.parse(f.LICENSES.m.get("stat:bew:" + new Date().toISOString().slice(0, 7)));
  assert.deepEqual(st.ampel, { n: 2, sum: 8 }); assert.equal([...f.LICENSES.m.keys()].filter((x) => x.startsWith("rev:")).length, before); ok("nur Sterne: nur Statistik");
  // Eingaben wie bei Käufern geprüft
  assert.equal((await callIp(f, { ...FREE, text: "kurz" }, "7.7.7.1")).s, 400);
  assert.equal((await callIp(f, { ...FREE, ok: false }, "7.7.7.2")).s, 400);
  assert.equal((await callIp(f, { ...FREE, text: "Schaut auf www.example.com vorbei, super Seite!" }, "7.7.7.3")).s, 400); ok("Rechner: ungültige Eingaben 400");
  // Grenze je Anschluss
  const g = env();
  for (let i = 0; i < 3; i++) assert.equal((await callIp(g, FREE, "8.8.8.8")).s, 200);
  assert.equal((await callIp(g, FREE, "8.8.8.8")).s, 429); assert.equal((await callIp(g, FREE, "8.8.4.4")).s, 200); ok("höchstens 3 je Anschluss und Tag");
  assert.ok(![...g.LICENSES.m.keys()].some((x) => x.includes("8.8.8.8"))); ok("IP-Adresse nicht im Klartext gespeichert");
  // Unbekannte Art ohne Schlüssel → Käufer-Weg → 403
  assert.equal((await callIp(f, { ...FREE, art: "pro" }, "6.6.6.6")).s, 403); ok("art pro ohne Schlüssel 403");
  // Admin sieht Art und Sterne-Statistik, öffentlich keine Statistik
  const a = (await call(f, "/admin/reviews", {}, "admin-123")).j; assert.equal(a.reviews[0].art, "rechner"); assert.equal(a.sterne[0].ampel.n, 2);
  assert.ok(!("sterne" in (await call(f, "/reviews")).j)); ok("Admin: Art und Sterne, öffentlich nicht");
  // Freigabe einer Rechner-Bewertung
  const r = await call(f, "/admin/review", { rid: sv.rid, status: "frei" }, "admin-123"); assert.equal(r.j.ok, true);
  assert.equal((await call(f, "/reviews")).j.reviews[0].art, "rechner"); ok("Rechner-Bewertung freigegeben und öffentlich mit Art"); }

// Testschlüssel: ohne Kauf, aber Gerätelimit und Laufzeit wie gekaufte, nicht bewertbar
{ const h = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode("SK.TEST.abc")))].map((b) => b.toString(16).padStart(2, "0")).join("");
  const te = env({ TEST_KEYS: h, MAX_DEVICES: "3", ACCESS_DAYS: "90" });
  const a = await call(te, "/validate", { key: "SK.TEST.abc", device: "geraet-0001" }); assert.equal(a.j.ok, true);
  const soll = new Date(Date.now() + 89 * 86400000).toISOString().slice(0, 10); assert.equal(a.j.until, soll);
  for (const d of ["geraet-0002", "geraet-0003"]) assert.equal((await call(te, "/validate", { key: "SK.TEST.abc", device: d })).j.ok, true);
  const vier = await call(te, "/validate", { key: "SK.TEST.abc", device: "geraet-0004" }); assert.equal(vier.s, 409); assert.equal(vier.j.error, "limit");
  assert.equal((await call(te, "/validate", { key: "SK.TEST.abc", device: "geraet-0001" })).j.ok, true);
  assert.equal((await call(te, "/validate", { key: "SK.TEST.xyz", device: "geraet-0001" })).s, 404);
  const lic = JSON.parse(te.LICENSES.m.get("lic:test-" + h.slice(0, 16))); lic.activatedAt = new Date(Date.now() - 91 * 86400000).toISOString(); te.LICENSES.m.set("lic:test-" + h.slice(0, 16), JSON.stringify(lic));
  const alt = await call(te, "/validate", { key: "SK.TEST.abc", device: "geraet-0001" }); assert.equal(alt.s, 410); assert.equal(alt.j.error, "expired");
  assert.equal((await call(te, "/review/status", { key: "SK.TEST.abc" })).j.can, false);
  const ad = await call(te, "/admin/reviews", {}, "admin-123"); assert.equal(ad.j.tests.length, 1); assert.equal(ad.j.tests[0].geraete, 3); assert.ok(ad.j.tests[0].aktiviert);
  ok("Testschlüssel: 3 Geräte, 90 Tage, nicht bewertbar"); }

// Nachfrage-Test Angebots-Upload: zählt je Ort und Monat, Freigabeseite sieht die Summe
{ const ue = env({});
  for (const o of ["pro", "pro", "rechner", "start"]) assert.equal((await call(ue, "/wunsch", { ort: o })).s, 200);
  assert.equal((await call(ue, "/wunsch", { ort: "x" })).s, 400);
  const ad = await call(ue, "/admin/reviews", {}, "admin-123");
  assert.equal(ad.j.upload.length, 1); assert.equal(ad.j.upload[0].pro, 2); assert.equal(ad.j.upload[0].rechner, 1); assert.equal(ad.j.upload[0].start, 1);
  ok("Upload-Wunsch gezählt je Ort"); }

console.log(`\n${n} Prüfungen bestanden`);
