/* Speicherklar Pro – Angebots-Check. Reine Rechnung ohne DOM, im Browser (nach sim.js und markt.js) und in Node lauffähig.

   PRO.check(o) mit
   o = { region, roofs:[{kwp,tilt,aspect}], cons, monthly (optional, 12 Werte), ev, evTime, hp,
         price (ct/kWh), feed (ct/kWh), feedLimit (0 oder 0.5), eeg ("now"|"reform"), life (Jahre),
         cap (kWh laut Angebot), capKind ("nutzbar"|"brutto"|"unklar"), pow (kW, 0 = unbekannt),
         total (€ Gesamtpreis, 0 = unbekannt), store (€ Aufpreis Speicher, 0 = unbekannt), model (Text) }
   roofs[i].max (optional): so viel kWp passen höchstens auf diese Dachfläche – Grundlage für die Empfehlung der PV-Größe. */
var PRO = (function () {
  var S = typeof require !== "undefined" ? require("./sim.js") : { profiles: profiles, runBattery: runBattery, daySeries: daySeries, REGIONS: REGIONS };
  var M = typeof require !== "undefined" ? require("./markt.js") : MARKT;

  var FIX = 0.3;        // Anteil des Speicherpreises, der nicht mit der Größe sinkt (Wechselrichter, Montage, Anschluss)
  var BRUTTO = 0.9;     // nutzbarer Anteil, wenn das Angebot brutto angibt
  var MAXCAP = 20;
  var FIX_PV = 0.25;    // Anteil des PV-Preises, der nicht mit der Größe sinkt (Gerüst, Zählerschrank, Anmeldung, Planung)
  var PVLIFE = 20;      // Rechenzeitraum der PV-Anlage in Jahren (EEG-Zeitraum)
  var GRIDCAPS = [];    // Speichergrößen für die gemeinsame Optimierung
  for (var gc = 0; gc <= 15; gc++) GRIDCAPS.push(gc);
  // EEG-Vergütung Teileinspeisung, Inbetriebnahme 01.08.2026–31.12.2026 (ct/kWh; EEG 2023 laut BNetzA nur bis 31.12.2026 anwendbar), anteilig nach Leistung
  var TARIF = [[10, 7.70], [40, 6.66], [100, 5.44]];

  // Mittlere Vergütung einer Anlage mit K kWp. o.feed ist der Satz bis 10 kWp; die höheren Stufen sinken im selben Verhältnis.
  function tariff(o, K) {
    if (!(o.feed > 0) || !(K > 0)) return 0;
    var sum = 0, lo = 0;
    TARIF.forEach(function (t) { var part = Math.max(0, Math.min(K, t[0]) - lo); sum += part * t[1]; lo = t[0]; });
    if (K > 100) sum += (K - 100) * TARIF[2][1];
    return o.feed / TARIF[0][1] * sum / K;
  }
  function kwpOf(roofs) { return roofs.reduce(function (s, r) { return s + r.kwp; }, 0); }

  // Kopie der Eingaben; die Sonnendaten der Region (mit Stundenwetter) werden nicht kopiert, sondern mitgenommen
  function clone(o) { var c = JSON.parse(JSON.stringify(Object.assign({}, o, { region: null }))); c.region = o.region; return c; }

  // Nutzbare Kapazität und Ladeleistung des Angebots
  function usable(o) { return o.capKind === "brutto" ? o.cap * BRUTTO : o.cap; }
  function power(o, c, cap) {
    var offered = o.pow > 0 ? o.pow : Math.min(cap * 0.5, 5);
    if (Math.abs(c - cap) < 1e-9) return offered;
    return Math.min(offered, Math.max(2.5, c * 0.5));
  }

  // Speicherpreis: aus dem Angebot oder geschätzt
  function storePrice(o, cap) {
    if (o.store > 0) return { v: o.store, est: false };
    return { v: Math.round(cap * perKwhBand(cap).mid / 50) * 50, est: true };
  }
  function perKwhBand(cap) {
    var B = M.SPEICHER, add = cap < B.kleinBis ? B.kleinAufschlag : 0;
    return { lo: B.lo + add, hi: B.hi + add, mid: B.mitte + add };
  }
  function costFor(c, cap, sp) { return c <= 0 ? 0 : sp * (FIX + (1 - FIX) * c / cap); }

  // Energiebilanz für alle Größen 0..20 plus die angebotene Größe (unabhängig von Preisen)
  function energy(o, cap) {
    var pr = S.profiles(o), caps = [];
    for (var c = 0; c <= MAXCAP; c++) caps.push(c);
    if (caps.indexOf(cap) < 0) caps.push(cap);
    caps.sort(function (a, b) { return a - b; });
    var runs = caps.map(function (c) { return { cap: c, r: S.runBattery(pr.gen, pr.load, c, pr.fc, c > 0 ? power(o, c, cap) : 0) }; });
    return { pr: pr, runs: runs };
  }

  // Wirtschaftlichkeit für gegebene Preise auf Basis einer Energiebilanz
  function econ(en, o, cap, sp) {
    var base = en.runs[0].r, life = o.life, feed = tariff(o, kwpOf(o.roofs));
    var rows = en.runs.map(function (x) {
      var save = (base.grid - x.r.grid) * o.price / 100 - (base.feed - x.r.feed) * feed / 100;
      var cost = costFor(x.cap, cap, sp);
      return { cap: x.cap, r: x.r, save: save, cost: cost, net: save * life - cost, payback: save > 0 && x.cap > 0 ? cost / save : Infinity, extra: base.grid - x.r.grid };
    });
    var ints = rows.filter(function (r) { return Math.abs(r.cap - Math.round(r.cap)) < 1e-9; });
    var best = ints.reduce(function (a, b) { return b.net > a.net + 1e-6 ? b : a; });
    var offer = rows.filter(function (r) { return Math.abs(r.cap - cap) < 1e-9; })[0];
    var tol = Math.max(250, 0.05 * sp);
    // Empfehlung: kleinste Größe ab 1 kWh, die fast so viel bringt wie die beste
    var rec = best.cap === 0 ? best : ints.filter(function (r) { return r.cap >= 1 && r.net >= best.net - tol; })[0];
    var verdict;
    if (best.cap === 0 && offer.net < 0) verdict = "nolohn";
    else if (offer.net >= best.net - tol) verdict = "passt";
    else verdict = offer.cap > best.cap ? "gross" : "klein";
    return { rows: rows, ints: ints, best: best, offer: offer, rec: rec, tol: tol, verdict: verdict };
  }

  function pvBand(kwp) { for (var i = 0; i < M.PV.length; i++) if (kwp <= M.PV[i][0]) return { lo: M.PV[i][1], hi: M.PV[i][2] }; }
  function rate(v, lo, hi) { return v < lo ? "guenstig" : v <= hi ? "ueblich" : v <= hi * 1.15 ? "hoch" : "teuer"; }

  // ---------- PV-Größe und Speicher gemeinsam ----------
  // Leistung K bis zum Angebot: alle Dachflächen des Angebots gleichmäßig verkleinert.
  // Über das Angebot hinaus: die freie Fläche (max − Angebot) je Dachfläche gleichmäßig gefüllt.
  function withRoofs(o, roofs) { var c = clone(o); c.roofs = roofs; return c; }
  function pvGrid(o, cap, sp, P) {
    var offerRoofs = o.roofs.map(function (r) { return { kwp: r.kwp, tilt: r.tilt, aspect: r.aspect }; });
    var maxRoofs = o.roofs.map(function (r) { return { kwp: Math.max(r.kwp, r.max || 0), tilt: r.tilt, aspect: r.aspect }; });
    var Ko = kwpOf(offerRoofs), Kmax = kwpOf(maxRoofs);
    var prO = S.profiles(withRoofs(o, offerRoofs)), genO = prO.gen, load = prO.load, genX = null;
    if (Kmax > Ko + 1e-9) { var gm = S.profiles(withRoofs(o, maxRoofs)).gen; genX = new Float64Array(8760); for (var i = 0; i < 8760; i++) genX[i] = gm[i] - genO[i]; }
    function genFor(K) {
      var g = new Float64Array(8760), j;
      if (K <= Ko + 1e-9) { var f = K / Ko; for (j = 0; j < 8760; j++) g[j] = genO[j] * f; }
      else { var f2 = (K - Ko) / (Kmax - Ko); for (j = 0; j < 8760; j++) g[j] = genO[j] + genX[j] * f2; }
      return g;
    }
    var lo = Math.max(1, Math.round(Math.min(Ko, Kmax * 0.3) * 2) / 2), step = Math.max(0.5, Math.ceil((Kmax - lo) / 11 * 2) / 2), Ks = [];
    for (var k = lo; k < Kmax - 1e-9; k += step) Ks.push(Math.round(k * 100) / 100);
    Ks.push(Kmax);
    if (Ks.every(function (x) { return Math.abs(x - Ko) > 1e-9; })) Ks.push(Ko);
    Ks.sort(function (a, b) { return a - b; });
    var rows = Ks.map(function (K) {
      var g = genFor(K), fc = o.feedLimit ? K * o.feedLimit : Infinity, t = tariff(o, K);
      var base = S.runBattery(g, load, 0, fc);
      var pvVal = (base.load - base.grid) * o.price / 100 + base.feed * t / 100;
      var pvCost = P * (FIX_PV + (1 - FIX_PV) * K / Ko), pvNet = pvVal * PVLIFE - pvCost;
      var cells = GRIDCAPS.map(function (c) {
        if (!c) return { cap: 0, net: 0 };
        var r = S.runBattery(g, load, c, fc, power(o, c, cap));
        var save = (base.grid - r.grid) * o.price / 100 - (base.feed - r.feed) * t / 100;
        return { cap: c, net: save * o.life - costFor(c, cap, sp), autarky: r.autarky };
      });
      var bc = cells.reduce(function (a, b) { return b.net > a.net + 1e-6 ? b : a; });
      return { K: K, gen: base.gen, pvVal: pvVal, pvCost: pvCost, pvNet: pvNet, cells: cells, bestCap: bc.cap, storeNet: bc.net, total: pvNet + bc.net, isOffer: Math.abs(K - Ko) < 1e-9 };
    });
    var best = rows.reduce(function (a, b) { return b.total > a.total + 1e-6 ? b : a; });
    var offer = rows.filter(function (r) { return r.isOffer; })[0];
    var tol = Math.max(500, 0.04 * P);
    var rec = rows.filter(function (r) { return r.total >= best.total - tol; })[0];
    var maxGiven = Kmax > Ko + 1e-9, prev = rows.filter(function (r) { return r.K < Ko - 1e-9; }).pop();
    var verdict;
    if (offer.total >= best.total - tol) verdict = !maxGiven && prev && offer.total > prev.total + 1 ? "offen" : "passt";
    else verdict = Ko < best.K ? "mehr" : "weniger";
    return { rows: rows, best: best, offer: offer, rec: rec, tol: tol, verdict: verdict, Ko: Ko, Kmax: Kmax, maxGiven: maxGiven };
  }

  function scenarios(o, cap, sp, baseEn, baseEc) {
    var list = [{ name: "Deine Eingaben", o: o, en: baseEn }];
    var alt = clone(o);
    if (o.eeg === "reform") { alt.eeg = "now"; alt.feed = 7.7; alt.feedLimit = 0; list.push({ name: "EEG heute (7,7 ct Vergütung)", o: alt }); }
    else { alt.eeg = "reform"; alt.feed = 0; alt.feedLimit = 0.5; list.push({ name: "EEG-Reform 2027 (keine Vergütung, 50-%-Grenze)", o: alt }); }
    var lo = clone(o); lo.price = o.price - 5; list.push({ name: "Strom 5 ct billiger", o: lo, en: baseEn });
    var hi = clone(o); hi.price = o.price + 5; list.push({ name: "Strom 5 ct teurer", o: hi, en: baseEn });
    var l10 = clone(o); l10.life = 10; list.push({ name: "Speicher hält nur 10 Jahre", o: l10, en: baseEn });
    var l20 = clone(o); l20.life = 20; list.push({ name: "Speicher hält 20 Jahre", o: l20, en: baseEn });
    if (!(o.ev > 0)) { var e = clone(o); e.ev = 2500; e.evTime = "eve"; list.push({ name: "Später E-Auto (2.500 kWh, lädt abends)", o: e }); }
    if (!(o.hp > 0)) { var w = clone(o); w.hp = 3500; list.push({ name: "Später Wärmepumpe (3.500 kWh)", o: w }); }
    return list.map(function (s) {
      var en = s.en || energy(s.o, cap), ec = s.en === baseEn && s.o === o ? baseEc : econ(en, s.o, cap, sp);
      return { name: s.name, best: ec.best.cap, offerNet: ec.offer.net, recNet: ec.rec.net, verdict: ec.verdict, rec: ec.rec.cap };
    });
  }

  // Zehn echte Wetterjahre (nur mit eigenem Stundenwetter des PLZ-Gebiets): dasselbe Angebot in jedem Jahr 2014–2023
  // so gerechnet, wie die Sonne damals schien, ohne Ausgleich auf das Mittel
  function weatherYears(o, cap, sp) {
    var W = o.region && o.region.weather; if (!W) return null;
    return W.years.map(function (y) {
      var c = clone(o); c.region = Object.assign({}, o.region, { wx: W.wx(y), raw: true });
      var en = energy(c, cap), ec = econ(en, c, cap, sp);
      return { year: y, gen: en.runs[0].r.gen, best: ec.best.cap, rec: ec.rec.cap, offerNet: ec.offer.net, recNet: ec.rec.net, offerSave: ec.offer.save, verdict: ec.verdict };
    });
  }

  function questions(o, r) {
    var q = [], nf = function (v) { return Math.round(v).toLocaleString("de-DE"); }, kw = function (v) { return (Math.round(v * 10) / 10).toLocaleString("de-DE") + " kWp"; };
    var pv = r.pvSize;
    if (pv.verdict === "mehr") q.push(["Passen " + kw(pv.rec.K) + " aufs Dach, und was kostet jedes zusätzliche kWp?", "Nach dieser Rechnung lohnt sich eine größere Anlage als die angebotenen " + kw(pv.Ko) + ". Zusätzliche Module kosten meist weniger als der Durchschnittspreis, weil Gerüst und Anmeldung schon bezahlt sind."]);
    if (pv.verdict === "weniger") q.push(["Was kostet die Anlage mit " + kw(pv.rec.K) + " statt " + kw(pv.Ko) + "?", "Nach dieser Rechnung bringt die kleinere Anlage fast denselben Nutzen. Frag nach dem genauen Preisunterschied."]);
    if (pv.verdict === "offen") q.push(["Passen mehr Module aufs Dach, und was kostet jedes zusätzliche kWp?", "Jedes weitere kWp bringt nach dieser Rechnung mehr, als es kostet. Wie viel Platz das Dach hat, stand nicht in deinen Angaben."]);
    if (r.pvAlt && Math.abs(r.pvAlt.best.K - pv.best.K) >= 2) q.push(["Wann geht die Anlage ans Netz, und welche Einspeiseregeln gelten dann?", "Mit " + (o.eeg === "reform" ? "der geplanten EEG-Reform" : "der heutigen Vergütung") + " passt " + kw(pv.best.K) + ", mit " + (o.eeg === "reform" ? "der heutigen Vergütung" : "der geplanten EEG-Reform") + " " + kw(r.pvAlt.best.K) + ". Der Termin der Inbetriebnahme entscheidet mit über die richtige Größe."]);
    if (r.storeEst) q.push(["Was kostet dieselbe Anlage ohne Speicher?", "Erst damit lässt sich der Speicher allein bewerten. Viele Angebote nennen nur den Gesamtpreis."]);
    if (r.storeInv) q.push(["Was kostet dieselbe Anlage ohne Speicher, mit einem normalen Wechselrichter?", "Im Speicherpreis steckt der Wechselrichter, den du auch ohne Speicher bräuchtest. " + (r.invDed ? "Der Bericht hat dafür " + nf(r.invDed) + " € angenommen. Mit dem echten Preis ohne Speicher wird die Rechnung genau." : "Erst mit dem Preis ohne Speicher lassen sich Speicher und PV-Anlage einzeln bewerten.")]);
    if (!r.storeEst && o.inv === "unklar") q.push(["Steckt im Speicherpreis der Wechselrichter?", "Bei Hybrid-Wechselrichtern oder einem „Hauskraftwerk“ ist das oft so. Dann ist der echte Aufpreis für den Speicher kleiner als die Position im Angebot."]);
    if (o.capKind !== "nutzbar") q.push(["Wie viel Kapazität ist nutzbar, nicht nur brutto?", "Der Bericht rechnet mit " + r.capText + ". Nutzbar ist meist 90–100 % der Bruttoangabe."]);
    if (r.verdict === "gross") q.push(["Gibt es dasselbe System mit " + r.rec.cap + " kWh, und was kostet es dann?", "Nach dieser Rechnung bringt " + r.rec.cap + " kWh fast denselben Nutzen. Frag nach dem genauen Preisunterschied."]);
    if (r.verdict === "gross" || r.verdict === "klein") q.push(["Ist der Speicher modular, und was kostet später ein weiteres Modul?", "Dann kannst du klein anfangen und nachrüsten, wenn sich dein Verbrauch ändert, etwa durch E-Auto oder Wärmepumpe."]);
    if (r.verdict === "nolohn") q.push(["Was kostet die Anlage ohne Speicher, und lässt sich ein Speicher später nachrüsten?", "Bei diesen Preisen holt kein Speicher seine Kosten herein. Ein Wechselrichter, der später einen Speicher aufnehmen kann, hält dir die Option offen."]);
    if (!(o.pow > 0)) q.push(["Mit wie viel kW lädt und entlädt der Speicher?", "Der Bericht nimmt die halbe Kapazität pro Stunde an, höchstens 5 kW. Ist die Leistung kleiner, deckt der Speicher abendliche Spitzen schlechter."]);
    else if (o.pow < r.cap * 0.3) q.push(["Reicht die Lade- und Entladeleistung von " + String(o.pow).replace(".", ",") + " kW?", "Im Verhältnis zur Größe ist sie klein. An sonnigen Tagen wird der Speicher dann nicht voll, und Lastspitzen kommen aus dem Netz."]);
    if (r.storeRate === "hoch" || r.storeRate === "teuer") q.push(["Wie setzt sich der Speicherpreis zusammen?", "Mit " + nf(r.storePerKwh) + " € je kWh liegt er über der üblichen Spanne von " + nf(r.storeBand.lo) + "–" + nf(r.storeBand.hi) + " €. Frag nach Speicher, Wechselrichter, Montage und Zählerschrank einzeln."]);
    if (r.pvRate === "hoch" || r.pvRate === "teuer") q.push(["Was ist im PV-Preis enthalten?", "Mit " + nf(r.pvPerKwp) + " € je kWp liegt die Anlage über der üblichen Spanne. Gerüst, Zählerschrank, Anmeldung und Optimierer erklären einen Teil davon, aber nicht beliebig viel."]);
    q.push(["Welche Garantie gibt es auf die Restkapazität?", "Üblich sind 10 Jahre mit mindestens 60–80 % Restkapazität. Wichtig ist, was bei weniger passiert und wer dann zahlt."]);
    q.push(["Sind Smart Meter und Steuerbox im Angebot, und wer zahlt den Messstellenbetrieb?", "Neue Anlagen ohne diese Technik dürfen nach dem Solarspitzengesetz nur 60 % ihrer Leistung einspeisen. Die jährlichen Messkosten gehören in die Rechnung."]);
    q.push(["Ist Notstrom oder Ersatzstrom enthalten, und was kostet er extra?", "Nicht jeder braucht ihn. Wenn er im Preis steckt, sollte er auch zu deinem Bedarf passen."]);
    return q;
  }

  function check(o) {
    // Mit eigenem Stundenwetter (Pro im Browser): Hauptrechnung mit dem Wetterverlauf des Gebiets (Jahr W.main) und
    // Modultemperatur, auf die Monatsmittel 2014–2023 gebracht; ohne fällt die Rechnung auf das Wetterjahr aus sim.js zurück
    var W = o.region && o.region.weather;
    if (W && !o.region.wx) { o = clone(o); o.region = Object.assign({}, o.region, { wx: W.wx(W.main) }); }
    var cap = usable(o), sp = storePrice(o, cap);
    // Wechselrichter im Speicherpreis (Hybrid, „Hauskraftwerk“): Die Marktspannen gelten für den Aufpreis des Speichers.
    // Abgezogen wird ein normaler PV-Wechselrichter (Mitte der Spanne in markt.js), er zählt dann zum PV-Preis.
    // Bleibt danach weniger als 100 € je kWh, wird nichts abgezogen und beide Preise sind nicht prüfbar.
    var inv = !sp.est && o.inv === "ja", invDed = 0;
    if (inv && sp.v - M.WECHSELRICHTER.mitte >= cap * 100) { invDed = M.WECHSELRICHTER.mitte; sp = { v: sp.v - invDed, est: false }; }
    var en = energy(o, cap), ec = econ(en, o, cap, sp.v);
    var kwp = o.roofs.reduce(function (s, r) { return s + r.kwp; }, 0);
    var band = perKwhBand(cap), perKwh = sp.v / cap;
    var pv = o.total > 0 ? o.total - sp.v : 0, pb = pvBand(kwp), invNa = inv && !invDed;
    var res = {
      cap: cap, capText: (Math.round(cap * 10) / 10).toLocaleString("de-DE") + " kWh nutzbar", kwp: kwp,
      gen: en.runs[0].r.gen, load: en.runs[0].r.load, base: en.runs[0].r,
      store: sp.v, storeEst: sp.est, storeInv: inv, invDed: invDed, storePerKwh: perKwh, storeBand: band, storeRate: sp.est || invNa ? null : rate(perKwh, band.lo, band.hi),
      pv: pv, pvPerKwp: pv > 0 ? pv / kwp : 0, pvBand: pb, pvRate: pv > 0 && kwp > 0 && !invNa ? rate(pv / kwp, pb.lo, pb.hi) : null,
      rows: ec.rows, best: ec.best, offer: ec.offer, rec: ec.rec, tol: ec.tol, verdict: ec.verdict
    };
    // Grenznutzen: was jede weitere kWh im Jahr noch bringt
    res.marginal = ec.ints.slice(1).map(function (r, i) { return { cap: r.cap, add: r.save - ec.ints[i].save }; });
    res.days = S.daySeries(en.pr.gen, en.pr.load, cap, en.pr.fc, power(o, cap, cap));
    // PV-Größe: Preis aus dem Angebot, sonst Mitte der Marktspanne
    var P = pv > 0 ? pv : Math.round(kwp * (pb.lo + pb.hi) / 2 / 50) * 50;
    res.pvPrice = P; res.pvPriceEst = !(pv > 0) || sp.est;
    res.pvSize = pvGrid(o, cap, sp.v, P);
    var alt = clone(o);
    if (o.eeg === "reform") { alt.eeg = "now"; alt.feed = 7.7; alt.feedLimit = 0; } else { alt.eeg = "reform"; alt.feed = 0; alt.feedLimit = 0.5; }
    res.pvAlt = pvGrid(alt, cap, sp.v, P);
    res.scen = scenarios(o, cap, sp.v, en, ec);
    res.robust = res.scen.every(function (s) { return s.verdict === res.verdict; });
    res.weather = !!W;
    res.years = weatherYears(o, cap, sp.v);
    res.questions = questions(o, res);
    return res;
  }

  // Kostenlose Vorschau: nur die Einordnung, keine Zahlen
  function teaser(r) { return { verdict: r.verdict, pvSize: r.pvSize.verdict, storeRate: r.storeRate, pvRate: r.pvRate, storeEst: r.storeEst, storeInv: r.storeInv, invDed: r.invDed }; }

  return { check: check, teaser: teaser, usable: usable, tariff: tariff, FIX: FIX, FIX_PV: FIX_PV, PVLIFE: PVLIFE, BRUTTO: BRUTTO, MAXCAP: MAXCAP };
})();
if (typeof module !== "undefined") module.exports = PRO;
