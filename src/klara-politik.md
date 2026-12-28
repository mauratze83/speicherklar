# Klara: Politik und Förderung

<!--
Wissensdatei für Klara, die KI-Hilfe auf speicherklar.de. Klara beantwortet Fragen zu Politik, Steuern und
Förderung NUR aus dieser Datei und nennt dabei immer Stand und Quelle.

Format je Eintrag:
## Thema
- Stand: JJJJ-MM-TT        (Tag, an dem der Eintrag gegen die Quelle geprüft wurde)
- Status: geltendes Recht | beschlossen | geplant | in Verhandlung | nicht geprüft
- Quelle: Name, https://…  (Primärquelle bevorzugt; Presse mit Datum)
- Prüfen bis: JJJJ-MM-TT   (danach nimmt der Worker den Eintrag von selbst heraus)
Danach 2–4 Sätze Inhalt. Keine Zahlen, die nicht in der Quelle stehen.

Pflege: geplante Aufgabe „Klara Politik-Check“ schlägt Änderungen vor (claude/klara-politik-vorschlag.md im Projekt),
Manuel gibt frei. Danach build.py laufen lassen und pushen. Abgelaufene Einträge meldet build.py als WARNUNG.
-->

## Einspeisevergütung heute (EEG 2023)
- Stand: 2026-12-28
- Status: geltendes Recht
- Quelle: Bundesnetzagentur, https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html
- Prüfen bis: 2026-12-31

Für neue PV-Anlagen auf Gebäuden mit Inbetriebnahme vom 01.08.2026 bis 31.12.2026 gelten bei Teileinspeisung (Überschuss) 7,70 ct/kWh für den Anteil bis 10 kWp und 6,66 ct/kWh für den Anteil über 10 bis 40 kWp, bei Volleinspeisung bis 10 kWp 12,22 ct/kWh. Der Satz gilt 20 Jahre plus den Rest des Jahres der Inbetriebnahme; maßgeblich ist der Tag der Inbetriebnahme. Die Bundesnetzagentur veröffentlicht die Sätze nur bis 31.12.2026, weil das EEG 2023 bis dahin anwendbar ist; die Nachfolgeregelung für Anlagen ab 01.01.2027 hat der Bundestag am 10.12.2026 beschlossen, der Bundesrat hat sie am 18.12.2026 passieren lassen (siehe EEG 2027). Rechner und Speicherklar Pro starten seit 25.12.2026 mit „EEG 2027“ (7 ct, höchstens 50 % Einspeisung); für Anlagen, die noch 2026 ans Netz gehen, wählt man „EEG heute“ mit 7,70 ct.

## EEG 2027 (von Bundestag und Bundesrat verabschiedet)
- Stand: 2026-12-28
- Status: beschlossen vom Bundestag am 10.12.2026 (2./3. Lesung, Fassung des Wirtschaftsausschusses); Bundesrat hat es am 18.12.2026 passieren lassen (TOP 58, Drucksache 735/26, Vermittlungsausschuss nicht angerufen, begleitende Entschließung); ausgefertigt am 21.12.2026, verkündet am 23.12.2026 (BGBl. 2026 I Nr. 426); tritt am 01.01.2027 in Kraft; EU-Beihilfegenehmigung steht aus (§ 104 EEG 2027: Förderregeln für ab 2027 begründete Ansprüche erst nach Genehmigung anwendbar, Bekanntmachung im Bundesanzeiger)
- Quelle: Bundesgesetzblatt 2026 I Nr. 426 vom 23.12.2026, https://www.recht.bund.de/bgbl/1/2026/426/VO.html; Gleiss Lutz, „EEG-Novelle 2027 tritt in Kraft“, 22.12.2026, https://www.gleisslutz.com/de/know-how/eeg-novelle-2027-tritt-kraft; Deutscher Bundestag, hib 1014/2026 vom 09.12.2026, https://www.bundestag.de/presse/hib/kurzmeldungen-1244174; Beschlussempfehlung Drucksache 21/9691, https://dserver.bundestag.de/btd/21/096/2109691.pdf; Tagesordnung 10.12.2026, https://www.bundestag.de/tagesordnung?week=50&year=2026; cleanthinking, 10.12.2026, https://www.cleanthinking.de/bundestag-beschliesst-eeg-netzpaket; Bundesrat, 1071. Sitzung am 18.12.2026, TOP 58, https://www.bundesrat.de/SharedDocs/TO/1071/tops/58.html; BundesratKOMPAKT 1071. Sitzung (Stand 18.12.2026), https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html; Bundesregierung, 18.12.2026, https://www.bundesregierung.de/breg-de/aktuelles/eeg-novelle-netzpaket-strom-2448636; pv magazine, 18.12.2026, https://www.pv-magazine.de/2026/12/18/bundesrat-laesst-eeg-2027-und-netzanschlusspaket-passieren/; ZfK, Energiegesetze-Ticker, Eintrag 11.12.2026, https://www.zfk.de/politik/deutschland/energiegesetze-ticker-deutschland-reiche
- Prüfen bis: 2027-01-04

Der Bundestag hat am 10.12.2026 das neue EEG beschlossen, zusammen mit dem Netzpaket. Neue Solaranlagen auf Gebäuden mit weniger als 20 kW, die bis Ende 2030 in Betrieb gehen, bekommen 20 Jahre lang eine feste Einspeisevergütung: 7 ct/kWh bei Inbetriebnahme 2027 und 2028, 6,5 ct/kWh 2029 und 6 ct/kWh 2030. Für neue kleine Anlagen ab 2031 gibt es nur noch den Marktwert, jährlich nach den Strompreisen des Vorjahres. Bis ein intelligentes Messsystem (Smart Meter) mit Steuerungseinrichtung eingebaut ist, dürfen neue Dachanlagen unter 20 kW höchstens 50 % ihrer Leistung einspeisen (§ 9 Abs. 2 in der Ausschussfassung); Anlagen von 20 bis unter 100 kW dauerhaft höchstens 50 %. Der Kabinettsentwurf vom 29.07.2026 hatte für kleine Anlagen keine feste Vergütung mehr vorgesehen; so ist es nicht beschlossen worden. Der Bundesrat hat das Gesetz am 18.12.2026 passieren lassen, ohne den Vermittlungsausschuss anzurufen; am 23.12.2026 wurde es im Bundesgesetzblatt verkündet (BGBl. 2026 I Nr. 426) und tritt am 01.01.2027 in Kraft. Noch nicht abgeschlossen: Die EU muss die Förderung beihilferechtlich genehmigen. Bis dahin dürfen die neuen Förderregeln für Strom aus Anlagen ab 2027 nicht angewandt werden (§ 104 EEG 2027); die Genehmigung macht das Wirtschaftsministerium im Bundesanzeiger bekannt. Bis 28.12.2026 war keine Genehmigung bekannt; auch die Bundesnetzagentur nennt noch keine Sätze für Anlagen ab 2027. Anlagen, die bis 31.12.2026 in Betrieb gehen, betrifft das neue EEG nicht. Rechner und Speicherklar Pro rechnen seit 25.12.2026 standardmäßig damit (Knopf „EEG 2027“): 7 ct, Einspeisung höchstens 50 % der Anlagenleistung, ab 20 kWp ohne Vergütung. Mit „EEG heute“ rechnen sie wie für Anlagen mit Inbetriebnahme 2026.

## Solarspitzengesetz
- Stand: 2026-12-28
- Status: geltendes Recht (seit 25.02.2025)
- Quelle: Verbraucherzentrale Hamburg, „Solarspitzen und Fördergelder: Neue Regeln für Photovoltaikanlagen“, https://www.vzhh.de/themen/bauen-immobilien-energie/erneuerbare-energien/solarspitzen-foerdergelder-neue-regeln-fuer-photovoltaikanlagen
- Prüfen bis: 2027-02-28

Für PV-Anlagen über 2 kWp, die ab dem 25.02.2025 in Betrieb gehen, gibt es keine Einspeisevergütung in Zeiten negativer Börsenstrompreise; diese Zeiten werden an die 20 Jahre Förderdauer angehängt. Solange kein intelligentes Messsystem mit Steuerbox eingebaut ist, darf die Anlage höchstens 60 % ihrer Leistung ins Netz einspeisen (Leistung, nicht Menge). Für neue Dachanlagen unter 20 kW ab 2027 hat der Bundestag am 10.12.2026 diese Grenze auf 50 % gesenkt (siehe EEG 2027, Bundesrat am 18.12.2026 passiert, EU-Genehmigung steht aus). Ein Speicher kann Strom aus diesen Zeiten auffangen. Der Rechner bildet im Modus „EEG heute“ weder die 60-%-Grenze noch die Stunden mit negativen Preisen ab.

## Umsatzsteuer: Nullsteuersatz
- Stand: 2026-12-28
- Status: geltendes Recht (seit 01.01.2023)
- Quelle: § 12 Abs. 3 Umsatzsteuergesetz, https://www.gesetze-im-internet.de/ustg_1980/__12.html
- Prüfen bis: 2027-05-30

Auf Lieferung und Installation von Solarmodulen, wesentlichen Komponenten und Speichern an den Betreiber einer PV-Anlage auf oder in der Nähe von Wohngebäuden fallen 0 % Umsatzsteuer an. Die Voraussetzung gilt als erfüllt, wenn die Anlage laut Marktstammdatenregister höchstens 30 kW (peak) hat. Auf der Rechnung steht dann 0 % Umsatzsteuer, Netto ist gleich Brutto. Ob es im Einzelfall passt, klärt der Installateur oder ein Steuerberater.

## Einkommensteuer: Steuerbefreiung kleiner Anlagen
- Stand: 2026-12-28
- Status: geltendes Recht
- Quelle: § 3 Nr. 72 Einkommensteuergesetz, https://www.gesetze-im-internet.de/estg/__3.html
- Prüfen bis: 2027-05-30

Einnahmen aus PV-Anlagen auf, an oder in Gebäuden sind einkommensteuerfrei, wenn die Anlage laut Marktstammdatenregister höchstens 30 kW (peak) je Wohn- oder Gewerbeeinheit hat, insgesamt höchstens 100 kW (peak) je Person oder Gesellschaft. Die einheitliche 30-kW-Grenze gilt für Anlagen, die nach dem 31.12.2024 angeschafft, in Betrieb genommen oder erweitert wurden (Jahressteuergesetz 2024); davor galten für Mehrfamilienhäuser 15 kW (peak) je Einheit. Für Einzelfälle (Vermietung, mehrere Anlagen, Gewerbe) ist ein Steuerberater oder Lohnsteuerhilfeverein die richtige Stelle.

## Stromsteuer
- Stand: 2026-12-28
- Status: beschlossen vom Bundestag am 27.11.2026 (Haushaltsbegleitgesetz 2027), befristet auf 2027; vom Bundesrat am 18.12.2026 gebilligt (TOP 1b, Drucksache 688/26); verkündet am 21.12.2026 (BGBl. 2026 I Nr. 393, Artikel 15), in Kraft ab 01.01.2027; Fortsetzung ab 2028 geplant, nicht beschlossen
- Quelle: Bundesgesetzblatt 2026 I Nr. 393 vom 21.12.2026, https://www.recht.bund.de/bgbl/1/2026/393/VO.html; Bundesregierung, 27.11.2026, https://www.bundesregierung.de/breg-de/aktuelles/stromsteuer-spritpreisdeckel-2461514; Deutscher Bundestag (hib), 27.11.2026, https://www.bundestag.de/presse/hib/kurzmeldungen-1238868; Zoll, Fachmeldung 03.12.2026, https://www.zoll.de/SharedDocs/Fachmeldungen/Aktuelle-Einzelmeldungen/2026/steuern_stromsteuer_senkung_1.html; Bundesrat, Plenarsitzung 18.12.2026, TOP 1b (Stand 08.12.2026), https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/01b.html; BundesratKOMPAKT 1071. Sitzung (Stand 18.12.2026), https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html; Deutsche Energien Partner, Stand 21.12.2026, https://deutsche-energien-partner.de/stromsteuer-2027/; zusammengefasst im Artikel https://speicherklar.de/ratgeber/stromsteuer-stromspeicher.html
- Prüfen bis: 2027-01-04

Die Stromsteuer beträgt bis Ende 2026 2,05 ct je kWh, dazu kommt Umsatzsteuer. Der Bundestag hat am 27.11.2026 mit dem Haushaltsbegleitgesetz 2027 beschlossen, sie für alle Verbraucher aufs EU-Minimum von 0,1 ct je kWh zu senken, gültig vom 1. Januar bis 31. Dezember 2027. Der Bundesrat hat das Haushaltsbegleitgesetz am 18.12.2026 gebilligt; verkündet wurde es am 21.12.2026 (BGBl. 2026 I Nr. 393), die Senkung gilt ab 1. Januar 2027. Eine Fortsetzung über 2027 hinaus ist angestrebt, muss aber im Haushalt 2028 finanziert werden und ist nicht beschlossen. Gibt der Versorger die Senkung voll weiter, wird Strom rund 2,32 ct je kWh billiger. Für die Planung eines Speichers ändert sich laut Speicherklar-Artikel wenig: Die beste Größe bleibt gleich, mit der Senkung für 2027 bezahlt sich der Speicher im Beispiel nach 7,7 statt 7,6 Jahren.

## KfW-Kredit
- Stand: 2026-12-28
- Status: geltendes Programm
- Quelle: KfW, Programm 270 „Erneuerbare Energien – Standard“, https://www.kfw.de/270
- Prüfen bis: 2027-03-31

Die KfW bietet mit Programm 270 einen Kredit für PV-Anlagen, mit dem auch Batteriespeicher finanziert werden können. Beantragt wird er bei einer Bank oder Sparkasse nach Wahl, bevor das Vorhaben beginnt, also vor einem bindenden Kaufvertrag. Einen bundesweiten Zuschuss nur für Stromspeicher gibt es nicht; das frühere KfW-Programm 442 kann nicht mehr beantragt werden. Konditionen ändern sich, deshalb immer direkt bei der KfW nachsehen.

## Landes- und Kommunalförderung
- Stand: 2026-11-17
- Status: nicht geprüft
- Quelle: keine geprüfte Quelle
- Prüfen bis: 2027-06-30

Zu Förderprogrammen der Länder, Städte und Stadtwerke hat Speicherklar keinen geprüften Stand, weil sie oft wechseln und schnell ausgeschöpft sind. Klara nennt keine einzelnen Programme, sondern verweist auf die Förderseite des eigenen Bundeslands, der Stadt oder des Stadtwerks und auf die Verbraucherzentrale.

## Zeitvariables Netzentgelt (§ 14a EnWG, Modul 3)
- Stand: 2026-12-08
- Status: geltendes Recht (Pflichtangebot der Netzbetreiber seit 01.04.2025)
- Quelle: BDEW-Anwendungshilfe Modul 3, Version 1.2 vom 17.07.2026, https://www.bdew.de/media/documents/2026-07-17_BDEW-Anwendungshilfe_Modul-3_V1.2.pdf
- Prüfen bis: 2027-06-30

Modul 3 ist ein Netzentgelt mit Niedrig-, Standard- und Hochlasttarif nach Uhrzeit. Es gibt es nur zusätzlich zu Modul 1 (pauschaler Rabatt) für Haushalte mit steuerbarer Verbrauchseinrichtung (Wärmepumpe, Wallbox, Speicher ab 4,2 kW Netzbezug) und intelligentem Messsystem. Zeitfenster und Preise legt jeder Netzbetreiber in seinem Preisblatt fest; sie gelten in mindestens zwei Quartalen. Ein Haushalt mit Standardprofil soll ohne Verschiebung gleich viel zahlen wie ohne Modul 3.

## Netzstrom im Heimspeicher (MiSpeL)
- Stand: 2026-12-08
- Status: Festlegung der Bundesnetzagentur; Pauschaloption wartet auf beihilferechtliche Genehmigung
- Quelle: Bundesnetzagentur, Hintergrundpapier MiSpeL vom 01.10.2026, https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Aufsicht/MiSpeL/DL/Hintergrundpapier.pdf?__blob=publicationFile&v=3
- Prüfen bis: 2027-03-31

Die Festlegung MiSpeL regelt, wie ein Speicher Netzstrom laden kann, ohne dass die Einspeisevergütung für den Solarstrom verloren geht. Für PV-Anlagen bis 30 kWp gibt es eine Pauschaloption: Ein Zähler mit Viertelstundenwerten am Hausanschluss genügt, Einspeisung bis 500 kWh je kWp gilt pauschal als förderfähig. Bis 30.09.2027 braucht man für die Optionen das Einverständnis von Netz- und Messstellenbetreiber.
