/* Speicherklar Pro – Angebots-Check. Reine Rechnung ohne DOM, im Browser (nach sim.js und markt.js) und in Node lauffähig.

   PRO.check(o) mit
   o = { region, roofs:[{kwp,tilt,aspect}], cons, monthly (optional, 12 Werte), ev, evTime, hp,
         price (ct/kWh), feed (ct/kWh), feedLimit (0 oder 0.5), eeg ("now"|"reform"), life (Jahre),
         cap (kWh laut Angebot), capKind ("nutzbar"|"brutto"|"unklar"), pow (kW, 0 = unbekannt),
         total (€ Gesamtpreis, 0 = unbekannt), store (€ Aufpreis Speicher, 0 = unbekannt), model (Text) }
   roofs[i].max (optional): so viel kWp passen höchstens auf diese Dachfläche – Grundlage für die Empfehlung der PV-Größe. */
var PRO = (function () {
  var S = typeof require !== "undefined" ? require("./sim.js") : { profiles: profiles, runBattery: runBattery, daySeries: daySeries, REGIONS: REGIONS, loadProfile: loadProfile, stepLoad: stepLoad };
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
  // EEG 2027 (eeg "reform", Bundestag 10.12.2026): o.feed nur für Anlagen unter 20 kWp; darüber gibt es keine feste Vergütung
  // mehr (Marktwert), die rechne ich nicht ein. Die 50-%-Grenze kommt über o.feedLimit.
  var EEG27_MAX = 20;
  function tariff(o, K) {
    if (!(o.feed > 0) || !(K > 0)) return 0;
    if (o.eeg === "reform") return K < EEG27_MAX ? o.feed : 0;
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
    else { alt.eeg = "reform"; alt.feed = 7; alt.feedLimit = 0.5; list.push({ name: "EEG 2027 (7 ct, 50-%-Grenze)", o: alt }); }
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

  // Drei Fälle statt eines Einzelwerts (Entwurf 19.12.2026): vorsichtig und günstig verschieben Strompreis und Lebensdauer
  // gemeinsam. Beides ändert nur die Bewertung, nicht die Energiebilanz, deshalb ohne neue Simulation.
  var CASE_CT = 5, CASE_J = 3;
  function cases(o, cap, sp, en, ec) {
    function one(key, dp, dl) {
      var c = clone(o); c.price = o.price + dp; c.life = Math.max(5, o.life + dl);
      var e = dp || dl ? econ(en, c, cap, sp) : ec;
      return { key: key, price: c.price, life: c.life, best: e.best.cap, bestNet: e.best.net, offerNet: e.offer.net, offerSave: e.offer.save, verdict: e.verdict };
    }
    return [one("vorsichtig", -CASE_CT, -CASE_J), one("basis", 0, 0), one("guenstig", CASE_CT, CASE_J)];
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
    if (r.pvAlt && Math.abs(r.pvAlt.best.K - pv.best.K) >= 2) q.push(["Wann geht die Anlage ans Netz, und welche Einspeiseregeln gelten dann?", "Mit " + (o.eeg === "reform" ? "dem EEG 2027" : "der heutigen Vergütung") + " passt " + kw(pv.best.K) + ", mit " + (o.eeg === "reform" ? "der heutigen Vergütung" : "dem EEG 2027") + " " + kw(r.pvAlt.best.K) + ". Der Termin der Inbetriebnahme entscheidet mit über die richtige Größe."]);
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
    q.push(["Sind Smart Meter und Steuerbox im Angebot, und wer zahlt den Messstellenbetrieb?", (o.eeg === "reform" ? "Neue Dachanlagen ab 2027 ohne diese Technik dürfen nach dem EEG 2027 nur 50 % ihrer Leistung einspeisen." : "Neue Anlagen ohne diese Technik dürfen nach dem Solarspitzengesetz nur 60 % ihrer Leistung einspeisen.") + " Die jährlichen Messkosten gehören in die Rechnung."]);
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
    if (o.eeg === "reform") { alt.eeg = "now"; alt.feed = 7.7; alt.feedLimit = 0; } else { alt.eeg = "reform"; alt.feed = 7; alt.feedLimit = 0.5; }
    res.pvAlt = pvGrid(alt, cap, sp.v, P);
    res.scen = scenarios(o, cap, sp.v, en, ec);
    res.cases = cases(o, cap, sp.v, en, ec);
    res.robust = res.scen.every(function (s) { return s.verdict === res.verdict; });
    res.weather = !!W;
    res.years = weatherYears(o, cap, sp.v);
    res.questions = questions(o, res);
    return res;
  }


  // ---------- Dynamischer Stromtarif und Modul 3 (seit 08.12.2026) ----------
  // Rechnet dasselbe Angebot mit Börsenpreisen eines echten Jahres (spot: 8.760 Stundenwerte in €/MWh, Ortszeit) und auf Wunsch
  // mit zeitvariablem Netzentgelt nach § 14a EnWG Modul 3 (netz: Schlüssel aus MARKT.MODUL3). Das mittlere Preisniveau bleibt
  // gleich: Ein Haushalt ohne PV mit Standardprofil zahlt im Mittel genau o.price. Neue Anlagen bekommen bei negativen
  // Börsenpreisen keine Vergütung (§ 51 EEG, gilt mit Smart Meter, unabhängig vom Bezugstarif; daher auch in der Spalte
  // "fest", die deshalb von der Hauptrechnung abweicht, wenn es negative Stunden gibt).
  // Drei Steuerungen: "regel" = Speicher wie in der Hauptrechnung (Überschuss laden, Bedarf decken), nur anders bepreist;
  // "klug" = Laden und Entladen nach Preis, nur mit Sonnenstrom; "netz" = zusätzlich billig aus dem Netz laden.
  // "klug" und "netz" sind eine Optimierung über das ganze Jahr mit voller Kenntnis von Preisen, Sonne und Verbrauch, also eine
  // Obergrenze. Sie läuft in Stundenwerten; ihr Mehrwert gegenüber "regel" in Stundenwerten kommt auf das 5-Minuten-Ergebnis.
  var ETA = Math.sqrt(0.88), DYNCAPS = [0, 2, 4, 6, 8, 10, 12, 15];
  function m3Price(N, h, m) {
    if (N.q && N.q.indexOf(m) < 0) return N.st;
    if (h >= N.nt[1] && h < N.nt[2]) return N.nt[0];
    if (h >= N.ht[1] && h < N.ht[2]) return N.ht[0];
    return N.st;
  }
  function dynTariff(o, spot, netz, feedc) {
    var N = netz ? M.MODUL3[netz] : null, l0 = S.loadProfile(o.cons, 0, "eve", o.monthly, 0);
    var buy = new Float64Array(8760), feed = new Float64Array(8760), mon = new Uint8Array(8760), w = 0, ss = 0, k = 0;
    var MD = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    for (var m = 0; m < 12; m++) for (var d = 0; d < MD[m] * 24; d++) mon[k++] = m;
    for (var i = 0; i < 8760; i++) { w += l0[i]; ss += l0[i] * spot[i]; }
    var avg = ss / w, neg = 0;
    for (var j = 0; j < 8760; j++) {
      buy[j] = o.price + 1.19 * (spot[j] - avg) / 10 + (N ? 1.19 * (m3Price(N, j % 24, mon[j]) - N.st) : 0);
      feed[j] = spot[j] < 0 ? 0 : feedc; if (spot[j] < 0) neg++;
    }
    return { buy: buy, feed: feed, spotAvg: avg, neg: neg };
  }
  function costRule(gen, load, cap, pw, fc, T, fine) {
    var st = fine ? 12 : 1, soc = 0, pmax = (pw || Math.min(cap * 0.5, 5)) / st, stby = cap > 0 ? 0.025 / st : 0, fq = (fc || Infinity) / st, cost = 0;
    for (var i = 0, n = 8760 * st; i < n; i++) {
      var h = fine ? (i / 12) | 0 : i, g = gen[h] / st, l = fine ? S.stepLoad(load, h, i) : load[h], s = g - l - stby;
      if (s >= 0) { var c = cap > 0 ? Math.min(s, pmax, (cap - soc) / ETA) : 0; soc += c * ETA; cost -= Math.min(s - c, fq) * T.feed[h] / 100; }
      else { var need = -s, dis = cap > 0 ? Math.min(need, pmax, soc * ETA) : 0; soc -= dis / ETA; cost += (need - dis) * T.buy[h] / 100; }
    }
    return cost;
  }
  function costOpt(gen, load, cap, pw, fc, T, allowGrid) {
    var dq = 0.2, N = Math.round(cap / dq) + 1, pmax = pw || Math.min(cap * 0.5, 5), stby = 0.025, V = new Float64Array(8761 * N);
    function vAt(base, x) { var f = x / dq, i = Math.floor(f); if (i >= N - 1) return V[base + N - 1]; if (i < 0) i = 0; var w = f - i; return V[base + i] * (1 - w) + V[base + i + 1] * w; }
    function best(h, soc, base) {
      var net = load[h] + stby - gen[h], sur = Math.max(0, -net), def = Math.max(0, net), pb = T.buy[h] / 100, pf = T.feed[h] / 100;
      var cMax = Math.min(pmax, (cap - soc) / ETA), dMax = Math.min(def, pmax, soc * ETA), bv = Infinity, ba = 0, gc = 0;
      function tryA(a) {
        if (a >= 0) { if (a > cMax + 1e-12 || (!allowGrid && a > sur + 1e-12)) return; } else if (-a > dMax + 1e-12) return;
        var g = net + a, s2 = a >= 0 ? soc + a * ETA : soc + a / ETA;
        if (g < -fc) g = -fc; // Einspeisegrenze: Rest wird abgeregelt
        var v = (g > 0 ? g * pb : g * pf) + vAt(base, Math.max(0, Math.min(cap, s2)));
        if (v < bv - 1e-12) { bv = v; ba = a; }
      }
      tryA(0); if (sur > 0) tryA(Math.min(sur, cMax)); if (dMax > 0) tryA(-dMax);
      var st = dq / ETA, a;
      for (a = st; a < dMax - 1e-9; a += dq * ETA) tryA(-a);
      var top = allowGrid ? cMax : Math.min(sur, cMax);
      for (a = st; a < top - 1e-9; a += st) tryA(a);
      if (allowGrid) tryA(cMax);
      return [bv, ba, Math.max(0, ba - sur)];
    }
    for (var h = 8759; h >= 0; h--) { var b = (h + 1) * N, me = h * N; for (var s = 0; s < N; s++) V[me + s] = best(h, s * dq, b)[0]; }
    var soc = 0, cost = 0, grid = 0;
    for (var t = 0; t < 8760; t++) {
      var r = best(t, soc, (t + 1) * N), g = load[t] + stby - gen[t] + r[1];
      if (g < -fc) g = -fc;
      cost += g > 0 ? g * T.buy[t] / 100 : g * T.feed[t] / 100; grid += r[2];
      soc = Math.max(0, Math.min(cap, r[1] >= 0 ? soc + r[1] * ETA : soc + r[1] / ETA));
    }
    return { cost: cost, gridCharge: grid };
  }
  // Vorbereitung: Profile und Tarif; danach je Speichergröße dynStep (einzeln, damit der Browser zwischendurch zeichnen kann)
  function dynPrepare(o, r, spot, netz) {
    var W = o.region && o.region.weather;
    if (W && !o.region.wx) { o = clone(o); o.region = Object.assign({}, o.region, { wx: W.wx(W.main) }); }
    var pr = S.profiles(o), feedc = tariff(o, kwpOf(o.roofs)), T = dynTariff(o, spot, netz, feedc);
    var caps = DYNCAPS.slice(); if (caps.indexOf(r.cap) < 0) caps.push(r.cap); caps.sort(function (a, b) { return a - b; });
    // Fester Preis mit derselben Einspeiseregel: § 51 EEG hängt nicht am Bezugstarif, also auch hier 0 ct bei negativem Börsenpreis
    var TF = { buy: new Float64Array(8760).fill(o.price), feed: T.feed };
    return { o: o, r: r, pr: pr, T: T, TF: TF, netz: netz || null, caps: caps, rows: [] };
  }
  function dynStep(D, cap) {
    var o = D.o, r = D.r, pr = D.pr, T = D.T, pw = cap > 0 ? power(o, cap, r.cap) : 0;
    if (cap <= 0) { var c0 = costRule(pr.gen, pr.load, 0, 0, pr.fc, T, true), h0 = costRule(pr.gen, pr.load, 0, 0, pr.fc, T, false); D.c0 = c0; D.h0 = h0; D.f0 = costRule(pr.gen, pr.load, 0, 0, pr.fc, D.TF, true); D.rows.push({ cap: 0, fest: 0, regel: 0, klug: 0, netz: 0, gc: 0, cost: 0 }); return; }
    var fine = costRule(pr.gen, pr.load, cap, pw, pr.fc, T, true), hr = costRule(pr.gen, pr.load, cap, pw, pr.fc, T, false);
    var k = costOpt(pr.gen, pr.load, cap, pw, pr.fc, T, false), n = costOpt(pr.gen, pr.load, cap, pw, pr.fc, T, true);
    var regel = D.c0 - fine, add = function (c) { return regel + Math.max(0, hr - c); };
    var fest = D.f0 - costRule(pr.gen, pr.load, cap, pw, pr.fc, D.TF, true);
    D.rows.push({ cap: cap, fest: fest, regel: regel, klug: add(k.cost), netz: add(n.cost), gc: n.gridCharge, cost: costFor(cap, r.cap, r.store) });
  }
  function dynFinish(D) {
    var life = D.o.life;
    var pick = function (k) {
      var b = D.rows.reduce(function (a, x) { return x[k] * life - x.cost > a[k] * life - a.cost + 1e-6 ? x : a; });
      return { cap: b.cap, save: b[k], net: b[k] * life - b.cost };
    };
    var off = D.rows.filter(function (x) { return Math.abs(x.cap - D.r.cap) < 1e-9; })[0];
    var steuVE = D.o.hp > 0 || D.o.ev > 0 || (D.o.pow || 0) >= 4.2;
    return { netz: D.netz, rows: D.rows, offer: off, best: { fest: pick("fest"), regel: pick("regel"), klug: pick("klug"), netz: pick("netz") },
      noBat: { fest: D.f0, dyn: D.c0 }, spotAvg: D.T.spotAvg, neg: D.T.neg, steuVE: steuVE, life: life };
  }
  function dynamic(o, r, spot, netz) { var D = dynPrepare(o, r, spot, netz); D.caps.forEach(function (c) { dynStep(D, c); }); return dynFinish(D); }

  // Kostenlose Vorschau: nur die Einordnung, keine Zahlen
  function teaser(r) { return { verdict: r.verdict, pvSize: r.pvSize.verdict, storeRate: r.storeRate, pvRate: r.pvRate, storeEst: r.storeEst, storeInv: r.storeInv, invDed: r.invDed }; }

  return { check: check, teaser: teaser, dynamic: dynamic, dynPrepare: dynPrepare, dynStep: dynStep, dynFinish: dynFinish, DYNCAPS: DYNCAPS, usable: usable, tariff: tariff, CASE_CT: CASE_CT, CASE_J: CASE_J, FIX: FIX, FIX_PV: FIX_PV, PVLIFE: PVLIFE, BRUTTO: BRUTTO, MAXCAP: MAXCAP };
})();
if (typeof module !== "undefined") module.exports = PRO;
