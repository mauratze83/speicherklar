/* Marktspannen für den Preis-Check in Speicherklar Pro.
   Ein- bis zweimal im Jahr prüfen und STAND anpassen. Werte inkl. Montage, brutto (Privatkunden, 0 % MwSt. auf PV seit 2023). */
var MARKT = {
  STAND: "Dezember 2026",
  QUELLEN: [
    "Stichprobe von rund 300 echten Angeboten mit Angebotsdatum 2026 (ausgewertet Dezember 2026)",
    "42watt Magazin, Photovoltaik Kosten 2026 (Juli 2026), u. a. nach Fraunhofer ISE",
    "ADAC, Stromspeicher für PV-Anlage (August 2026)",
    "Verbraucherzentrale: 300–700 €/kWh für Speicher inkl. Einbau",
    "42watt Magazin: Austausch des Wechselrichters 1.000–2.000 €"
  ],
  // PV ohne Speicher, €/kWp nach Anlagengröße: [bis kWp, untere Grenze, obere Grenze]
  // Seit 19.12.2026 aus der Angebots-Stichprobe (etwa mittlere Hälfte), bis 5 kWp unverändert (zu wenig Daten).
  PV: [[5, 1335, 1800], [10, 1250, 1850], [15, 1000, 1300], [99, 900, 1150]],
  // Speicher inkl. Einbau, € je kWh nutzbar. Kleine Speicher kosten je kWh mehr.
  // Seit 19.12.2026: Stichprobe Median 418 €/kWh (P10–P90 314–530), Mitte etwas höher, weil dort oft nur der Gerätepreis steht.
  SPEICHER: { lo: 350, hi: 600, kleinBis: 6, kleinAufschlag: 100, mitte: 450 },
  // Normaler PV-Wechselrichter (ohne Speicher), €. Wird abgezogen, wenn das Angebot ihn im Speicherpreis nennt
  // (Hybrid-Wechselrichter, „Hauskraftwerk“), seit 06.12.2026. Quelle: 42watt, Kosten für den Austausch.
  WECHSELRICHTER: { lo: 1000, hi: 2000, mitte: 1500 },
  // Zeitvariables Netzentgelt nach § 14a EnWG Modul 3 (seit 08.12.2026), netto ct/kWh, Preisblätter 2026 laut 14a-atlas.de.
  // st = Standardtarif (normaler Arbeitspreis), nt/ht = Niedrig-/Hochlasttarif mit Uhrzeiten [von, bis), q = Monate 0–11, in denen
  // die Stufen gelten (sonst Standardtarif). Jedes Jahr mit den neuen Preisblättern (bis 15.10. für das Folgejahr) prüfen.
  MODUL3_STAND: "Preisblätter 2026",
  MODUL3: {
    westnetz: { name: "Westnetz", st: 9.53, nt: [0.95, 0, 7], ht: [15.65, 15, 20], q: null },
    netzebw: { name: "Netze BW", st: 7.57, nt: [3.03, 10, 14], ht: [11.06, 17, 22], q: null },
    bayernwerk: { name: "Bayernwerk Netz", st: 4.72, nt: [0.47, 10, 15], ht: [9.03, 17, 22], q: [3, 4, 5, 6, 7, 8] },
    // Syna (seit 11.12.2026): Preisblatt 6a/6b 2026 laut 14a-atlas.de, Stufen nur Q1 + Q4
    syna: { name: "Syna", st: 8.67, nt: [0.87, 0, 6], ht: [13.46, 17, 21], q: [0, 1, 2, 9, 10, 11] }
  }
};
if (typeof module !== "undefined") module.exports = MARKT;
