/* Speicherklar Pro – Seite: Eingabe, kostenlose Einordnung, Freischaltung, Bericht. Braucht sim.js, draw.js, markt.js, pro.js, pro-config.js. */
(function () {
  var C = PRO_CONFIG, $ = function (id) { return document.getElementById(id); };
  var nf0 = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 0 });
  var nf1 = new Intl.NumberFormat("de-DE", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  var nf2 = new Intl.NumberFormat("de-DE", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var euro = function (v) { return (v < -0.5 ? "−" : "") + nf0.format(Math.abs(Math.round(v))) + " €"; };
  var signed = function (v) { return (v >= 0.5 ? "+" : "") + euro(v); };
  var kwp = function (v) { return nf1.format(v).replace(",0", "") + " kWp"; };
  var kwh = function (v) { return (Math.abs(v - Math.round(v)) < 0.05 ? nf0.format(Math.round(v)) : nf1.format(v)) + " kWh"; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var MONTHS = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"];
  var ASPECTS = [["0", "Süd"], ["-45", "Südost"], ["45", "Südwest"], ["-90", "Ost"], ["90", "West"], ["-135", "Nordost"], ["135", "Nordwest"], ["180", "Nord"]];
  var ASPECT_NAME = {}; ASPECTS.forEach(function (a) { ASPECT_NAME[a[0]] = a[1]; });
  var KEY_IN = "sk-pro-eingabe", KEY_LIC = "sk-pro-lizenz";
  var REDUCE = false; try { REDUCE = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  var SCROLL = REDUCE ? "auto" : "smooth";
  var state = { capKind: "nutzbar", evTime: "eve", eeg: "reform", roofs: [], monthly: null, result: null, input: null, unlocked: false };

  function store(k, v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function load(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function track(n, d) { try { if (window.umami) { if (d) window.umami.track(n, d); else window.umami.track(n); } } catch (e) {} }
  function num(id) { var v = $(id).value.replace(",", "."); return v === "" ? 0 : +v; }

  // ---------- Schaltergruppen ----------
  function seg(id, key, after) {
    var btns = document.querySelectorAll("#" + id + " button");
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("click", function () { setSeg(id, key, b.getAttribute("data-v")); if (after) after(); });
    });
  }
  function setSeg(id, key, v) {
    state[key] = v;
    Array.prototype.forEach.call(document.querySelectorAll("#" + id + " button"), function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === v)); });
  }

  // ---------- Dachflächen ----------
  // Gleiche Bausteine wie im kostenlosen Rechner (src/felder.js): Ausrichtung als Knöpfe, Neigung als Regler mit Zahl.
  // PV-Leistung und „Höchstens“ bleiben reine Zahlenfelder, sie stehen im Angebot bzw. kommen vom Dach.
  function drawRoofs() {
    var html = state.roofs.map(function (r, i) {
      var segs = ASPECTS.map(function (a) { return '<button type="button" data-aspect="' + a[0] + '" aria-pressed="' + (String(r.aspect) === a[0]) + '">' + a[1] + "</button>"; }).join("");
      var tid = "roof-tilt-" + i, tilt = r.tilt === "" || r.tilt == null ? 35 : +r.tilt;
      return '<div class="roof" data-i="' + i + '"><div class="roofhead"><span class="flabel">Dachfläche ' + (i + 1) + "</span>" +
        (state.roofs.length > 1 ? '<button type="button" class="linkbtn rm" data-rm="' + i + '" aria-label="Dachfläche ' + (i + 1) + ' entfernen">entfernen</button>' : "") + "</div>" +
        '<div class="roofgrid">' +
        '<label>PV-Leistung<span class="unitin"><input class="in" type="number" min="0.5" max="50" step="0.01" inputmode="decimal" data-k="kwp" value="' + (r.kwp > 0 ? r.kwp : "") + '"><span>kWp</span></span></label>' +
        '<label>Höchstens<span class="unitin"><input class="in" type="number" min="0" max="60" step="0.01" inputmode="decimal" data-k="max" placeholder="optional" value="' + (r.max > 0 ? r.max : "") + '"><span>kWp</span></span></label>' +
        '<div class="field wide2"><span class="flabel" id="l-asp-' + i + '">Ausrichtung</span><div class="seg" role="group" aria-labelledby="l-asp-' + i + '">' + segs + "</div></div>" +
        '<div class="field nr wide2"><div class="row"><label for="' + tid + '">Dachneigung</label><span class="nrbox"><input class="in nr-in" type="text" inputmode="numeric" data-for="' + tid + '" data-min="0" data-max="90" data-w="4" aria-label="Dachneigung in Grad" autocomplete="off"> <span class="u">°</span></span></div>' +
        '<input type="range" id="' + tid + '" data-k="tilt" min="0" max="60" step="5" value="' + Math.min(60, tilt) + '"></div>' +
        "</div></div>";
    }).join("");
    $("roofs").innerHTML = html;
    state.roofs.forEach(function (r, i) { FELDER.set("roof-tilt-" + i, r.tilt === "" || r.tilt == null ? 35 : +r.tilt); });
  }
  $("roofs").addEventListener("input", function (e) {
    var el = e.target.classList.contains("nr-in") ? $(e.target.getAttribute("data-for")) : e.target;
    var k = el && el.getAttribute("data-k"); if (!k) return;
    var i = +el.closest(".roof").getAttribute("data-i");
    state.roofs[i][k] = k === "tilt" ? FELDER.val(el.id) : +String(el.value).replace(",", ".");
  });
  $("roofs").addEventListener("click", function (e) {
    var b = e.target.closest("[data-aspect]");
    if (b) {
      var i = +b.closest(".roof").getAttribute("data-i"); state.roofs[i].aspect = +b.getAttribute("data-aspect");
      Array.prototype.forEach.call(b.parentNode.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      return;
    }
    var rm = e.target.getAttribute("data-rm"); if (rm === null) return;
    state.roofs.splice(+rm, 1); drawRoofs();
  });
  $("add-roof").addEventListener("click", function () { state.roofs.push({ kwp: "", aspect: 0, tilt: 35 }); drawRoofs(); });

  // ---------- Monatswerte ----------
  // Monatswerte zählen erst, wenn alle zwölf Felder ausgefüllt sind. Eine eingetragene 0 zählt, ein leeres Feld nicht.
  // Bis dahin bleibt der Jahreswert stehen (Fehler bis 16.12.2026: Januar bis März mit je 600 kWh machten aus 4.500 still 1.800 kWh).
  function monthsOf(list) {
    if (!list || list.length !== 12) return null;
    var m = [];
    for (var i = 0; i < 12; i++) {
      var t = String(list[i] == null ? "" : list[i]).trim().replace(",", ".");
      if (t === "" || !isFinite(+t) || +t < 0) return null;
      m.push(+t);
    }
    return m.reduce(function (a, b) { return a + b; }, 0) > 0 ? m : null;
  }
  // Ende Monatswerte (Test: test/monate.test.js)
  function drawMonths() {
    $("months").innerHTML = MONTHS.map(function (m, i) {
      var v = state.monthly && state.monthly[i] != null ? state.monthly[i] : "";
      return '<label>' + m + '<input class="in" type="number" min="0" max="5000" step="1" inputmode="numeric" data-m="' + i + '" value="' + v + '"></label>';
    }).join("") + '<p class="hint">Haushaltsstrom ohne E-Auto und Wärmepumpe. Sind alle zwölf Monate ausgefüllt, ersetzt ihre Summe den Jahreswert. Ein Monat ohne Verbrauch braucht eine 0.</p>';
  }
  // Jahreswert zurückholen, wenn die Monatssumme ihn ersetzt hatte
  function monthsOff() {
    if (state.monthsApplied && state.consYear > 0) FELDER.set("f-cons", state.consYear);
    state.monthsApplied = false;
  }
  $("tog-month").addEventListener("click", function () {
    var open = $("months").hidden;
    $("months").hidden = !open; this.setAttribute("aria-expanded", String(open));
    this.textContent = open ? "Nur Jahreswert verwenden" : "Verbrauch nach Monaten eingeben";
    if (open) { if (!state.monthly) state.monthly = new Array(12).fill(""); drawMonths(); } else { monthsOff(); state.monthly = null; }
  });
  $("months").addEventListener("input", function (e) {
    var m = e.target.getAttribute("data-m"); if (m === null) return;
    state.monthly[+m] = e.target.value;
    var done = monthsOf(state.monthly);
    if (done) {
      if (!state.monthsApplied) { state.consYear = FELDER.val("f-cons"); state.monthsApplied = true; }
      FELDER.set("f-cons", Math.round(done.reduce(function (a, b) { return a + b; }, 0)));
    } else monthsOff();
  });

  // Sonnendaten: zweistelliges PLZ-Gebiet (PLZ2, aus PVGIS), sonst die Großregion aus dem kostenlosen Rechner
  function regionOf(plz) {
    plz = String(plz || "").replace(/\D/g, ""); if (plz.length !== 5) return null;
    var a = typeof PLZ2 !== "undefined" && PLZ2[plz.slice(0, 2)];
    if (a) return { lat: a.lat, lon: a.lon, H: a.H, Kd: a.Kd, n: a.n, area: "PLZ-Gebiet " + plz.slice(0, 2), plz2: plz.slice(0, 2) };
    var R = REGIONS[plz[0]]; return R ? { lat: R.lat, lon: R.lon, H: R.H, Kd: R.Kd, n: R.n, area: "PLZ-Region " + plz[0] } : null;
  }
  // Stundenwetter des PLZ-Gebiets 2014–2023 mit Temperatur (wetter/<PLZ2>.bin.gz, rund 140 KB vom eigenen Server,
  // Aufbau in scripts/pvgis_wetter.py). Fehlt es, rechnet Pro wie bisher mit dem Wetterjahr aus sim.js.
  var WXC = {};
  function gunzip(buf) {
    var u = new Uint8Array(buf);
    if (u[0] !== 0x1f || u[1] !== 0x8b) return Promise.resolve(u); // Server hat schon entpackt
    if (typeof DecompressionStream === "undefined") return Promise.reject(new Error("kein gzip"));
    return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer().then(function (b) { return new Uint8Array(b); });
  }
  function loadWeather(region) {
    if (!region || !region.plz2 || typeof fetch === "undefined") return Promise.resolve(null);
    var k = region.plz2;
    if (!WXC[k]) WXC[k] = fetch("/wetter/" + k + ".bin.gz").then(function (res) { if (!res.ok) throw new Error(res.status); return res.arrayBuffer(); })
      .then(gunzip).then(function (u) { return weatherData(u); })
      .catch(function () { delete WXC[k]; return null; });
    return WXC[k];
  }
  $("f-plz").addEventListener("input", function () {
    var r = regionOf(this.value);
    if (r) loadWeather(r);
    var empty = !this.value.trim();
    $("o-plz").textContent = r ? r.area + ": " + r.n : empty ? "für die Sonnendaten" : "5-stellige PLZ";
    $("o-plz").className = r || empty ? "" : "warn";
  });

  seg("capkind", "capKind"); seg("invkind", "inv"); seg("evtime", "evTime");
  seg("eeg", "eeg", function () {
    if (state.eeg === "reform") { state.prevFeed = FELDER.val("f-feed"); FELDER.set("f-feed", 7); }
    else FELDER.set("f-feed", state.prevFeed && +state.prevFeed > 0 && +state.prevFeed !== 7 ? state.prevFeed : 7.7);
    assumeSum();
  });

  // ---------- Eingaben lesen, speichern, vorbefüllen ----------
  function read() {
    var monthly = monthsOf(state.monthly);
    return {
      model: $("f-model").value.trim().slice(0, 60), cap: num("f-cap"), capKind: state.capKind, pow: num("f-pow"),
      total: num("f-total"), store: num("f-store"), inv: state.inv || "nein", plz: $("f-plz").value.trim(), region: regionOf($("f-plz").value),
      roofs: state.roofs.map(function (r) { return { kwp: +r.kwp || 0, aspect: +r.aspect, tilt: +r.tilt || 0, max: +r.max > +r.kwp ? +r.max : 0 }; }),
      cons: FELDER.val("f-cons"), monthly: monthly, consYear: monthly && state.monthsApplied ? state.consYear : null, ev: FELDER.val("f-ev"), evTime: state.evTime, hp: FELDER.val("f-hp"),
      price: FELDER.val("f-price"), eeg: state.eeg, feed: FELDER.val("f-feed"), feedLimit: state.eeg === "reform" ? 0.5 : 0, life: FELDER.val("f-life") || 15
    };
  }
  function validate(o) {
    if (!(o.cap >= 1)) return ["f-cap", "Bitte gib die Speicherkapazität aus dem Angebot ein."];
    if (!o.region) return ["f-plz", "Bitte gib eine 5-stellige Postleitzahl ein."];
    if (!o.roofs.length || o.roofs.some(function (r) { return !(r.kwp > 0); })) return ["roofs", "Bitte gib für jede Dachfläche die Leistung in kWp ein."];
    if (!(o.cons >= 500)) return ["f-cons", "Bitte gib deinen Haushaltsstrom pro Jahr ein (mindestens 500 kWh)."];
    if (!(o.price >= 10)) return ["f-price", "Bitte gib deinen Strompreis in ct/kWh ein."];
    if (o.store > 0 && o.total > 0 && o.store >= o.total) return ["f-store", "Der Speicheranteil ist größer als der Gesamtpreis. Bitte prüf die beiden Werte."];
    return null;
  }
  function fill(o) {
    $("f-model").value = o.model || ""; $("f-cap").value = o.cap || ""; $("f-pow").value = o.pow || "";
    $("f-total").value = o.total || ""; $("f-store").value = o.store || ""; $("f-plz").value = o.plz || "";
    FELDER.set("f-cons", o.cons || 4500); FELDER.set("f-ev", o.ev || 0); FELDER.set("f-hp", o.hp || 0);
    FELDER.set("f-price", o.price || 33); FELDER.set("f-feed", o.feed != null && o.feed !== "" ? o.feed : 7.7); FELDER.set("f-life", o.life || 15);
    setSeg("capkind", "capKind", o.capKind || "nutzbar"); setSeg("invkind", "inv", o.inv || "nein"); setSeg("evtime", "evTime", o.evTime || "eve"); setSeg("eeg", "eeg", o.eeg || "reform");
    state.roofs = (o.roofs && o.roofs.length ? o.roofs : [{ kwp: "", aspect: 0, tilt: 35 }]).map(function (r) { return { kwp: r.kwp, aspect: r.aspect, tilt: r.tilt, max: r.max || "" }; });
    drawRoofs();
    state.monthsApplied = false; state.consYear = null;
    if (o.monthly) { state.monthly = o.monthly.slice(); state.monthsApplied = o.consYear > 0; state.consYear = o.consYear || null; $("months").hidden = false; $("tog-month").setAttribute("aria-expanded", "true"); $("tog-month").textContent = "Nur Jahreswert verwenden"; drawMonths(); }
    $("f-plz").dispatchEvent(new Event("input"));
  }
  // Übergabe aus dem kostenlosen Rechner: speicherklar.de/pro/#plz=…&kwp=… (Hash, geht nicht an einen Server).
  // Übernommen werden nur Haus, Dachrichtung und Annahmen. Speichergröße und kWp kommen aus dem Angebot, sonst
  // vergliche die Ampel die Empfehlung des Rechners mit sich selbst und zeigte immer Grün (seit 02.12.2026).
  function fromHash() {
    var h = location.hash.slice(1); if (!/plz=|kwp=/.test(h)) return null;
    var q = {}; h.split("&").forEach(function (kv) { var p = kv.split("="); q[p[0]] = decodeURIComponent(p[1] || ""); });
    // 0° (Flachdach) ist gültig; nur fehlende oder ungültige Werte fallen auf 35° zurück (Fehler bis 07.12.2026: 0 wurde 35)
    var tilt = /^\d+(\.\d+)?$/.test(q.tilt) && +q.tilt <= 90 ? +q.tilt : 35;
    var roofs = q.aspect === "ow" ? [{ kwp: "", aspect: -90, tilt: tilt }, { kwp: "", aspect: 90, tilt: tilt }] : [{ kwp: "", aspect: +q.aspect || 0, tilt: tilt }];
    history.replaceState(null, "", location.pathname + location.search);
    return { fromRechner: true, plz: q.plz || "", roofs: roofs, cons: +q.cons || 4500, ev: +q.ev || 0, hp: +q.hp || 0, evTime: q.evt === "day" ? "day" : "eve", cap: "",
      price: +q.price || 33, eeg: q.eeg === "now" ? "now" : "reform", feed: q.feed != null ? +q.feed : (q.eeg === "now" ? 7.7 : 7), life: +q.life || 15 };
  }

  // ---------- Kostenlose Einordnung ----------
  var VERDICT = {
    passt: ["ok", "Größe passt", "Die Speichergröße passt zu deinem Haushalt."],
    gross: ["warn", "Eher zu groß", "Der Speicher ist größer, als es sich für deinen Haushalt rechnet."],
    klein: ["warn", "Eher zu klein", "Ein etwas größerer Speicher würde sich für deinen Haushalt besser rechnen."],
    nolohn: ["bad", "Rechnet sich nicht", "Bei diesem Preis holt kein Speicher seine Kosten herein."]
  };
  var PVSIZE = {
    passt: ["ok", "Größe passt", "Die Größe der PV-Anlage passt."],
    offen: ["warn", "Größer könnte sich lohnen", "Mehr Leistung würde sich lohnen, falls dein Dach Platz hat.", "Trag ein, wie viel kWp maximal aufs Dach passen."],
    mehr: ["warn", "Größer lohnt sich", "Eine größere PV-Anlage würde sich lohnen."],
    weniger: ["warn", "Kleiner reicht", "Eine kleinere PV-Anlage würde fast genauso viel bringen."]
  };
  var RATE = { guenstig: ["ok", "günstig"], ueblich: ["ok", "üblich"], hoch: ["warn", "eher hoch"], teuer: ["bad", "teuer"] };
  function amp(cls, k, v, d) { return '<div class="amp ' + cls + '"><span class="dot" aria-hidden="true"></span><div><div class="k">' + k + '</div><div class="v">' + v + "</div>" + (d ? '<div class="d">' + d + "</div>" : "") + "</div></div>"; }
  function amps(t, o) {
    var v = VERDICT[t.verdict], s = "";
    s += amp(v[0], "Speichergröße", v[1]);
    var pz = PVSIZE[t.pvSize]; s += amp(pz[0], "Größe der PV-Anlage", pz[1], pz[3]);
    var invNa = "Der Wechselrichter steckt im Speicherpreis. Frag nach dem Preis derselben Anlage ohne Speicher.";
    var invEst = t.invDed ? "Geschätzt: " + nf0.format(t.invDed) + " € für den Wechselrichter abgezogen." : "";
    s += t.storeRate ? amp(RATE[t.storeRate][0], "Speicherpreis je kWh", RATE[t.storeRate][1], invEst) : amp("na", "Speicherpreis je kWh", "nicht prüfbar", t.storeInv ? invNa : "Dafür fehlt der Preis des Speichers allein.");
    // Pauschalangebot (seit 15.12.2026): Speicherpreis geschätzt, dann ist auch das PV-Urteil nur ein Anhaltspunkt, grau statt Ampelfarbe
    if (t.pvRate && t.storeEst) s += amp("na", "Preis der PV-Anlage je kWp", "geschätzt " + RATE[t.pvRate][1], "Nur ein Anhaltspunkt, weil dein Angebot den Speicher nicht einzeln nennt.");
    else s += t.pvRate ? amp(RATE[t.pvRate][0], "Preis der PV-Anlage je kWp", RATE[t.pvRate][1], t.invDed ? "Geschätzt: mit " + nf0.format(t.invDed) + " € für den Wechselrichter." : "") : amp("na", "Preis der PV-Anlage je kWp", "nicht prüfbar", t.storeInv ? invNa : o.total > 0 ? "Dafür fehlt der Preis des Speichers allein." : "Dafür fehlt der Gesamtpreis.");
    return s;
  }
  // Farben der vier Punkte fürs Zählen (nur Farben, keine Werte aus dem Angebot)
  var COLOR = { ok: "gruen", warn: "gelb", bad: "rot", na: "offen" };
  function ampelData(t) {
    var c = [VERDICT[t.verdict][0], PVSIZE[t.pvSize][0], t.storeRate ? RATE[t.storeRate][0] : "na", t.pvRate && !t.storeEst ? RATE[t.pvRate][0] : "na"];
    var all = c.indexOf("bad") >= 0 ? "rot" : c.indexOf("warn") >= 0 ? "gelb" : c.indexOf("na") >= 0 ? "unvollstaendig" : "gruen";
    return { ampel: all, groesse: COLOR[c[0]], pv: COLOR[c[1]], speicherpreis: COLOR[c[2]], pvpreis: COLOR[c[3]] };
  }
  // Was die Ampel nicht sagt: Richtung kostenlos, Größe und Betrag nur im Bericht
  function gap(t, r, o) {
    var d = ampelData(t), life = o.life || 15;
    var open = (d.speicherpreis === "offen") + (d.pvpreis === "offen");
    var priceLink = '<a href="#f-total" class="to-price">Preise eintragen</a>';
    // Wechselrichter im Speicherpreis (seit 06.12.2026): Preise sind offen, weil eine Angabe fehlt, die nur der Installateur hat
    var invText = "Ob die Preise passen, kann ich nicht sagen, weil der Wechselrichter im Speicherpreis steckt. Einen Wechselrichter bräuchtest du auch ohne Speicher. Frag deinen Installateur, was dieselbe Anlage ohne Speicher kostet, und trag das als Aufpreis ein.";
    if (t.storeEst && o.total > 0)
      return '<div class="gap gap-open" id="t-gap"><h3>Nächster Schritt: Frag nach dem Preis ohne Speicher.</h3>' +
        "<p>Dein Angebot nennt nur einen Gesamtpreis. Den Speicher habe ich mit der Mitte der Marktspanne geschätzt, deshalb sind die Preisurteile nur Anhaltspunkte. " +
        "Auch welche Speichergröße am besten passt, hängt davon ab, was der Speicher bei dir kostet. Frag deinen Installateur:</p>" +
        '<blockquote class="gap-q" id="t-gap-q">Was kostet dieselbe Anlage ohne Speicher?</blockquote>' +
        '<p><button type="button" class="btn btn-on btn-line js-copy-q">Frage kopieren</button></p>' +
        "<p>Die Differenz zum Gesamtpreis ist dein Speicherpreis. Trag sie unter „Davon Speicher“ ein und prüf noch einmal. Dann wird die Ampel genau, und ich sage dir, ob sich der Bericht für dein Angebot lohnt.</p>" +
        '<p class="gap-foot">' + priceLink + "</p></div>";
    if (d.ampel === "unvollstaendig" && t.storeInv)
      return '<div class="gap gap-open"><h3>Preise noch offen.</h3><p>Bei der Größe sehe ich nichts, wo du genauer hinschauen müsstest. ' + invText + "</p></div>";
    if (d.ampel === "unvollstaendig")
      return '<div class="gap gap-open"><h3>Noch unvollständig.</h3><p>Bei der Größe sehe ich nichts, wo du genauer hinschauen müsstest. ' +
        (open === 2 ? "Ob der Preis passt, kann ich ohne Preise nicht sagen." : "Ein Preispunkt ist noch offen.") +
        " Trag die Preise aus deinem Angebot ein und prüf noch einmal.</p><p class=\"gap-foot\">" + priceLink + "</p></div>";
    if (t.verdict === "passt" && t.pvSize === "passt" && d.ampel === "gruen")
      return '<div class="gap gap-ok"><h3>Dein Angebot passt.</h3><p>Nach der Ampel gibt es nichts, wo du genauer hinschauen müsstest. Den Bericht brauchst du dafür nicht. Er lohnt sich, wenn du die Zahlen schwarz auf weiß willst, mehrere Angebote vergleichst oder Fragen für das Gespräch mit dem Installateur suchst.</p></div>';
    var blk = function (n) { return '<span class="blk" aria-hidden="true">' + new Array(n + 1).join("0") + '</span> <span class="sr-only">im Bericht</span>'; };
    var row = function (k, v, off) { return "<li><span class=\"gk\">" + k + "</span> <span class=\"gv\">" + v + (off ? ' <small>statt ' + off + "</small>" : "") + "</span></li>"; };
    // Kauf direkt am Ergebnis (seit 14.12.2026): ein Satz, was der Bericht zu genau diesem Ergebnis zusätzlich zeigt, dazu der Kauf-Knopf
    var lead = t.verdict === "gross" || t.verdict === "klein" ? "welche Speichergröße zu deinem Haus passt" :
      t.verdict === "nolohn" ? "ob du mit einer kleineren Größe oder ganz ohne Speicher besser fährst" :
      t.pvSize !== "passt" ? "welche Größe der PV-Anlage zu deinem Dach passt" :
      "was dein Angebot gegenüber der besten Kombination für dein Dach kostet";
    var buy = BUY.go ? '<div class="gap-buy"><p>Der Bericht zeigt dir, ' + lead + ", was der Unterschied in " + life +
      ' Jahren in Euro ausmacht und welche Fragen du deinem Installateur dazu stellen solltest.</p>' +
      '<a class="btn btn-on btn-sun js-buy" href="#buy" data-ort="ampel">Bericht freischalten · ' + BUY.price + " €</a>" +
      '<p class="gap-frist">' + (BUY.intro ? "Einführungspreis bis " + dateDe(C.introUntil) + ", ab " + dateDe(nextDay(C.introUntil)) + " " + C.regularPrice + "\u00a0€. " : "") +
      "14 Tage Geld zurück.</p></div>" : "";
    // Nächster Schritt (seit 21.12.2026, Entscheidung Manuel nach Umsatz-Review: nach roten Ampeln klickte niemand weiter):
    // eine Frage an den Installateur kostenlos, passend zum wichtigsten Punkt der Ampel; die übrigen Fragen stehen im Bericht
    var ask = null, band = r.storeBand;
    var askStore = ["Frag nach dem Speicherpreis.", "Dein Speicher kostet " + nf0.format(Math.round(r.storePerKwh)) + " € je kWh, üblich sind " + nf0.format(band.lo) + " bis " + nf0.format(band.hi) + " €.", "Wie setzt sich der Speicherpreis zusammen? Bitte Speicher, Wechselrichter, Montage und Zählerschrank einzeln."];
    if (t.storeRate === "teuer") ask = askStore;
    else if (t.verdict === "nolohn")
      ask = ["Frag nach dem Preis ohne Speicher.", "Bei diesem Preis holt kein Speicher seine Kosten herein.", "Was kostet die Anlage ohne Speicher, und lässt sich ein Speicher später nachrüsten?"];
    else if (t.pvRate === "teuer")
      ask = ["Frag nach dem Preis der PV-Anlage.", "Die PV-Anlage liegt je kWp über der üblichen Spanne.", "Was ist im Preis der PV-Anlage enthalten? Bitte Module, Wechselrichter, Gerüst, Zählerschrank und Anmeldung einzeln."];
    else if (t.verdict === "gross")
      ask = ["Frag nach einem kleineren Speicher.", "Der Speicher ist größer, als es sich für deinen Haushalt rechnet.", "Ist der Speicher modular, und was kostet dasselbe System mit weniger Kapazität?"];
    else if (t.verdict === "klein")
      ask = ["Frag nach einem größeren Speicher.", "Ein etwas größerer Speicher würde sich für deinen Haushalt besser rechnen.", "Ist der Speicher modular, und was kostet ein weiteres Modul?"];
    else if (t.pvSize === "mehr" || t.pvSize === "offen")
      ask = ["Frag nach mehr Modulen.", "Mehr Leistung auf dem Dach würde sich lohnen.", "Passen mehr Module aufs Dach, und was kostet jedes zusätzliche kWp?"];
    else if (t.pvSize === "weniger")
      ask = ["Frag nach einer kleineren Anlage.", "Eine kleinere PV-Anlage würde fast genauso viel bringen.", "Was kostet die Anlage mit weniger Modulen?"];
    else if (t.storeRate === "hoch") ask = askStore;
    else if (t.pvRate === "hoch")
      ask = ["Frag nach dem Preis der PV-Anlage.", "Die PV-Anlage liegt je kWp eher am oberen Rand der üblichen Spanne.", "Was ist im Preis der PV-Anlage enthalten? Bitte Module, Wechselrichter, Gerüst, Zählerschrank und Anmeldung einzeln."];
    var more = Math.max(0, r.questions.length - 1), ZAHL = ["", "Eine", "Zwei", "Drei", "Vier", "Fünf", "Sechs", "Sieben", "Acht", "Neun", "Zehn", "Elf", "Zwölf"];
    var step = ask ? '<div class="gap gap-open gap-step"><h3>Nächster Schritt: ' + ask[0] + "</h3>" +
      "<p>" + ask[1] + " Bevor du unterschreibst, frag deinen Installateur:</p>" +
      '<blockquote class="gap-q" id="t-gap-q">' + ask[2] + "</blockquote>" +
      '<p><button type="button" class="btn btn-on btn-line js-copy-q">Frage kopieren</button></p>' +
      (more ? "<p>" + (ZAHL[more] || more) + (more === 1 ? " weitere Frage zu deinem Angebot steht" : " weitere Fragen zu deinem Angebot stehen") + " im Bericht, mit Begründung und zum Ausdrucken.</p>" : "") + "</div>" : "";
    var s = step + '<div class="gap" id="t-gap"><h3>Was die Ampel nicht sagt</h3>' +
      (open && t.storeInv ? '<p class="gap-na">' + invText + "</p>" : open ? '<p class="gap-na">' + (open === 2 ? "Zwei Punkte sind offen, weil die Preise fehlen. " : "Ein Punkt ist offen, weil ein Preis fehlt. ") + priceLink + "</p>" : "") + "<ul>";
    // Größenordnung statt Betrag (seit 15.12.2026): sagt, ob sich Nachverhandeln lohnen kann, ohne den Bericht zu verraten
    var pz = r.pvSize, diff = pz.best.total - (pz.offer.pvNet + r.offer.net);
    // Richtung ausdrücklich (Audit 15.12.2026): so viel mehr bleibt mit der besten Kombination; ohne Vorteil keine Ersparnis behaupten
    s += row("Mehr übrig mit der besten Kombination in " + life + " Jahren", diff < 50 ? "kaum etwas" : diff < 300 ? "bis 300 €" : diff < 1000 ? "300 bis 1.000 €" : "über 1.000 €");
    s += row("Beste Kombination für dein Dach", blk(2) + " kWp + " + (t.verdict === "nolohn" ? blk(2) : blk(1) + " kWh"), kwp(r.kwp) + " + " + kwh(r.cap));
    s += '</ul><p class="gap-foot">Modellrechnung, keine Zusage. Steht im Bericht, mit Rechenweg. <a href="musterbericht.pdf" target="_blank" rel="noopener" id="t-gap-buy">Musterbericht ansehen (PDF)</a></p>' + buy + "</div>";
    return s;
  }
  function showTeaser() {
    var r = state.result, t = PRO.teaser(r);
    $("t-empty").hidden = true; $("t-res").hidden = false;
    $("t-verdict").innerHTML = VERDICT[t.verdict][2] + " " + PVSIZE[t.pvSize][2];
    var a = $("t-amps"); a.innerHTML = amps(t, state.input);
    a.classList.remove("enter"); void a.offsetWidth; a.classList.add("enter");
    $("t-gap-wrap").innerHTML = gap(t, r, state.input);
    var gb = $("t-gap-buy");
    if (gb) gb.addEventListener("click", function () { track("pro-luecke-klick", state.ampel); });
    Array.prototype.forEach.call(document.querySelectorAll("#t-gap-wrap .js-copy-q"), function (b) {
      b.addEventListener("click", function () {
        var q = $("t-gap-q").textContent, done = function () { b.textContent = "Frage kopiert ✓"; setTimeout(function () { b.textContent = "Frage kopieren"; }, 4000); };
        if (navigator.clipboard) navigator.clipboard.writeText(q).then(done, function () {}); else { var sel = window.getSelection(), rg = document.createRange(); rg.selectNodeContents($("t-gap-q")); sel.removeAllRanges(); sel.addRange(rg); }
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll("#t-gap-wrap .js-buy"), function (b) { b.addEventListener("click", BUY.go); });
    Array.prototype.forEach.call(document.querySelectorAll("#t-gap-wrap .to-price"), function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); showStep(1, "f-total"); });
    });
    // Bewertung der kostenlosen Ampel (seit 09.12.2026); nach dem Freischalten übernimmt das Käufer-Formular unter dem Bericht
    BEWERTEN.show("ampel", !state.unlocked);
    state.checks = (state.checks || 0) + 1;
    state.ampel = ampelData(t);
    // wievielte Prüfung in diesem Seitenaufruf (zeigt, ob Leute so lange probieren, bis alles grün ist)
    state.ampel.nr = state.checks >= 5 ? "5+" : String(state.checks);
  }

  // manual: von Hand auf „Angebot prüfen“ gedrückt. Nur das zählt Umami als Prüfung; das stille Nachrechnen
  // gespeicherter Eingaben beim Laden nicht (vor dem 02.12.2026 wurde auch das als pro-geprueft gezählt).
  function runCheck(manual) {
    var scroll = manual, o = read(), err = validate(o);
    $("formerr").textContent = err ? err[1] : ""; $("formerr1").textContent = "";
    if (err) {
      var el = $(err[0]);
      if (el && el.closest && el.closest(".haus") && !$("haus-sum").hidden) hausMode(false);
      if (el && step1Has(el)) { $("formerr").textContent = ""; $("formerr1").textContent = err[1]; showStep(1); }
      if (el && el.focus) el.focus(); return;
    }
    store(KEY_IN, o);
    var btn = $("go"); btn.disabled = true; btn.textContent = "Rechne…";
    loadWeather(o.region).then(function (W) { setTimeout(function () {
      if (W) o.region.weather = W;
      state.input = o; state.result = PRO.check(o);
      btn.disabled = false; btn.textContent = "Angebot prüfen";
      showTeaser(); if (manual) track("pro-geprueft", state.ampel);
      if (state.unlocked) { renderReport(); if (scroll) { $("report-wrap").scrollIntoView({ behavior: SCROLL }); $("report-wrap").focus({ preventScroll: true }); } }
      // Fokus auf das Urteil: Der Knopf war beim Rechnen gesperrt, sonst landet der Fokus auf der Seite
      else if (scroll) { $("teaser").scrollIntoView({ behavior: SCROLL, block: "start" }); $("t-verdict").focus({ preventScroll: true }); }
    }, 30); });
  }
  $("offer").addEventListener("submit", function (e) {
    e.preventDefault();
    if ($("step-2").hidden) next(); else runCheck(true);
  });

  // ---------- Zwei Schritte: erst das Angebot, dann Haus und Dach ----------
  function step1Has(el) { return $("step-1").contains(el); }
  function showStep(n, focusId) {
    $("step-1").hidden = n !== 1; $("step-2").hidden = n !== 2;
    var firstRoof = document.querySelector('#roofs [data-k="kwp"]');
    var f = focusId ? $(focusId) : n === 1 ? $("f-cap") : !$("haus-sum").hidden && firstRoof ? firstRoof : $("f-plz");
    $("offer").scrollIntoView({ behavior: SCROLL, block: "start" });
    if (f && f.focus) f.focus({ preventScroll: true });
  }
  function next() {
    var o = read();
    var err = !(o.cap >= 1) ? ["f-cap", "Bitte gib die Speicherkapazität aus dem Angebot ein."]
      : o.store > 0 && o.total > 0 && o.store >= o.total ? ["f-store", "Der Speicheranteil ist größer als der Gesamtpreis. Bitte prüf die beiden Werte."] : null;
    $("formerr1").textContent = err ? err[1] : "";
    if (err) { $(err[0]).focus(); return; }
    track("pro-schritt-1");
    showStep(2);
  }
  $("next").addEventListener("click", next);
  $("back").addEventListener("click", function () { showStep(1); });
  // Formular angefangen: einmal je Seitenaufruf, beim ersten Feld, das jemand anfasst
  (function () {
    var done = false;
    $("offer").addEventListener("focusin", function (e) { if (done || e.target.closest(".upl")) return; done = true; track("pro-formular-start"); });
  })();
  // Nachfrage-Test Angebots-Upload (17.12.2026): zählt nur den Wunsch, es wird nichts hochgeladen
  $("upl-btn").addEventListener("click", function () {
    track("pro-upload-wunsch");
    try { if (window.BW_API) fetch(BW_API + "/wunsch", { method: "POST", keepalive: true, headers: { "Content-Type": "application/json" }, body: JSON.stringify({ ort: "pro" }) }).catch(function () {}); } catch (e) {}
    $("upl-btn").hidden = true;
    $("upl-q").hidden = true;
    $("upl-ok").hidden = false;
  });
  function assumeSum() {
    $("assume-sum").textContent = FELDER.assumeText(FELDER.val("f-price"), FELDER.val("f-feed"), FELDER.val("f-life"));
    $("h-eeg").textContent = FELDER.EEG_HINT[state.eeg];
    if (!$("haus-sum").hidden) hausSum();
  }
  $("assume").addEventListener("input", assumeSum);

  // ---------- Haus als Zusammenfassung (seit 03.12.2026) ----------
  // Wer aus dem Rechner kommt oder schon einmal geprüft hat, sieht PLZ, Verbrauch und Annahmen nur als eine Zeile
  // und trägt in Schritt 2 nur noch die PV-Leistung aus dem Angebot ein. „Ändern“ klappt die Felder wieder auf.
  function hausSum() {
    var o = read(), r = o.region;
    var parts = ["PLZ " + esc(o.plz) + (r ? " (" + esc(r.n.split(",")[0]) + ")" : ""), nf0.format(o.cons) + " kWh Haushalt" + (o.monthly ? " nach Monaten" : ""),
      o.hp ? nf0.format(o.hp) + " kWh Wärmepumpe" : "keine Wärmepumpe", o.ev ? nf0.format(o.ev) + " kWh E-Auto, lädt meist " + (o.evTime === "day" ? "tagsüber" : "abends") : "kein E-Auto"];
    $("haus-sum-v").innerHTML = parts.join(" · ") + '<br><small>' + esc(FELDER.assumeText(o.price, o.feed, o.life).slice(1, -1)) + (o.eeg === "reform" ? ", EEG 2027" : "") + "</small>";
    $("haus-sum-next").hidden = !state.roofs.some(function (x) { return !(+x.kwp > 0); });
  }
  function hausMode(on, label) {
    $("haus-sum").hidden = !on;
    Array.prototype.forEach.call(document.querySelectorAll("#step-2 .haus"), function (el) { el.hidden = on; });
    if (on) { $("haus-sum-k").textContent = label; hausSum(); }
  }
  $("haus-edit").addEventListener("click", function () { hausMode(false); $("f-plz").focus(); });
  $("roofs").addEventListener("input", function () { if (!$("haus-sum").hidden) $("haus-sum-next").hidden = !state.roofs.some(function (x) { return !(+x.kwp > 0); }); });

  // Ergebnisspalte neben dem Formular mitlaufen lassen: passt sie in den Bildschirm, bleibt sie oben stehen,
  // sonst scrollt sie bis zu ihrem unteren Ende mit und bleibt dann stehen
  (function () {
    var t = $("teaser");
    function fit() { t.style.top = Math.min(80, window.innerHeight - t.offsetHeight - 20) + "px"; t.classList.add("stick"); }
    requestAnimationFrame(fit); window.addEventListener("resize", fit);
    if ("ResizeObserver" in window) { try { new ResizeObserver(fit).observe(t); } catch (e) {} }
  })();

  // ---------- Kauf und Freischaltung über Stripe (Cloudflare Worker, siehe worker/index.js) ----------
  function today() { return new Date().toISOString().slice(0, 10); }
  function nextDay(iso) { var d = new Date(iso + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + 1); return d.toISOString().slice(0, 10); }
  // Kaufzustand für später gezeichnete Knöpfe (Ampel-Ergebnis): Preis, Einführungspreis, Klick-Ablauf
  var BUY = { go: null, price: C.price, intro: false };
  function dateDe(iso) { var p = iso.split("-"); return p[2] + "." + p[1] + "." + p[0]; }
  function api(path, body) {
    return fetch(C.api + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body || {}) })
      .then(function (r) { return r.json().then(function (j) { j.status = r.status; return j; }, function () { return { status: r.status }; }); });
  }
  function setupBuy() {
    // ?vorab=1 schaltet den Kauf vor dem Starttermin frei (nur intern zum Testen, nirgends verlinkt)
    // ?vorab=0 nimmt den gemerkten Vorab-Zugang in diesem Browser wieder weg
    if (/[?&]vorab=0/.test(location.search)) store("sk-pro-vorab", null);
    var vorab = /[?&]vorab=1/.test(location.search) || load("sk-pro-vorab");
    if (/[?&]vorab=1/.test(location.search)) store("sk-pro-vorab", true);
    var early = vorab && C.publicFrom && today() < C.publicFrom;
    var open = C.api && (!C.publicFrom || today() >= C.publicFrom || vorab);
    var intro = C.introUntil && today() <= C.introUntil;
    var price = intro ? C.price : C.regularPrice;
    $("b-price").innerHTML = price + " € <small>einmalig</small>";
    [].forEach.call(document.querySelectorAll(".js-price"), function (el) { el.textContent = price + " €"; });
    var note = [];
    BUY.price = price; BUY.intro = !!intro;
    // Preisfrist (seit 14.12.2026): Tage bis zum Ende des Einführungspreises, letzter Tag zählt mit
    var days = intro ? Math.round((Date.parse(C.introUntil + "T12:00:00Z") - Date.parse(today() + "T12:00:00Z")) / 864e5) + 1 : 0;
    [].forEach.call(document.querySelectorAll(".js-days"), function (el) { el.textContent = days > 1 ? "Noch " + days + " Tage." : "Nur noch heute."; });
    var btn = $("b-btn");
    var heroBuy = [].slice.call(document.querySelectorAll(".js-buy, .hero-ticks"));
    [].forEach.call(document.querySelectorAll(".js-intro"), function (el) { el.hidden = !intro; });
    if (open) {
      btn.href = "#"; btn.textContent = "Bericht freischalten · " + price + " €"; btn.removeAttribute("target");
      // Alle Kauf-Knöpfe (Kopf, Leiste am Handy, Preiskasten) öffnen dieselbe Bezahlseite; ort zeigt, welcher Knopf wirkt
      var busy = false;
      var go = function (e) {
        e.preventDefault(); if (busy) return; busy = true;
        var el = e.currentTarget, label = el.innerHTML, d = {}, a = state.ampel || { ampel: "ohne" };
        for (var k in a) d[k] = a[k];
        d.ort = el.getAttribute("data-ort") || "preisblock";
        track("pro-kauf-klick", d); el.setAttribute("aria-busy", "true"); el.textContent = "Bezahlseite wird geöffnet…";
        api("/checkout").then(function (j) {
          if (j.url) { location.href = j.url; return; }
          throw new Error();
        }).catch(function () {
          busy = false; el.removeAttribute("aria-busy"); el.innerHTML = label;
          $("b-note").textContent = "Die Bezahlseite ließ sich gerade nicht öffnen. Bitte versuch es gleich noch einmal.";
          if (el !== btn) alertBuy();
        });
      };
      BUY.go = go; btn.addEventListener("click", go);
      heroBuy.forEach(function (el) { if (el.classList.contains("js-buy")) el.addEventListener("click", go); });
      stickyBuy();
      note.push('Bezahlung über Stripe mit Karte, Apple Pay, Google Pay oder PayPal. Nach dem Kauf ist der Bericht sofort freigeschaltet, dein <a href="../widerruf.html">Widerrufsrecht</a> erlischt damit. Es gelten die <a href="../agb.html">AGB</a>.');
      if (early) note.push('<strong>Vorab-Zugang aktiv:</strong> Nur dieser Browser kann vor dem ' + dateDe(C.publicFrom) + ' kaufen. Abschalten mit <a href="?vorab=0">?vorab=0</a>.');
    } else {
      heroBuy.forEach(function (el) { el.hidden = true; });
      btn.removeAttribute("href"); btn.classList.remove("btn-on"); btn.setAttribute("aria-disabled", "true");
      btn.textContent = C.publicFrom ? "Kauf ab " + dateDe(C.publicFrom) : "Kauf startet bald";
      note.push('Die Einordnung oben ist schon jetzt kostenlos. Den Start kündige ich auf Instagram an: <a href="https://www.instagram.com/speicherklar/" target="_blank" rel="noopener">@speicherklar</a>.');
    }
    $("b-note").innerHTML = note.join(" ");
  }

  // Fehler beim Öffnen der Bezahlseite aus Kopf oder Leiste: zum Preiskasten springen, dort steht der Hinweis
  function alertBuy() { $("buy").scrollIntoView({ behavior: SCROLL, block: "start" }); }

  // Kauf-Leiste am Handy: sobald die Knöpfe im Kopf nicht im Bild sind, nicht beim Tippen (Tastatur offen), nicht über Preiskasten oder Bericht
  function stickyBuy() {
    var bar = $("buy-sticky");
    if (!bar || !window.IntersectionObserver || !window.matchMedia) return;
    var mq = matchMedia("(max-width:640px)"), seen = {}, typing = false;
    var watch = [document.querySelector(".pro-hero .hero-cta"), $("buy"), $("report-wrap")].filter(Boolean);
    var upd = function () {
      var block = watch.some(function (el) { return seen[el.id || "hero"]; });
      var on = mq.matches && !state.unlocked && !typing && !block;
      bar.hidden = !on; document.body.classList.toggle("buy-sticky-on", on);
    };
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { seen[x.target.id || "hero"] = x.isIntersecting && !x.target.hidden; });
      upd();
    });
    watch.forEach(function (el) { io.observe(el); });
    document.addEventListener("focusin", function (e) { typing = /INPUT|SELECT|TEXTAREA/.test(e.target.tagName); upd(); });
    document.addEventListener("focusout", function () { typing = false; setTimeout(upd, 50); });
    if (mq.addEventListener) mq.addEventListener("change", upd);
    stickyBuy.upd = upd;
  }

  // Zufällige Geräte-ID für das Gerätelimit (keine Gerätedaten, nur eine Zahl in diesem Browser)
  function deviceId() {
    var d = load("sk-pro-geraet");
    if (!d) { d = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : String(Date.now()) + "-" + Math.random().toString(36).slice(2, 12); store("sk-pro-geraet", d); }
    return d;
  }
  var LICENSE = {
    verify: function (key) {
      if (!C.api) return Promise.resolve({ ok: false, msg: "Der Verkauf ist noch nicht gestartet." });
      return api("/validate", { key: key, device: deviceId() }).then(function (j) {
        if (j.ok) return { ok: true, email: j.email || "", until: j.until || "" };
        if (j.status === 404) return { ok: false, msg: "Diesen Schlüssel kenne ich nicht. Bitte kopier ihn genau so, wie er in der Mail oder nach dem Kauf angezeigt wurde." };
        if (j.status === 409) return { ok: false, msg: "Dieser Schlüssel ist schon auf " + (j.max || 3) + " Geräten aktiv. Wenn du ein Gerät gewechselt hast, schreib an kontakt@speicherklar.de, dann gebe ich ihn wieder frei." };
        if (j.status === 410 && j.error === "expired") return { ok: false, expired: true, until: j.until || "", msg: expiredMsg(j.until) };
        if (j.status === 410) return { ok: false, msg: j.error === "refunded" ? "Dieser Kauf wurde erstattet, der Schlüssel gilt nicht mehr." : j.error === "blocked" ? "Dieser Schlüssel ist gesperrt. Bei Fragen: kontakt@speicherklar.de." : "Zu diesem Schlüssel gibt es keine abgeschlossene Zahlung." };
        return { ok: false, net: true, msg: "Die Prüfung hat gerade nicht geklappt. Bitte versuch es gleich noch einmal." };
      }, function () { return { ok: false, net: true, msg: "Keine Verbindung zur Prüfung. Bitte versuch es gleich noch einmal." }; });
    }
  };
  function expiredMsg(until) {
    return "Dein Zugang zu Speicherklar Pro ist " + (until ? "am " + dateDe(until) + " " : "") + "abgelaufen (" + (C.accessDays || 90) + " Tage ab Freischaltung). Deine PDF-Berichte bleiben deine. Brauchst du länger, schreib an kontakt@speicherklar.de, dann verlängere ich kostenlos.";
  }
  function showUntil(until) {
    $("mykey-until").textContent = until ? "Gültig bis " + dateDe(until) + ". " : "";
  }
  function showKey(key) {
    if (!key) return;
    $("mykey-v").textContent = key; $("mykey").hidden = false;
  }
  $("mykey-copy").addEventListener("click", function () {
    var b = this, k = $("mykey-v").textContent;
    var done = function () { b.textContent = "Kopiert"; setTimeout(function () { b.textContent = "Kopieren"; }, 1800); };
    try { navigator.clipboard.writeText(k).then(done, function () { selectKey(); }); } catch (e) { selectKey(); }
  });
  function selectKey() { var r = document.createRange(); r.selectNodeContents($("mykey-v")); var sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); }
  function unlock(key, email, until) {
    showUntil(until);
    state.unlocked = true; state.licEmail = email || ""; $("buy").hidden = true; $("keybox").hidden = true; $("vergleich").hidden = true; if ($("wer")) $("wer").hidden = true;
    [].forEach.call(document.querySelectorAll(".js-buy, .hero-ticks, .frist"), function (el) { el.hidden = true; }); if (stickyBuy.upd) stickyBuy.upd(); $("teaser").classList.add("unlocked");
    BEWERTEN.show("ampel", false);
    showKey(key);
    if (state.result) renderReport();
    else { var m = $("kaufmsg"); m.hidden = false; m.className = "wait-msg ok"; m.textContent = "Speicherklar Pro ist auf diesem Gerät freigeschaltet. Trag dein Angebot ein und klick auf „Angebot prüfen“, dann erscheint der vollständige Bericht."; }
  }
  // Link aus der Schlüssel-Mail: speicherklar.de/pro/#lizenz=SK… (Hash, geht nicht an einen Server)
  function keyFromLink() {
    var m = /[#&]lizenz=([^&]+)/.exec(location.hash); if (!m) return false;
    history.replaceState(null, "", location.pathname + location.search);
    if (load(KEY_LIC)) return false;
    $("keybox").open = true; $("f-key").value = decodeURIComponent(m[1]);
    setTimeout(function () { $("keyform").requestSubmit ? $("keyform").requestSubmit() : $("keybtn").click(); }, 50);
    return true;
  }
  $("keyform").addEventListener("submit", function (e) {
    e.preventDefault();
    var key = $("f-key").value.trim(), msg = $("keymsg"), btn = $("keybtn");
    if (key.length < 6) { msg.textContent = "Bitte gib deinen Lizenzschlüssel ein."; msg.className = "wait-msg err"; return; }
    btn.disabled = true; btn.textContent = "Prüfe…";
    LICENSE.verify(key).then(function (res) {
      btn.disabled = false; btn.textContent = "Freischalten";
      if (res.ok) { store(KEY_LIC, { key: key, email: res.email, until: res.until, at: Date.now() }); msg.textContent = ""; track("pro-freigeschaltet"); unlock(key, res.email, res.until); if (state.result) $("report-wrap").scrollIntoView({ behavior: SCROLL }); }
      else { msg.textContent = res.msg; msg.className = "wait-msg err"; }
    });
  });
  // Schlüssel vergessen: Mail an die Kaufadresse, die Seite verrät nicht, ob es einen Kauf gibt
  $("recform").addEventListener("submit", function (e) {
    e.preventDefault();
    var em = $("f-recmail").value.trim(), msg = $("recmsg"), btn = $("recbtn");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)) { msg.textContent = "Bitte gib die E-Mail-Adresse ein, mit der du gekauft hast."; msg.className = "wait-msg err"; return; }
    if (!C.api) { msg.textContent = "Der Verkauf ist noch nicht gestartet."; msg.className = "wait-msg err"; return; }
    btn.disabled = true;
    api("/recover", { email: em }).then(function (j) {
      btn.disabled = false;
      if (j.ok) { msg.className = "wait-msg ok"; msg.textContent = "Wenn es zu dieser Adresse einen Kauf gibt, kommt der Schlüssel in wenigen Minuten per Mail. Schau auch im Spam-Ordner nach."; track("pro-schluessel-mail"); }
      else { msg.className = "wait-msg err"; msg.textContent = j.error || "Das hat gerade nicht geklappt. Bitte versuch es gleich noch einmal."; }
    }, function () { btn.disabled = false; msg.className = "wait-msg err"; msg.textContent = "Keine Verbindung. Bitte versuch es gleich noch einmal."; });
  });
  // Rückkehr von Stripe: ?kauf=<Checkout-ID> → Kauf prüfen, Schlüssel ausgeben und speichern
  function afterPurchase() {
    var m = /[?&]kauf=(cs_[A-Za-z0-9_]+)/.exec(location.search); if (!m) return false;
    history.replaceState(null, "", location.pathname);
    var msg = $("kaufmsg"); msg.hidden = false; msg.className = "wait-msg"; msg.textContent = "Danke! Dein Kauf wird geprüft…";
    var tries = 0;
    (function check() {
      api("/verify", { session: m[1], device: deviceId() }).then(function (j) {
        if (j.key) {
          store(KEY_LIC, { key: j.key, email: j.email, until: j.until || "", at: Date.now() }); track("pro-gekauft");
          msg.textContent = "Danke für deinen Kauf! Der Bericht ist freigeschaltet." + (j.mailed ? " Deinen Lizenzschlüssel bekommst du auch per Mail." : "");
          unlock(j.key, j.email, j.until);
          setTimeout(function () { $("report-wrap").scrollIntoView({ behavior: SCROLL }); }, 400);
        } else if (j.status === 402 && ++tries < 5) setTimeout(check, 3000);
        else { msg.className = "wait-msg err"; msg.textContent = (j.error || "Der Kauf ließ sich gerade nicht prüfen.") + " Lad die Seite in einer Minute neu oder schreib an kontakt@speicherklar.de."; }
      }, function () { msg.className = "wait-msg err"; msg.textContent = "Keine Verbindung zur Prüfung. Lad die Seite gleich neu, dein Kauf geht nicht verloren."; history.replaceState(null, "", location.pathname + "?kauf=" + m[1]); });
    })();
    return true;
  }
  // Gespeicherten Schlüssel nachprüfen: offline bleibt freigeschaltet bis zum gespeicherten Ablaufdatum,
  // nur ein ausdrücklich ungültiger oder abgelaufener Schlüssel sperrt
  var KEY_EXP = "sk-pro-abgelaufen";
  function expire(until) { store(KEY_LIC, null); store(KEY_EXP, until || "?"); location.reload(); }
  function showExpired() {
    var u = load(KEY_EXP); if (!u) return;
    store(KEY_EXP, null);
    var m = $("kaufmsg"); m.hidden = false; m.className = "wait-msg err"; m.textContent = expiredMsg(u === "?" ? "" : u);
  }
  function restoreLicense() {
    showExpired();
    var lic = load(KEY_LIC); if (!lic || !lic.key) return;
    // Auch ohne Verbindung: nach dem gespeicherten letzten Tag ist Schluss
    if (lic.until && today() > lic.until) { expire(lic.until); return; }
    // Sofort freischalten, dann bei jedem Aufruf beim Worker gegenprüfen. Ohne Verbindung bleibt es freigeschaltet;
    // ein unbekannter, erstatteter, gesperrter oder abgelaufener Schlüssel wird entfernt.
    unlock(lic.key, lic.email, lic.until);
    LICENSE.verify(lic.key).then(function (res) {
      if (res.ok) { store(KEY_LIC, { key: lic.key, email: res.email || lic.email, until: res.until || "", at: Date.now() }); showUntil(res.until); }
      else if (res.expired) expire(res.until);
      else if (!res.net) { store(KEY_LIC, null); location.reload(); }
    });
  }

  // ---------- Bericht ----------
  function sizeChart(r) {
    var rows = r.rows.filter(function (x) { return Math.abs(x.cap - Math.round(x.cap)) < 1e-9 || Math.abs(x.cap - r.cap) < 1e-9; });
    var W = 640, H = 260, box = { l: 70, t: 22, w: W - 70 - 12, h: H - 22 - 46 };
    var vals = rows.map(function (x) { return x.net; }), max = Math.max(0, Math.max.apply(null, vals)), min = Math.min(0, Math.min.apply(null, vals));
    var step = DRAW.niceStep(max - min || 1, 5), top = Math.ceil(max / step) * step, bot = Math.floor(min / step) * step; if (top === bot) top = bot + step;
    var X = function (c) { return box.l + box.w * c / PRO.MAXCAP; }, Y = function (v) { return box.t + box.h * (top - v) / (top - bot); };
    var s = "";
    for (var v = bot; v <= top + 1e-9; v += step) {
      s += '<line class="grid' + (Math.abs(v) < 1e-9 ? " zero" : "") + '" x1="' + box.l + '" x2="' + (box.l + box.w) + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '"/>';
      s += '<text class="ax" x="' + (box.l - 8) + '" y="' + (Y(v) + 4).toFixed(1) + '" text-anchor="end">' + (v < 0 ? "−" : v > 0 ? "+" : "") + nf0.format(Math.abs(v)) + " €</text>";
    }
    for (var c = 0; c <= PRO.MAXCAP; c += 2) s += '<text class="ax" x="' + X(c).toFixed(1) + '" y="' + (box.t + box.h + 18) + '" text-anchor="middle">' + c + "</text>";
    s += '<text class="ax" x="' + (box.l + box.w) + '" y="' + (H - 4) + '" text-anchor="end">Speichergröße in kWh (nutzbar)</text>';
    var tolTop = Y(r.best.net), tolBot = Y(r.best.net - r.tol);
    s += '<rect class="tolband" x="' + box.l + '" width="' + box.w + '" y="' + tolTop.toFixed(1) + '" height="' + Math.max(1, tolBot - tolTop).toFixed(1) + '"/>';
    var ints = rows.filter(function (x) { return Math.abs(x.cap - Math.round(x.cap)) < 1e-9; });
    s += '<path class="sline s0" d="' + ints.map(function (x, i) { return (i ? "L" : "M") + X(x.cap).toFixed(1) + "," + Y(x.net).toFixed(1); }).join("") + '"/>';
    function mark(x, cls, label, below) {
      var px = X(x.cap), py = Y(x.net), ly = below ? py + 20 : py - 10;
      var anchor = px < box.l + 40 ? "start" : px > box.l + box.w - 40 ? "end" : "middle";
      return '<circle class="mk ' + cls + '" cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="6"/><text class="mklabel ' + cls + '" x="' + px.toFixed(1) + '" y="' + ly.toFixed(1) + '" text-anchor="' + anchor + '">' + label + "</text>";
    }
    var same = Math.abs(r.rec.cap - r.cap) < 0.5;
    if (!same && r.rec.cap > 0) s += mark(r.rec, "rec", "Empfehlung " + kwh(r.rec.cap), r.offer.net > r.rec.net && Math.abs(r.offer.cap - r.rec.cap) < 8);
    s += mark(r.offer, "off", "Angebot " + kwh(r.cap), !same && r.offer.net < r.rec.net && Math.abs(r.offer.cap - r.rec.cap) < 8);
    return '<svg class="rchart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Bilanz nach Lebensdauer je Speichergröße">' + s + "</svg>" +
      '<div class="clegend"><span><i class="sw sl s0"></i>Bilanz nach ' + state.input.life + ' Jahren</span><span><i class="sw tolsw"></i>fast so gut wie die beste Größe</span><span><i class="sw dotoff"></i>Angebot</span>' + (same ? "" : '<span><i class="sw dotrec"></i>Empfehlung</span>') + "</div>";
  }

  function pvChart(r, curName, altName) {
    var A = r.pvSize.rows, B = r.pvAlt.rows, W = 640, H = 270, box = { l: 74, t: 24, w: W - 74 - 14, h: H - 24 - 50 };
    var all = A.concat(B).map(function (x) { return x.total; }), max = Math.max(0, Math.max.apply(null, all)), min = Math.min(0, Math.min.apply(null, all));
    var step = DRAW.niceStep(max - min || 1, 5), top = Math.ceil(max / step) * step, bot = Math.floor(min / step) * step; if (top === bot) top = bot + step;
    var k0 = A[0].K, k1 = A[A.length - 1].K, X = function (k) { return box.l + box.w * (k - k0) / ((k1 - k0) || 1); }, Y = function (v) { return box.t + box.h * (top - v) / (top - bot); };
    var s = "";
    for (var v = bot; v <= top + 1e-9; v += step) {
      s += '<line class="grid' + (Math.abs(v) < 1e-9 ? " zero" : "") + '" x1="' + box.l + '" x2="' + (box.l + box.w) + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '"/>';
      s += '<text class="ax" x="' + (box.l - 8) + '" y="' + (Y(v) + 4).toFixed(1) + '" text-anchor="end">' + (v < 0 ? "−" : v > 0 ? "+" : "") + nf0.format(Math.abs(v)) + " €</text>";
    }
    var tstep = DRAW.niceStep(k1 - k0 || 1, 6);
    for (var k = Math.ceil(k0 / tstep) * tstep; k <= k1 + 1e-9; k += tstep) s += '<text class="ax" x="' + X(k).toFixed(1) + '" y="' + (box.t + box.h + 18) + '" text-anchor="middle">' + nf1.format(k).replace(",0", "") + "</text>";
    s += '<text class="ax" x="' + (box.l + box.w) + '" y="' + (H - 4) + '" text-anchor="end">PV-Leistung in kWp, jeweils mit passendem Speicher</text>';
    var line = function (rows, cls) { return '<path class="sline ' + cls + '" d="' + rows.map(function (x, i) { return (i ? "L" : "M") + X(x.K).toFixed(1) + "," + Y(x.total).toFixed(1); }).join("") + '"/>'; };
    s += line(B, "s2 alt") + line(A, "s0");
    var mk = function (x, cls, label, below) {
      var px = X(x.K), py = Y(x.total), anchor = px < box.l + 50 ? "start" : px > box.l + box.w - 50 ? "end" : "middle";
      return '<circle class="mk ' + cls + '" cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="6"/><text class="mklabel ' + cls + '" x="' + px.toFixed(1) + '" y="' + (below ? py + 20 : py - 10).toFixed(1) + '" text-anchor="' + anchor + '">' + label + "</text>";
    };
    var bo = r.pvSize.best, of = r.pvSize.offer;
    if (bo !== of) s += mk(bo, "rec", "beste " + kwp(bo.K), false);
    s += mk(of, "off", "Angebot " + kwp(of.K), bo !== of && Math.abs(X(bo.K) - X(of.K)) < 120);
    return '<svg class="rchart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Bilanz je PV-Größe mit passendem Speicher">' + s + "</svg>" +
      '<div class="clegend"><span><i class="sw sl s0"></i>' + curName + ' (deine Annahme)</span><span><i class="sw sl s2"></i>' + altName + '</span><span><i class="sw dotoff"></i>Angebot</span>' + (bo !== of ? '<span><i class="sw dotrec"></i>beste Größe</span>' : "") + "</div>";
  }

  function dayText(m, name) {
    var socMax = Math.max.apply(null, m.soc), full = -1, imp = 0;
    for (var h = 0; h < 24; h++) { imp += m.imp[h]; if (full < 0 && m.soc[h] >= 0.95) full = h; }
    return full >= 0 ? "Im " + name + " ist der Speicher im Schnitt gegen " + (full + 1) + " Uhr voll. Aus dem Netz kommen " + nf1.format(imp) + " kWh am Tag."
      : "Im " + name + " erreicht der Speicher im Schnitt höchstens " + Math.round(socMax * 100) + " % Füllstand" + (socMax >= 0.8 ? ", an sonnigen Tagen wird er voll, an trüben nicht" : "") + ". Aus dem Netz kommen " + nf1.format(imp) + " kWh am Tag.";
  }

  function renderReport() {
    var r = state.result, o = state.input, life = o.life, same = Math.abs(r.rec.cap - r.cap) < 0.5;
    var v = VERDICT[r.verdict], t = PRO.teaser(r), off = r.offer, rec = r.rec;
    var stand = new Date().toLocaleDateString("de-DE", { day: "2-digit", month: "2-digit", year: "numeric" });
    var roofsTxt = o.roofs.map(function (x) { return nf1.format(x.kwp) + " kWp " + ASPECT_NAME[String(x.aspect)] + " " + x.tilt + "°"; }).join(", ");
    var h = "";

    h += '<header class="rhead"><div class="eyebrow">Speicherklar Pro · Angebots-Check · ' + stand + "</div>" +
      "<h1>" + (o.model ? esc(o.model) + ", " : "") + kwp(r.kwp) + " und " + kwh(r.cap) + " Speicher</h1>" +
      '<p class="rmeta">' + roofsTxt + " · " + o.region.area + " (" + o.region.n + ") · " + nf0.format(o.cons) + " kWh Haushalt" +
      (o.ev ? " · " + nf0.format(o.ev) + " kWh E-Auto" : "") + (o.hp ? " · " + nf0.format(o.hp) + " kWh Wärmepumpe" : "") + "</p></header>";

    // 1 Ergebnis
    h += '<section class="rsec"><h2><span>1</span>Ergebnis auf einen Blick</h2>';
    var lead = v[2] + " ";
    if (r.verdict === "gross") lead += "Mit " + kwh(rec.cap) + " statt " + kwh(r.cap) + " zahlst du geschätzt " + euro(off.cost - rec.cost) + " weniger und hast nach " + life + " Jahren " + (rec.net >= off.net ? euro(rec.net - off.net) + " mehr übrig." : "fast gleich viel übrig.");
    else if (r.verdict === "klein") lead += "Mit " + kwh(rec.cap) + " statt " + kwh(r.cap) + " hättest du nach " + life + " Jahren rund " + euro(rec.net - off.net) + " mehr übrig, bei geschätzt " + euro(rec.cost - off.cost) + " höherem Preis.";
    else if (r.verdict === "passt") lead += off.net >= 0 ? "Der Speicher holt seine Kosten nach etwa " + nf1.format(off.payback) + " Jahren herein." : "";
    else lead += "Nach " + life + " Jahren fehlen beim Angebot rund " + euro(-off.net) + ". Ohne Speicher stehst du wirtschaftlich besser da.";
    var pv = r.pvSize, pvo = pv.offer, pvr = pv.rec;
    if (pv.verdict === "mehr") lead += " Bei der PV-Anlage lohnt sich mehr Leistung: Mit " + kwp(pvr.K) + " statt " + kwp(pv.Ko) + " blieben nach " + PRO.PVLIFE + " Jahren rund " + euro(pvr.total - pvo.total) + " mehr übrig, dann am besten mit " + kwh(pvr.bestCap) + " Speicher.";
    else if (pv.verdict === "weniger") lead += " Bei der PV-Anlage reichen " + kwp(pvr.K) + " statt " + kwp(pv.Ko) + ": fast dasselbe Ergebnis bei geschätzt " + euro(pvo.pvCost - pvr.pvCost) + " weniger Anschaffung.";
    else if (pv.verdict === "offen") lead += " Die PV-Anlage passt. Jedes weitere kWp würde sich lohnen, wenn dein Dach Platz hat.";
    else lead += " Die Größe der PV-Anlage passt.";
    h += '<p class="rlead">' + lead + "</p>";
    if (r.years) h += '<p class="fine">Gerechnet Stunde für Stunde mit Sonne, Wolken und Lufttemperatur im ' + o.region.area + " und gegengeprüft mit allen zehn echten Wetterjahren " + r.years[0].year + "–" + r.years[r.years.length - 1].year + " (Abschnitt 6).</p>";
    h += '<div class="amps">' + amps(t, o) + "</div>";
    var cols = same || r.verdict === "nolohn" ? [["Angebot · " + kwh(r.cap), off]] : [["Angebot · " + kwh(r.cap), off], ["Empfehlung · " + kwh(rec.cap), rec]];
    var autPct = function (a) { return a > 0.99 ? "über 99 %" : Math.round(a * 100) + " %"; };
    var row = function (label, f, note) { return "<tr><td>" + label + (note ? " <small>" + note + "</small>" : "") + "</td>" + cols.map(function (c) { return '<td class="num">' + f(c[1]) + "</td>"; }).join("") + "</tr>"; };
    h += '<div class="tablewrap"><table class="rtab"><thead><tr><th><span class="sr-only">Kennzahl</span></th>' + cols.map(function (c) { return "<th>" + c[0] + "</th>"; }).join("") + "</tr></thead><tbody>" +
      row("Preis Speicher", function (x) { return euro(x.cost) + (x === off && !r.storeEst && !r.invDed ? "" : "*"); }) +
      row("Zusätzlich selbst genutzt", function (x) { return nf0.format(x.extra) + " kWh/Jahr"; }) +
      row("Ersparnis pro Jahr", function (x) { return euro(x.save); }) +
      row("Amortisation", function (x) { return isFinite(x.payback) ? nf1.format(x.payback) + " Jahre" : "nie"; }) +
      row("Bilanz nach " + life + " Jahren", function (x) { return '<b class="' + (x.net >= 0 ? "pos" : "neg") + '">' + signed(x.net) + "</b>"; }) +
      row("Autarkie", function (x) { return autPct(r.base.autarky) + " → " + autPct(x.r.autarky); }, "ohne → mit Speicher") +
      "</tbody></table></div>";
    // Spanne statt eines Einzelwerts (Entwurf 19.12.2026): kurz hier, die drei Fälle in Abschnitt 6
    if (r.cases) h += '<p class="spanne"><b>Spanne:</b> Bringt der Speicher weniger, steht das Angebot nach ' + r.cases[0].life + " Jahren bei " + signed(r.cases[0].offerNet) + ", bringt er mehr, nach " + r.cases[2].life + " Jahren bei " + signed(r.cases[2].offerNet) + ". Beste Größe dann " + r.cases.map(function (c) { return c.best ? kwh(c.best) : "ohne Speicher"; }).filter(function (x, i) { return i !== 1; }).join(" bzw. ") + " (Abschnitt 6).</p>";
    // Über 99 % zeigt der Bericht nicht als 100 %: Schnee, Reserve und Alterung fehlen im Modell (seit 04.12.2026)
    if (cols.some(function (c) { return c[1].r.autarky > 0.99; }))
      h += '<p class="fine">Über 99 % gilt für die Rechnung. Schnee auf den Modulen, eine Reserve, die der Speicher nicht abgibt, und die Alterung des Akkus sind darin nicht enthalten. Im echten Haus bleibt deshalb meist etwas Netzbezug, vor allem in schneereichen Wintern.</p>';
    if (r.invDed) h += '<p class="fine">Im Speicherpreis steckt laut deiner Angabe der Wechselrichter. Den bräuchtest du auch ohne Speicher. Der Bericht zieht dafür geschätzte ' + euro(r.invDed) + " ab (Mitte der Spanne " + nf0.format(MARKT.WECHSELRICHTER.lo) + "–" + nf0.format(MARKT.WECHSELRICHTER.hi) + " € für einen normalen Wechselrichter) und rechnet den Speicher mit " + euro(r.store) + '. Mit dem Preis der Anlage ohne Speicher wird die Rechnung genau.</p>';
    else if (r.storeInv) h += '<p class="fine">Im Speicherpreis steckt laut deiner Angabe der Wechselrichter. Der Bericht zählt den ganzen Betrag als Speicherkosten. Weil du einen Wechselrichter auch ohne Speicher bräuchtest, schneidet der Speicher hier etwas schlechter ab als in Wirklichkeit, und die Empfehlung fällt eher klein aus. Mit dem Preis der Anlage ohne Speicher wird die Rechnung genau.</p>';
    h += '<p class="fine">* geschätzt: ' + (r.storeEst ? "Speicherpreis aus der Marktspanne, weil das Angebot ihn nicht einzeln nennt. " : r.invDed ? "Speicherpreis ohne den geschätzten Wechselrichter (siehe oben). " : "") +
      "Für andere Größen zählt " + Math.round(PRO.FIX * 100) + " % des Speicherpreises als fester Anteil (Wechselrichter, Montage), der Rest wächst mit der Kapazität.</p></section>";

    // 2 Größe
    var mc = r.store * (1 - PRO.FIX) / r.cap, lastWorth = 0;
    r.marginal.forEach(function (m) { if (m.add * life >= mc) lastWorth = m.cap; });
    h += '<section class="rsec"><h2><span>2</span>Welche Speichergröße passt</h2>';
    h += "<p>Die Linie zeigt für jede Speichergröße, was nach " + life + " Jahren übrig bleibt: Ersparnis minus Anschaffung. Im grauen Band liegen Größen, die höchstens " + euro(r.tol) + " schlechter abschneiden als die beste. Die Empfehlung ist die kleinste Größe in diesem Band, weil ein kleinerer Speicher weniger Geld bindet.</p>";
    h += '<div class="chartwrap">' + sizeChart(r) + "</div>";
    h += "<p>Jede zusätzliche kWh kostet bei diesem Angebot etwa <b>" + euro(mc) + "</b>. Damit sie sich in " + life + " Jahren bezahlt macht, muss sie <b>" + euro(mc / life) + " im Jahr</b> sparen. " +
      (lastWorth > 0 ? "Das schafft jede kWh bis " + lastWorth + " kWh, danach bringt eine weitere kWh weniger, als sie kostet." : "Das schafft schon die erste kWh nicht.") + "</p>";
    var upto = Math.min(PRO.MAXCAP, Math.max(Math.ceil(r.cap), r.best.cap) + 2);
    h += '<div class="tablewrap"><table class="rtab mtab"><thead><tr><th>Größe</th><th>Ersparnis/Jahr</th><th>diese kWh bringt</th><th>Bilanz nach ' + life + " J.</th></tr></thead><tbody>";
    r.rows.filter(function (x) { return x.cap >= 1 && x.cap <= upto && (Math.abs(x.cap - Math.round(x.cap)) < 1e-9); }).forEach(function (x) {
      var m = r.marginal.filter(function (y) { return y.cap === x.cap; })[0];
      var isOff = Math.abs(x.cap - r.cap) < 0.5, isRec = x.cap === rec.cap;
      h += "<tr" + (isOff ? ' class="hl-off"' : isRec ? ' class="hl-rec"' : "") + "><td>" + x.cap + " kWh" + (isOff ? " <small>≈ Angebot</small>" : isRec ? " <small>Empfehlung</small>" : "") + '</td><td class="num">' + euro(x.save) + '</td><td class="num">' + (m ? "+" + euro(m.add) + "/Jahr" : "") + '</td><td class="num ' + (x.net >= 0 ? "pos" : "neg") + '">' + signed(x.net) + "</td></tr>";
    });
    h += "</tbody></table></div></section>";

    // 3 PV-Größe und beste Kombination
    var curName = o.eeg === "reform" ? "EEG 2027" : "EEG heute", altName = o.eeg === "reform" ? "EEG heute" : "EEG 2027", pa = r.pvAlt;
    h += '<section class="rsec"><h2><span>3</span>Passt die Größe der PV-Anlage?</h2>';
    h += "<p>Hier rechnet der Bericht PV-Anlage und Speicher zusammen: für jede Anlagengröße mit dem jeweils passenden Speicher. Die PV-Anlage zählt über " + PRO.PVLIFE + " Jahre, so lange läuft die EEG-Vergütung, der Speicher über " + life + " Jahre. " +
      (pv.maxGiven ? "Größer als " + kwp(pv.Kmax) + " geht nicht, so viel passt laut deinen Angaben aufs Dach." : "Wie viel aufs Dach passt, hast du nicht angegeben. Deshalb prüft der Bericht nur kleinere Anlagen als im Angebot.") + "</p>";
    h += '<div class="chartwrap">' + pvChart(r, curName, altName) + "</div>";
    h += "<p>Beste Kombination mit deinen Annahmen (" + curName + "): <b>" + kwp(pv.best.K) + " und " + kwh(pv.best.bestCap) + " Speicher</b>, Bilanz <b>" + signed(pv.best.total) + "</b>. Das Angebot mit " + kwp(pv.Ko) + " kommt mit passendem Speicher auf " + signed(pvo.total) + ". " +
      "Mit " + altName + " wäre es " + kwp(pa.best.K) + " und " + kwh(pa.best.bestCap) + " Speicher" + (Math.abs(pa.best.K - pv.best.K) >= 2 ? ". Die Einspeiseregeln ändern also die richtige Größe deutlich, und welche gilt, hängt vom Tag der Inbetriebnahme ab." : ". Die richtige Größe hängt hier kaum von den Einspeiseregeln ab.") + "</p>";
    var pick = pv.rows.filter(function (x, i, a) { return x === pv.best || x === pv.rec || x.isOffer || i === 0 || i === a.length - 1 || i % Math.max(1, Math.ceil(a.length / 6)) === 0; });
    h += '<div class="tablewrap"><table class="rtab"><thead><tr><th>PV-Leistung</th><th>Erzeugung/Jahr</th><th>PV allein, ' + PRO.PVLIFE + ' J.</th><th>passender Speicher</th><th>zusammen</th></tr></thead><tbody>';
    pick.forEach(function (x) {
      var tag = x.isOffer ? " <small>Angebot</small>" : x === pv.best ? " <small>beste</small>" : x === pv.rec && pv.verdict !== "passt" && pv.verdict !== "offen" ? " <small>Empfehlung</small>" : "";
      h += "<tr" + (x.isOffer ? ' class="hl-off"' : x === pv.best ? ' class="hl-rec"' : "") + "><td>" + kwp(x.K) + tag + '</td><td class="num">' + nf0.format(Math.round(x.gen / 10) * 10) + ' kWh</td><td class="num ' + (x.pvNet >= 0 ? "pos" : "neg") + '">' + signed(x.pvNet) + '</td><td class="num">' + (x.bestCap ? x.bestCap + " kWh" : "keiner") + '</td><td class="num"><b class="' + (x.total >= 0 ? "pos" : "neg") + '">' + signed(x.total) + "</b></td></tr>";
    });
    h += "</tbody></table></div>";
    h += '<p class="fine">' + (r.pvPriceEst ? "PV-Preis geschätzt, weil das Angebot den Speicher nicht einzeln nennt oder der Gesamtpreis fehlt. " : "") + "Preis für andere Größen: " + Math.round(PRO.FIX_PV * 100) + " % des PV-Preises fest (Gerüst, Zählerschrank, Anmeldung), der Rest je kWp. Vergütung nach EEG für Inbetriebnahme bis 31.12.2026: 7,70 ct bis 10 kWp, 6,66 ct für den Teil bis 40 kWp, anteilig gemittelt. Für Anlagen ab 01.01.2027 ist die Vergütung noch nicht beschlossen (Stand 24.11.2026).</p></section>";

    // 4 Jahreszeiten
    h += '<section class="rsec"><h2><span>4</span>November gegen Juli</h2>';
    h += "<p>Ein durchschnittlicher Tag mit deinem Speicher (" + kwh(r.cap) + "). Im Sommer reicht der Überschuss meist, um ihn zu füllen, im Winter fehlt er. Ein größerer Speicher hilft im Winter deshalb kaum.</p>";
    h += DRAW.dayChart([r.days[6], r.days[10]], ["Juli", "November"]);
    h += "<p>" + dayText(r.days[6], "Juli") + " " + dayText(r.days[10], "November") + "</p></section>";

    // 4 Preise
    h += '<section class="rsec"><h2><span>5</span>Preis-Check</h2>';
    if (r.storeEst) h += "<p>Das Angebot nennt den Speicher nicht einzeln. Der Bericht rechnet mit geschätzten <b>" + euro(r.store) + "</b> (" + euro(r.store / r.cap) + " je kWh, Mitte der Marktspanne). Frag nach dem Preis ohne Speicher, dann wird der Check genau.</p>";
    else if (r.invDed) h += "<p>Speicher ohne Wechselrichter: <b>" + euro(r.storePerKwh) + " je kWh</b> nutzbar, geschätzt mit " + euro(r.invDed) + " für den Wechselrichter, die von deinem Betrag abgezogen sind. Üblich sind " + nf0.format(r.storeBand.lo) + "–" + nf0.format(r.storeBand.hi) + " € je kWh inklusive Einbau" + (r.cap < MARKT.SPEICHER.kleinBis ? ", bei kleinen Speichern etwas mehr" : "") + ". Einordnung: <b>" + RATE[r.storeRate][1] + "</b>. Liegt der echte Wechselrichter-Preis 500 € höher oder niedriger, verschiebt sich der Wert um rund " + euro(500 / r.cap) + " je kWh.</p>";
    else if (r.storeInv) h += "<p>Speicher mit Wechselrichter: <b>" + euro(r.storePerKwh) + " je kWh</b> nutzbar. Die übliche Spanne von " + nf0.format(r.storeBand.lo) + "–" + nf0.format(r.storeBand.hi) + " € je kWh gilt für den Aufpreis gegenüber der Anlage ohne Speicher. Weil der Wechselrichter in deinem Betrag steckt, lässt sich der Preis damit nicht vergleichen. Dasselbe gilt für den Preis der PV-Anlage: Ohne Wechselrichter wirkt sie günstiger, als sie ist.</p>";
    else h += "<p>Speicher: <b>" + euro(r.storePerKwh) + " je kWh</b> nutzbar. Üblich sind " + nf0.format(r.storeBand.lo) + "–" + nf0.format(r.storeBand.hi) + " € je kWh inklusive Einbau" + (r.cap < MARKT.SPEICHER.kleinBis ? ", bei kleinen Speichern etwas mehr" : "") + ". Einordnung: <b>" + RATE[r.storeRate][1] + "</b>.</p>";
    if (r.pvRate) h += "<p>PV-Anlage ohne Speicher: <b>" + euro(r.pv) + "</b>, also <b>" + euro(r.pvPerKwp) + " je kWp</b>. Für " + nf1.format(r.kwp) + " kWp sind " + nf0.format(r.pvBand.lo) + "–" + nf0.format(r.pvBand.hi) + " € je kWp üblich. Einordnung: <b>" + RATE[r.pvRate][1] + "</b>." + (r.storeEst ? " Weil der Speicherpreis geschätzt ist, ist auch dieser Wert nur ein Anhaltspunkt." : r.invDed ? " Darin steckt der geschätzte Wechselrichter mit " + euro(r.invDed) + "." : "") + "</p>";
    else if (!r.storeInv) h += "<p>Für den Preis der PV-Anlage fehlt der Gesamtpreis im Angebot.</p>";
    h += '<p class="fine">Marktspannen Stand ' + MARKT.STAND + ": " + MARKT.QUELLEN.join("; ") + ". Teurer kann berechtigt sein, etwa bei schwieriger Montage, neuem Zählerschrank oder Notstrom. Dann sollte das im Angebot stehen.</p></section>";

    // 5 Szenarien
    var same5 = r.scen.filter(function (s) { return s.verdict === r.verdict; }).length;
    h += '<section class="rsec"><h2><span>6</span>Wie stabil ist das Ergebnis?</h2>';
    // Drei Fälle statt eines Einzelwerts (Entwurf 19.12.2026), oben in Abschnitt 6
    if (r.cases) {
      var C = r.cases, cn = { vorsichtig: "Speicher bringt weniger", basis: "Deine Annahmen", guenstig: "Speicher bringt mehr" };
      var crow = function (label, f) { return "<tr><td>" + label + "</td>" + C.map(function (c) { return '<td class="num' + (c.key === "basis" ? " hl-base" : "") + '">' + f(c) + "</td>"; }).join("") + "</tr>"; };
      h += '<p>Die Zahlen in Abschnitt 1 gelten für deine Annahmen. Strompreis und Lebensdauer des Speichers kennt niemand genau. Deshalb rechnet der Bericht zwei weitere Fälle, in denen sich beides gemeinsam verschiebt.</p>';
      h += '<div class="tablewrap"><table class="rtab"><thead><tr><th><span class="sr-only">Kennzahl</span></th>' + C.map(function (c) { return "<th>" + cn[c.key] + "</th>"; }).join("") + "</tr></thead><tbody>" +
        crow("Strompreis", function (c) { return nf0.format(c.price) + " ct"; }) +
        crow("Speicher hält", function (c) { return c.life + " Jahre"; }) +
        crow("Bilanz Angebot · " + kwh(r.cap), function (c) { return '<b class="' + (c.offerNet >= 0 ? "pos" : "neg") + '">' + signed(c.offerNet) + "</b>"; }) +
        crow("Beste Größe", function (c) { return c.best ? kwh(c.best) : "ohne Speicher"; }) +
        crow("Bilanz beste Größe", function (c) { return '<span class="' + (c.bestNet >= 0 ? "pos" : "neg") + '">' + signed(c.bestNet) + "</span>"; }) +
        crow("Einordnung", function (c) { return VERDICT[c.verdict][1]; }) + "</tbody></table></div>";
      var yTxt = "";
      if (r.years) { var on = r.years.map(function (y) { return y.offerNet; }); yTxt = " Das Wetter allein verschiebt die Bilanz des Angebots weniger: In den echten Jahren " + r.years[0].year + "–" + r.years[r.years.length - 1].year + " lag sie zwischen " + signed(Math.min.apply(null, on)) + " und " + signed(Math.max.apply(null, on)) + " (unten)."; }
      h += '<p class="fine">Speicher bringt weniger: Strompreis ' + PRO.CASE_CT + " ct niedriger und Speicher " + PRO.CASE_J + " Jahre kürzer als deine Annahmen. Speicher bringt mehr: " + PRO.CASE_CT + " ct höher und " + PRO.CASE_J + " Jahre länger. Kein Fall ist eine Vorhersage oder Zusage." + yTxt + "</p>";
    }
    h += '<h3 class="rsub">Jede Annahme einzeln</h3>';
    h += "<p>Niemand weiß, wie sich Strompreis und Regeln entwickeln. Deshalb rechnet der Bericht dein Angebot mit veränderten Annahmen nach. In <b>" + same5 + " von " + r.scen.length + "</b> Fällen bleibt die Einordnung gleich" + (same5 === r.scen.length ? ". Das Ergebnis ist robust." : ". Wo sie sich ändert, lohnt ein zweiter Blick.") + "</p>";
    h += '<div class="tablewrap"><table class="rtab"><thead><tr><th>Annahme</th><th>beste Größe</th><th>Bilanz Angebot</th><th>Einordnung</th></tr></thead><tbody>';
    r.scen.forEach(function (s, i) {
      h += "<tr" + (i === 0 ? ' class="hl-base"' : "") + "><td>" + s.name + '</td><td class="num">' + (s.best ? s.best + " kWh" : "ohne") + '</td><td class="num ' + (s.offerNet >= 0 ? "pos" : "neg") + '">' + signed(s.offerNet) + "</td><td>" + VERDICT[s.verdict][1] + "</td></tr>";
    });
    h += "</tbody></table></div>";
    if (r.years) {
      var Y = r.years, ys = Y.filter(function (y) { return y.verdict === r.verdict; }).length;
      var bs = Y.map(function (y) { return y.best; }), bmin = Math.min.apply(null, bs), bmax = Math.max.apply(null, bs);
      var bTxt = bmin === bmax ? (bmin ? "in jedem Jahr bei " + kwh(bmin) : "in jedem Jahr bei „ohne Speicher“") : "zwischen " + (bmin ? kwh(bmin) : "ohne") + " und " + kwh(bmax);
      h += '<h3 class="rsub wxyears">Zehn echte Wetterjahre</h3>';
      h += "<p>Auch das Wetter schwankt von Jahr zu Jahr. Deshalb rechnet der Bericht dein Angebot zusätzlich mit jedem Jahr von " + Y[0].year + " bis " + Y[Y.length - 1].year + " im " + o.region.area + ", Stunde für Stunde so, wie die Sonne damals schien. In <b>" + ys + " von " + Y.length + "</b> Jahren bleibt die Einordnung gleich, die beste Größe liegt " + bTxt + ".</p>";
      h += '<div class="tablewrap"><table class="rtab"><thead><tr><th>Wetterjahr</th><th>Solarstrom</th><th>beste Größe</th><th>Bilanz Angebot</th><th>Einordnung</th></tr></thead><tbody>';
      Y.forEach(function (y) {
        h += "<tr><td>" + y.year + '</td><td class="num">' + nf0.format(Math.round(y.gen / 10) * 10) + ' kWh</td><td class="num">' + (y.best ? y.best + " kWh" : "ohne") + '</td><td class="num ' + (y.offerNet >= 0 ? "pos" : "neg") + '">' + signed(y.offerNet) + "</td><td>" + VERDICT[y.verdict][1] + "</td></tr>";
      });
      h += '</tbody></table></div><p class="fine">Bilanz nach ' + life + " Jahren, als wäre jedes Jahr wie dieses. Die Rechnung oben nimmt das Mittel aller zehn Jahre.</p>";
    }
    h += "</section>";

    // 7 Dynamischer Tarif und Modul 3 (seit 08.12.2026): rechnet nach dem Bericht im Hintergrund, Ergebnis in #dynout
    h += '<section class="rsec" id="dynsec"><h2><span>7</span>Dynamischer Stromtarif und Modul 3</h2>' +
      "<p>Mit einem dynamischen Tarif kostet Strom jede Stunde etwas anderes, je nach Börsenpreis. Mit Modul 3 nach § 14a EnWG ändert sich zusätzlich das Netzentgelt nach Uhrzeit, wenn du Wärmepumpe, Wallbox oder einen Speicher ab 4,2 kW Ladeleistung aus dem Netz hast und ein Smart Meter bekommst.</p>" +
      '<div class="dynctl"><label for="dyn-netz">Modul 3 von</label> <select id="dyn-netz" class="in"><option value="">ohne Modul 3</option>' +
      Object.keys(MARKT.MODUL3).map(function (k) { return '<option value="' + k + '"' + (state.dynNetz === k ? " selected" : "") + ">" + MARKT.MODUL3[k].name + "</option>"; }).join("") +
      '</select> <span class="fine">Andere Netzbetreiber haben andere Zeitfenster. Sie stehen im Preisblatt deines Netzbetreibers.</span></div>' +
      '<div id="dynout" aria-live="polite"><p class="fine">Rechne dynamischen Tarif …</p></div></section>';

    // 8 Fragen
    h += '<section class="rsec"><h2><span>8</span>Fragen an deinen Installateur</h2><p>Zum Ausdrucken und Mitnehmen. Die ersten Fragen ergeben sich direkt aus deinem Angebot.</p><ol class="qs">';
    r.questions.forEach(function (q) { h += "<li><b>" + q[0] + "</b><span>" + q[1] + "</span></li>"; });
    h += "</ol></section>";

    // 9 Annahmen
    h += '<section class="rsec"><h2><span>9</span>Annahmen und Grenzen</h2><div class="tablewrap"><table class="rtab"><tbody>' +
      "<tr><td>Deine Eingaben</td><td>" + kwh(o.cap) + " " + (o.capKind === "brutto" ? "brutto, gerechnet mit " + Math.round(PRO.BRUTTO * 100) + " % nutzbar" : o.capKind === "unklar" ? "(Art nicht angegeben, gerechnet als nutzbar)" : "nutzbar") +
      (o.pow ? ", " + nf1.format(o.pow) + " kW Leistung" : ", Leistung nicht angegeben (gerechnet: halbe Kapazität pro Stunde, höchstens 5 kW)") +
      "; Strompreis " + nf2.format(o.price) + " ct/kWh; " + (o.eeg === "reform" ? "EEG 2027 (Bundestag 10.12.2026, Bundesrat 18.12.2026, verkündet 23.12.2026, EU-Genehmigung steht aus): Einspeisevergütung " + nf2.format(o.feed) + " ct/kWh für Anlagen unter 20 kWp, ab 20 kWp ohne feste Vergütung gerechnet, Einspeisung höchstens 50 % der Anlagenleistung" : "Einspeisevergütung " + nf2.format(o.feed) + " ct/kWh") + "; Lebensdauer " + life + " Jahre" + (o.monthly ? "; Verbrauch nach Monaten" : "") + "</td></tr>" +
      "<tr><td>Rechnung</td><td>Jahressimulation in 5-Minuten-Schritten mit Sonnendaten PVGIS-SARAH3 2014–2023 für " + o.region.area + " (Mittelpunkt " + nf2.format(o.region.lat) + "° N, " + nf2.format(o.region.lon) + "° O)" + (r.years ? ": Stundenwerte von Sonne und Wolken mit Lufttemperatur und Wind (ERA5), Verlauf des Jahres " + WX_MAIN + " auf das Mittel 2014–2023 gebracht. Die Module werden in der Sonne warm und verlieren dabei Leistung: Modultemperatur nach dem Modell von PVGIS, −0,35 % je Grad über 25 °C" : "") + ". Standardlastprofil H0" + (o.hp ? ", Wärmepumpe nach Heizmonaten verteilt und gleichmäßig über den Tag" : "") + ". Speicher mit 88 % Wirkungsgrad je Zyklus und 25 W Standby. Erzeugung im Jahr: " + nf0.format(Math.round(r.gen / 10) * 10) + " kWh, Verbrauch: " + nf0.format(Math.round(r.load / 10) * 10) + " kWh.</td></tr>" +
      "<tr><td>Ort</td><td>Mittelpunkt des PLZ-Gebiets aus den Postleitzahlen von GeoNames (geonames.org, CC BY 4.0). Innerhalb eines Gebiets ändert sich die Sonneneinstrahlung im Monatsmittel nur wenig.</td></tr>" +
      "<tr><td>PV-Anlage</td><td>Rechenzeitraum " + PRO.PVLIFE + " Jahre. Wert = selbst genutzter Solarstrom zum Strompreis plus Einspeisung zur Vergütung. Größere Anlagen nutzen die zusätzliche Dachfläche, kleinere verkleinern alle Dachflächen gleichmäßig.</td></tr>" +
      "<tr><td>Andere Größen</td><td>" + Math.round(PRO.FIX * 100) + " % des Speicherpreises als fester Anteil. Ladeleistung wie im Angebot, bei kleineren Größen höchstens halbe Kapazität pro Stunde, mindestens 2,5 kW.</td></tr>" +
      "<tr><td>Nicht drin</td><td>Verschattung, Alterung des Akkus, steigende Strompreise, Zinsen, Notstrom. Strompreis und Lebensdauer prüft Abschnitt 6, dynamische Tarife Abschnitt 7.</td></tr>" +
      '</tbody></table></div><p class="fine">Dieser Bericht ist eine Rechnung mit deinen Angaben und keine Anlagen-, Rechts- oder Finanzberatung. Er ersetzt nicht die Planung durch einen Fachbetrieb. Erstellt mit Speicherklar Pro, speicherklar.de.</p>' +
      (state.licEmail ? '<p class="lic">Lizenziert für ' + esc(state.licEmail) + "</p>" : "") + '</section>';

    $("report").innerHTML = h;
    $("report-wrap").hidden = false;
    $("dyn-netz").addEventListener("change", function () { state.dynNetz = this.value; dynRun(); });
    dynRun();
    reviewSetup();
  }

  // ---------- Dynamischer Tarif und Modul 3 (seit 08.12.2026) ----------
  // Börsenpreise eines Jahres (preise/<Jahr>.bin vom eigenen Server, 8.760 Werte Int16 in €/MWh, erzeugt von
  // scripts/smard_preise.py aus SMARD). Ein neues Jahr: Workflow „Börsenpreise“ laufen lassen, dann PREIS_JAHR umstellen.
  var PREIS_JAHR = 2025, PRICES = null, dynCache = {};
  function loadPrices() {
    if (!PRICES) PRICES = fetch("/preise/" + PREIS_JAHR + ".bin").then(function (res) { if (!res.ok) throw new Error(res.status); return res.arrayBuffer(); })
      .then(function (buf) { var v = new DataView(buf), a = new Float64Array(8760); for (var i = 0; i < 8760; i++) a[i] = v.getInt16(2 * i, true); return a; })
      .catch(function () { PRICES = null; return null; });
    return PRICES;
  }
  function dynRun() {
    var r = state.result, o = state.input, netz = state.dynNetz || "", key = netz, out = $("dynout");
    if (!out) return;
    if (dynCache.r !== r) dynCache = { r: r };
    if (dynCache[key]) { out.innerHTML = dynHtml(dynCache[key], o, r); return; }
    out.innerHTML = '<p class="fine">Rechne dynamischen Tarif …</p>';
    loadPrices().then(function (spot) {
      if (state.result !== r || (state.dynNetz || "") !== netz) return;
      if (!spot) { out.innerHTML = '<p class="fine">Die Börsenpreise konnten nicht geladen werden. Der übrige Bericht gilt unverändert.</p>'; return; }
      var D = PRO.dynPrepare(o, r, spot, netz), i = 0;
      (function step() {
        if (state.result !== r || (state.dynNetz || "") !== netz) return;
        if (i < D.caps.length) { PRO.dynStep(D, D.caps[i++]); setTimeout(step, 0); return; }
        dynCache[key] = PRO.dynFinish(D);
        if ($("dynout")) $("dynout").innerHTML = dynHtml(dynCache[key], o, r);
      })();
    });
  }
  function dynHtml(d, o, r) {
    // Monate, in denen die Modul-3-Stufen gelten, als Zeitraum („April bis September“, „Oktober bis März“)
    function qText(q) {
      var M = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
      var start = q.filter(function (m) { return q.indexOf((m + 11) % 12) < 0; })[0], end = start;
      while (q.indexOf((end + 1) % 12) >= 0 && (end + 1) % 12 !== start) end = (end + 1) % 12;
      return M[start] + " bis " + M[end];
    }
    var b = d.best, off = d.offer, life = d.life, N = d.netz ? MARKT.MODUL3[d.netz] : null, h = "";
    var ct = function (v) { return nf2.format(v) + " ct"; };
    var span = b.regel.cap === b.netz.cap ? kwh(b.regel.cap) : kwh(b.regel.cap) + " bis " + kwh(b.netz.cap);
    h += "<p>Beste Größe mit dynamischem Tarif" + (N ? " und Modul 3 von " + N.name : "") + ": <b>" + span + "</b>" + (b.fest.cap === b.regel.cap && b.fest.cap === b.netz.cap ? ", genau wie mit festem Preis." : " (mit festem Preis " + kwh(b.fest.cap) + ").") +
      " Dein Angebot mit " + kwh(r.cap) + " spart dann <b>" + euro(off.regel) + " bis " + euro(off.netz) + " im Jahr</b> statt " + euro(off.fest) + " mit festem Preis. Wie viel davon im echten Haus ankommt, hängt von der Steuerung ab.</p>";
    h += '<div class="tablewrap"><table class="rtab"><thead><tr><th>Größe</th><th>fester Preis</th><th>dynamisch, Speicher ohne Preissteuerung</th><th>klug gesteuert, nur Sonnenstrom</th><th>klug gesteuert, auch Netzstrom (Obergrenze)</th></tr></thead><tbody>';
    d.rows.forEach(function (x) {
      if (!x.cap) return;
      var isOff = Math.abs(x.cap - r.cap) < 1e-9;
      h += "<tr" + (isOff ? ' class="hl-off"' : "") + "><td>" + kwh(x.cap) + (isOff ? " <small>Angebot</small>" : "") + "</td>" +
        [x.fest, x.regel, x.klug, x.netz].map(function (v) { return '<td class="num">' + euro(v) + "</td>"; }).join("") + "</tr>";
    });
    h += '<tr class="hl-base"><td>beste Größe <small>Bilanz ' + life + " J.</small></td>" + ["fest", "regel", "klug", "netz"].map(function (k) { return '<td class="num">' + kwh(b[k].cap) + ", " + signed(b[k].net) + "</td>"; }).join("") + "</tr>";
    h += '</tbody></table></div><p class="fine">Ersparnis durch den Speicher pro Jahr.</p>';
    h += "<p><b>Ohne Speicher</b> kostet dich Strom aus dem Netz abzüglich Einspeisevergütung mit dynamischem Tarif " + euro(d.noBat.dyn) + " im Jahr statt " + euro(d.noBat.fest) + " mit festem Preis" +
      (d.noBat.dyn > d.noBat.fest + 20 ? ". Ein PV-Haus kauft vor allem abends und im Winter zu, wenn Börsenstrom teuer ist. Ein dynamischer Tarif lohnt sich deshalb erst, wenn Speicher, E-Auto oder Wärmepumpe nach dem Preis gesteuert werden." : ".") + "</p>";
    h += "<p><b>Steuerung:</b> Ohne Preissteuerung lädt der Speicher Überschuss und deckt Bedarf, wie im übrigen Bericht. Klug gesteuert hält er Strom für teure Stunden zurück und lädt bei negativen Börsenpreisen. Mit Netzstrom lädt er zusätzlich nachts oder mittags billig nach, bei deinem Angebot rund " + nf0.format(Math.round(off.gc / 10) * 10) + " kWh im Jahr. Die beiden rechten Spalten kennen Preise, Sonne und Verbrauch des ganzen Jahres im Voraus. Das schafft kein Gerät, echte Steuerungen liegen dazwischen. Frag deinen Installateur, ob das System nach Börsenpreisen steuern kann. Lädt dein E-Auto selbst in den billigsten Stunden, reicht oft ein kleinerer Speicher.</p>";
    if (N && !d.steuVE) h += '<p class="fine">Modul 3 bekommt nur, wer eine steuerbare Verbrauchseinrichtung hat. In deinen Angaben steht keine Wärmepumpe und kein E-Auto, und die Leistung des Speichers liegt unter 4,2 kW oder fehlt. Dann gilt für dich die Spalte ohne Modul 3.</p>';
    h += '<p class="fine">Börsenpreise: Day-Ahead Deutschland/Luxemburg ' + PREIS_JAHR + " (SMARD, Bundesnetzagentur), Stunde für Stunde, " + d.neg + " Stunden mit negativem Preis. Das mittlere Preisniveau bleibt bei deinen " + nf2.format(o.price) + " ct/kWh: Ein Haushalt ohne PV zahlt im Mittel genau so viel wie mit festem Preis. Bei negativem Börsenpreis gibt es keine Einspeisevergütung, bei beiden Tarifen (§ 51 EEG, mit Smart Meter). Deshalb weicht der feste Preis hier etwas vom übrigen Bericht ab. " +
      (N ? "Modul 3 " + N.name + " (" + MARKT.MODUL3_STAND + ", netto): " + ct(N.nt[0]) + " von " + N.nt[1] + " bis " + N.nt[2] + " Uhr, " + ct(N.ht[0]) + " von " + N.ht[1] + " bis " + N.ht[2] + " Uhr, sonst " + ct(N.st) + (N.q ? ", nur " + qText(N.q) : ", ganzjährig") + ". " : "") +
      "Wetter wie im übrigen Bericht, sonnige und billige Stunden fallen also nicht genau zusammen. Netzstrom im Speicher einer Anlage mit Einspeisevergütung regelt die Festlegung MiSpeL der Bundesnetzagentur, bis 30.09.2027 nur mit Einverständnis von Netz- und Messstellenbetreiber (Stand 01.10.2026).</p>";
    return h;
  }

  // ---------- Bewertung nach dem Bericht (nur gekaufte Schlüssel, eine je Kauf; Worker prüft, Manuel gibt frei) ----------
  // Seit 09.12.2026 geht auch nur Sterne ohne Text: zählt nach der Freigabe in die Sternezahl, ohne eigene Karte.
  var reviewAsked = false;
  function reviewSetup() {
    var lic = load(KEY_LIC);
    if (reviewAsked || !C.api || !lic || !/^SK\.cs_/.test(lic.key || "")) return;
    reviewAsked = true;
    api("/review/status", { key: lic.key }).then(function (j) { if (j.can && !j.done) $("bwform").hidden = false; }, function () {});
  }
  (function () {
    var stars = 0, btns = document.querySelectorAll("#bw-stars button");
    function paint(n) { Array.prototype.forEach.call(btns, function (b) { var v = +b.getAttribute("data-v"); b.classList.toggle("on", v <= n); b.setAttribute("aria-checked", String(v === stars)); }); }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("click", function () { stars = +b.getAttribute("data-v"); paint(stars); $("bw-more").hidden = false; });
      b.addEventListener("mouseenter", function () { paint(+b.getAttribute("data-v")); });
      b.addEventListener("mouseleave", function () { paint(stars); });
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -1 : 0; if (!d) return;
        e.preventDefault(); stars = Math.max(1, Math.min(5, (stars || 0) + d)); paint(stars); $("bw-more").hidden = false; btns[stars - 1].focus();
      });
    });
    $("bw-text").addEventListener("input", function () { $("bw-pub").hidden = !this.value.trim(); });
    $("bwform").addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = $("bw-msg"), btn = $("bw-btn"), text = $("bw-text").value.trim(), name = text ? $("bw-name").value.trim() : "", lic = load(KEY_LIC);
      var err = !stars ? "Bitte wähl 1 bis 5 Sterne." : text && text.length < 20 ? "Bitte schreib mindestens 20 Zeichen oder lass das Feld leer." : /https?:|www\.|@/i.test(text + " " + name) ? "Bitte ohne Links und Mailadressen." : text && !$("bw-ok").checked ? "Bitte bestätige, dass ich die Bewertung veröffentlichen darf." : "";
      if (err) { msg.className = "wait-msg err"; msg.textContent = err; return; }
      if (!lic || !lic.key) { msg.className = "wait-msg err"; msg.textContent = "Dein Lizenzschlüssel fehlt auf diesem Gerät."; return; }
      btn.disabled = true; btn.textContent = "Wird gesendet…";
      api("/review", { key: lic.key, stars: stars, text: text, name: name, ok: !!text }).then(function (j) {
        btn.disabled = false; btn.textContent = "Bewertung abschicken";
        if (j.ok) {
          track("pro-bewertung", { sterne: String(stars), text: text ? "ja" : "nein" });
          $("bwform").innerHTML = '<h2>Danke für deine Bewertung!</h2><p class="sub">' + (text ? "Ich lese sie und gebe sie dann frei." : "Ich gebe deine Sterne frei, dann zählen sie in die Bewertung von Speicherklar Pro.") + " Auf dieser Seite erscheinen die Bewertungen, sobald es mindestens drei sind.</p>";
        } else { msg.className = "wait-msg err"; msg.textContent = j.error || "Das hat gerade nicht geklappt. Bitte versuch es gleich noch einmal."; }
      }, function () { btn.disabled = false; btn.textContent = "Bewertung abschicken"; msg.className = "wait-msg err"; msg.textContent = "Keine Verbindung. Bitte versuch es gleich noch einmal."; });
    });
  })();

  $("print").addEventListener("click", function () { track("pro-pdf"); window.print(); });
  $("edit").addEventListener("click", function () { showStep(1); });
  window.addEventListener("beforeprint", function () { document.title = "Speicherklar Angebots-Check " + (state.input && state.input.model ? state.input.model : ""); });

  // ---------- Reiter im Kaufkasten, Aufklapper (seit 21.12.2026) ----------
  (function () {
    var tabs = [].slice.call(document.querySelectorAll('#buy [role="tab"]'));
    function pick(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute("aria-selected", on ? "true" : "false"); x.tabIndex = on ? 0 : -1;
        $(x.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { if (t.getAttribute("aria-selected") !== "true") { pick(t); track("aufklappen", { was: "reiter-" + t.id.slice(4) }); } });
      t.addEventListener("keydown", function (e) {
        var k = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (k) { e.preventDefault(); pick(tabs[(i + k + tabs.length) % tabs.length], true); }
      });
    });
    // „So läuft das“ im Kopf öffnet die Zusage im Preisblock
    [].forEach.call(document.querySelectorAll('a[href="#geld-zurueck"]'), function (a) {
      a.addEventListener("click", function () { var d = document.querySelector("#geld-zurueck .refund-more"); if (d) d.open = true; });
    });
    [].forEach.call(document.querySelectorAll("details.acc[data-was]"), function (d) {
      var done = false;
      d.addEventListener("toggle", function () { if (d.open && !done) { done = true; track("aufklappen", { was: d.getAttribute("data-was") }); } });
    });
  })();

  // ---------- Start ----------
  var start = fromHash() || load(KEY_IN) || { roofs: [{ kwp: "", aspect: 0, tilt: 35 }], cons: 4500, price: 33, feed: 7.7, life: 15 };
  fill(start); FELDER.init($("offer")); assumeSum();
  if (start.region !== undefined || start.fromRechner || start.cap) {
    var known = regionOf(start.plz) && +start.cons >= 500;
    if (known) hausMode(true, start.fromRechner ? "Übernommen aus dem Rechner" : "Aus deiner letzten Eingabe");
  }
  // Wer schon einmal geprüft hat, landet mit seinen Werten gleich in Schritt 2
  if (start.cap) { $("step-1").hidden = true; $("step-2").hidden = false; }
  setupBuy();
  if (!afterPurchase() && !keyFromLink()) restoreLicense();
  if (start.cap) runCheck(false);
})();
