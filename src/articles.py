"""Ratgeber-Artikel für speicherklar.de. Jeder Artikel: slug, Titel, Beschreibung, Datum, HTML-Inhalt."""

STAND = "November 2026"
BEISPIEL = ("Alle Beispiele: Standort Ruhrgebiet (PLZ 4…), Dachneigung 35°, Speicherpreis 500 €/kWh inkl. Einbau, "
            "Strompreis 33 ct/kWh, Einspeisevergütung 7 ct/kWh mit höchstens 50 % Einspeisung (EEG 2027, für Anlagen ab 2027), 15 Jahre Lebensdauer, wenn nicht anders angegeben. "
            "Gerechnet mit dem Speicherklar-Rechner: Jahressimulation in 5-Minuten-Schritten mit Sonnendaten aus PVGIS 2014–2023 und dem Wetterverlauf eines echten Jahres (2020).")

# Standardwerte für die automatischen Grafiken (gleich wie BEISPIEL). Jede Grafik ändert nur, was sie in "p" angibt.
CHART_BASE = {"region": "4", "roofs": [{"kwp": 9, "tilt": 35, "aspect": 0}], "cons": 4500, "ev": 0, "evTime": "eve",
              "bat": 6, "bprice": 500, "life": 15, "price": 33, "feed": 7, "feedLimit": 0.5}

ARTICLES = [
{
"slug": "dynamischer-stromtarif-speicher",
"cta": "pro",
"kennzahl": {"v": "6 kWh", "t": "bleiben im Beispiel die beste Speichergröße, mit festem und mit dynamischem Tarif"},
"related": ["speicher-e-auto", "stromspeicher-lohnt-sich-2027", "pv-angebot-pruefen"],
"bars": {"title": "Bilanz des 6-kWh-Speichers nach 15 Jahren: fester und dynamischer Tarif", "caption": "9 kWp Süd, 35°, 4.500 kWh, Speicher 500 €/kWh, mittlerer Strompreis 33 ct/kWh, Einspeisung 7,70 ct (0 ct bei negativem Börsenpreis, bei beiden Tarifen), Börsenpreise 2025. Die beiden unteren Zeilen sind Obergrenzen mit voller Kenntnis des ganzen Jahres.",
         "rows": [["Fester Preis", 3070], ["Dynamisch, ohne Preissteuerung", 3499], ["Dynamisch, klug gesteuert", 4069], ["Dynamisch, klug mit Netzladung", 4195]], "best": "Dynamisch, klug mit Netzladung", "mark": "Fester Preis"},
"title": "Dynamischer Stromtarif mit Speicher: Lohnt sich das?",
"seo_title": "Dynamischer Stromtarif mit Speicher",
"h1": "Dynamischer Stromtarif mit Speicher: Lohnt sich das?",
"desc": "Dynamischer Stromtarif und Modul 3 mit PV-Speicher: Die beste Größe bleibt im Beispiel bei 6 kWh. Mehr wert wird der Speicher nur mit guter Steuerung.",
"date": "2026-12-08",
"updated": "2026-12-25",
"lead": "Die richtige Speichergröße ändert ein dynamischer Tarif im Beispiel nicht: Es bleiben 6 kWh. Der Speicher wird aber mehr wert, je klüger er nach dem Preis gesteuert wird. Ohne Speicher zahlt ein PV-Haus mit dynamischem Tarif sogar etwas mehr.",
"body": """
<p>Mit einem dynamischen Tarif kostet Strom jede Stunde etwas anderes, je nach Börsenpreis vom Vortag. Dazu kommt seit 01.04.2025 Modul 3 nach § 14a EnWG: ein Netzentgelt, das sich nach der Uhrzeit richtet. Beides soll einen Speicher wertvoller machen. Ich habe nachgerechnet, ob das stimmt und ob du deshalb einen größeren Speicher brauchst.</p>
<p>Mein Beispiel: 9 kWp auf einem Süddach im Ruhrgebiet, 4.500 kWh Verbrauch im Jahr, Speicher für 500 €/kWh, Einspeisevergütung 7,70 ct wie für Anlagen mit Inbetriebnahme 2026 (die Werte mit EEG 2027 stehen unter der ersten Tabelle). Für den dynamischen Tarif nehme ich die echten Börsenpreise 2025 von <a href="https://www.smard.de/home/marktdaten" rel="noopener">SMARD</a> (Bundesnetzagentur), Stunde für Stunde. Das mittlere Preisniveau bleibt bei 33 ct: Ein Haushalt ohne PV zahlt mit dem dynamischen Tarif im Mittel genau so viel wie mit festem Preis. So zeigt der Vergleich nur, was die Uhrzeit ausmacht.</p>

<h2>Die Größe bleibt, der Wert steigt</h2>
<p>Wie viel ein Speicher mit dynamischem Tarif bringt, hängt davon ab, wie er gesteuert wird. Ich rechne drei Fälle. Ohne Preissteuerung lädt er Überschuss und deckt den Bedarf, wie ein üblicher Speicher. Klug gesteuert hält er Strom für teure Stunden zurück und lädt gezielt, wenn der Börsenpreis negativ ist. Mit Netzladung darf er zusätzlich billigen Netzstrom laden.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Tarif und Steuerung</th><th>Beste Größe</th><th>Ersparnis pro Jahr</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr><td>Fester Preis 33 ct</td><td class="num">6 kWh</td><td class="num">405 €</td><td class="num">+3.070 €</td></tr>
<tr><td>Dynamisch, ohne Preissteuerung</td><td class="num">6 kWh</td><td class="num">433 €</td><td class="num">+3.499 €</td></tr>
<tr><td>Dynamisch, klug gesteuert</td><td class="num">6 kWh</td><td class="num">471 €</td><td class="num">+4.069 €</td></tr>
<tr class="hl"><td>Dynamisch, klug mit Netzladung</td><td class="num">6 kWh</td><td class="num">480 €</td><td class="num">+4.195 €</td></tr>
</tbody></table></div>
<p>In allen Fällen bringen 6 kWh am meisten. Mit dem EEG 2027 (7 ct, höchstens 50 % Einspeisung) bleibt es bei 6 kWh, die Ersparnis steigt leicht: fester Preis 421 €, ohne Preissteuerung 450 €, klug gesteuert 500 €, mit Netzladung 508 € im Jahr. Beim festen Preis mit 7,70 ct zeigt der kostenlose Rechner 393 € statt 405 €, weil er die Stunden mit negativem Börsenpreis nicht kennt (dazu unten mehr). Die klug gesteuerten Fälle sind eine Obergrenze: Die Rechnung kennt Preise, Sonne und Verbrauch des ganzen Jahres im Voraus. Das schafft kein Gerät. Echte Steuerungen landen irgendwo zwischen der zweiten und der vierten Zeile. Netzladung bringt im Haus ohne Wärmepumpe wenig, der Speicher lädt dafür nur rund 230 kWh im Jahr aus dem Netz.</p>
<!--BARS-->

<h2>Ohne Speicher wird es teurer</h2>
<p>Ein PV-Haus kauft Strom vor allem abends und im Winter zu. Genau dann ist Börsenstrom teuer. Mittags, wenn er billig ist, liefert das eigene Dach. Im Beispiel kostet der Strom aus dem Netz ohne Speicher deshalb 539 € im Jahr statt 490 € mit festem Preis, jeweils abzüglich der Einspeisevergütung. Ein dynamischer Tarif lohnt sich für ein PV-Haus erst, wenn Speicher, E-Auto oder Wärmepumpe nach dem Preis gesteuert werden.</p>
<p>In beiden Zahlen ist eingerechnet, dass neue Anlagen bei negativen Börsenpreisen keine Einspeisevergütung bekommen. Das gilt nach <a href="https://www.gesetze-im-internet.de/eeg_2014/__51.html" rel="noopener">§ 51 EEG</a> für Anlagen ab dem 25.02.2025, egal welchen Stromtarif du hast, und zwar ab dem Jahr nach dem Einbau des Smart Meters. Ab 7 kWp ist das Smart Meter Pflicht. 2025 gab es 401 Stunden mit negativem Preis. Die ausgefallenen Stunden hängt das EEG hinten an die 20 Jahre Vergütung an (§ 51a). Das rechne ich nicht ein.</p>

<h2>Mit Wärmepumpe und Modul 3</h2>
<p>Modul 3 bekommt nur, wer eine Wärmepumpe, eine Wallbox oder einen Speicher ab 4,2 kW Ladeleistung aus dem Netz hat, dazu ein Smart Meter. Es kommt immer zusammen mit Modul 1, dem pauschalen Rabatt aufs Netzentgelt. Die Zeitfenster legt jeder Netzbetreiber selbst fest. Bei Westnetz im Ruhrgebiet kostet das Netzentgelt 2026 von 0 bis 7 Uhr 0,95 ct statt 9,53 ct, von 15 bis 20 Uhr 15,65 ct, jeweils netto (Preisblatt 2026 laut <a href="https://www.14a-atlas.de/netzbetreiber/westnetz/" rel="noopener">§14a-Atlas</a>).</p>
<p>Gleiches Haus, dazu 3.500 kWh Wärmepumpe, Börsenpreise 2025 und Modul 3 von Westnetz:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Tarif und Steuerung</th><th>Beste Größe</th><th>Ersparnis mit 8 kWh pro Jahr</th></tr></thead>
<tbody>
<tr><td>Fester Preis 33 ct</td><td class="num">8 kWh</td><td class="num">450 €</td></tr>
<tr><td>Dynamisch + Modul 3, ohne Preissteuerung</td><td class="num">8 kWh</td><td class="num">487 €</td></tr>
<tr><td>Dynamisch + Modul 3, klug gesteuert</td><td class="num">8 kWh</td><td class="num">549 €</td></tr>
<tr class="hl"><td>Dynamisch + Modul 3, klug mit Netzladung</td><td class="num">8 kWh</td><td class="num">702 €</td></tr>
</tbody></table></div>
<p>Auch hier bleibt die beste Größe bei 8 kWh. Modul 3 allein bringt ohne Steuerung fast nichts. Erst wenn der Speicher nachts billig lädt und zwischen 15 und 20 Uhr entlädt, wird es deutlich mehr. Dafür lädt er rund 1.280 kWh im Jahr aus dem Netz. Bei Netzbetreibern mit dem billigen Fenster mittags, etwa Bayernwerk, bringt Netzladung weniger, weil dann ohnehin Sonnenstrom da ist.</p>

<h2>Netzstrom im Speicher: noch nicht frei</h2>
<p>Ein Speicher, der Netzstrom lädt, mischt ihn mit Solarstrom, für den es Einspeisevergütung gibt. Wie das abgerechnet wird, regelt die Festlegung MiSpeL der Bundesnetzagentur. Für kleine Anlagen bis 30 kWp gibt es eine Pauschaloption, ein Zähler mit Viertelstundenwerten am Hausanschluss genügt. Bis 30.09.2027 brauchst du aber das Einverständnis von Netz- und Messstellenbetreiber, und für die Pauschaloption fehlt noch die beihilferechtliche Genehmigung (Stand 01.10.2026, <a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Aufsicht/MiSpeL/DL/Hintergrundpapier.pdf?__blob=publicationFile&amp;v=3" rel="noopener">Hintergrundpapier der Bundesnetzagentur</a>). Rechne also nicht fest mit der letzten Zeile der Tabellen.</p>

<h2>Wann ein dynamischer Tarif eher nicht hilft</h2>
<ul>
<li><b>Dein Speicher kann nicht nach Preis steuern:</b> Dann bekommst du nur die Zeile „ohne Preissteuerung“. Frag vor dem Kauf, ob das System Börsenpreise kennt.</li>
<li><b>Dein E-Auto lädt selbst in den billigsten Stunden:</b> Dann nimmt es dem Speicher Arbeit ab. Im Beispiel mit 2.000 kWh E-Auto, dynamischem Tarif und Modul 3 sinkt die beste Größe von 10 kWh (Laden abends) auf 6 kWh, wenn das Auto in den drei billigsten Stunden des Tages lädt. Mehr dazu unter <a href="speicher-e-auto.html">Speicher mit E-Auto</a>.</li>
<li><b>Du hast kein Smart Meter:</b> Ohne Viertelstundenzähler gibt es weder dynamischen Tarif noch Modul 3.</li>
</ul>

<h2>Was das Modell nicht abbildet</h2>
<p>Die Börsenpreise sind die von 2025, das Wetter ist ein echtes Jahr (2020). Sonnige Stunden und billige Börsenstunden fallen deshalb nicht genau zusammen. Ich rechne mit dem Standardlastprofil, ohne Zinsen und mit gleichem Preisniveau über 15 Jahre. Der kostenlose Rechner bleibt beim festen Preis. Speicherklar Pro zeigt die Rechnung mit dynamischem Tarif und Modul 3 für dein Angebot als eigenen Abschnitt im Bericht.</p>
""",
"faq": [
("Brauche ich mit dynamischem Stromtarif einen größeren Speicher?", "Im Beispiel nicht. Mit 9 kWp und 4.500 kWh bleiben 6 kWh die beste Größe, mit Wärmepumpe 8 kWh, egal ob fester oder dynamischer Tarif."),
("Lohnt sich ein dynamischer Tarif mit PV-Anlage ohne Speicher?", "Meist nicht. Ein PV-Haus kauft vor allem abends und im Winter zu, wenn Börsenstrom teuer ist. Im Beispiel kostet der Netzstrom abzüglich Einspeisevergütung dann 539 € statt 490 € im Jahr."),
("Darf mein Speicher Netzstrom laden?", "Technisch ja. Bei einer Anlage mit Einspeisevergütung regelt das die Festlegung MiSpeL der Bundesnetzagentur. Bis 30.09.2027 brauchst du das Einverständnis von Netz- und Messstellenbetreiber (Stand 01.10.2026)."),
],
},
{
"slug": "stromspeicher-preisentwicklung-2027",
"kennzahl": {"v": "432 €/kWh", "t": "so billig müsste der Speicher nach einem Jahr Warten sein, damit es sich lohnt"},
"related": ["stromspeicher-preis-pro-kwh", "stromspeicher-lohnt-sich-2027", "stromspeicher-groesse-berechnen"],
"bars": {"title": "Bilanz nach 15 Jahren: jetzt kaufen oder warten", "caption": "9 kWp Süd, 4.500 kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), beste Speichergröße zum jeweiligen Preis. Beim Warten ist die entgangene Ersparnis schon abgezogen.",
         "rows": [["Jetzt, 500 €/kWh", 3165], ["1 Jahr warten, 450 €/kWh", 3054], ["1 Jahr warten, 400 €/kWh", 3386], ["2 Jahre warten, 400 €/kWh", 2975]], "best": "1 Jahr warten, 400 €/kWh", "mark": "Jetzt, 500 €/kWh"},
"title": "Stromspeicher-Preisentwicklung: Lohnt sich Warten bis 2027?",
"seo_title": "Stromspeicher Preisentwicklung 2027: Warten?",
"h1": "Stromspeicher-Preisentwicklung: Lohnt sich Warten bis 2027?",
"desc": "Stromspeicher-Preisentwicklung 2027: Warten lohnt im Beispiel nur, wenn der Preis von 500 auf unter rund 432 €/kWh fällt. Ein Jahr Warten kostet 411 €.",
"date": "2026-11-25",
"updated": "2026-12-26",
"lead": "Meistens nicht. Jedes Jahr ohne Speicher kostet dich im Beispiel 411 € Ersparnis. Damit sich ein Jahr Warten lohnt, müsste der Speicher danach unter rund 432 €/kWh kosten statt 500 €/kWh, also gut 13 % billiger sein.",
"body": """
<p>Speicher werden billiger, das liest man überall. Also lieber noch warten? Wie schnell die Preise fallen, kann ich dir nicht sagen, das weiß niemand. Ich kann dir aber ausrechnen, wie stark sie fallen müssten, damit Warten sich lohnt.</p>
<p>Mein Beispiel: 9 kWp auf einem Süddach im Ruhrgebiet, 4.500 kWh Verbrauch im Jahr, Strompreis 33 ct, Einspeisevergütung 7 ct nach dem EEG 2027 mit höchstens 50 % Einspeisung, 15 Jahre Lebensdauer. Gekauft zusammen mit der PV-Anlage für 500 €/kWh inklusive Einbau. Am meisten bringt dann ein Speicher mit 6 kWh: Er spart 411 € im Jahr und steht nach 15 Jahren bei +3.165 €.</p>

<h2>Was ein Jahr Warten kostet</h2>
<p>Wartest du, läuft die PV-Anlage ein Jahr ohne Speicher. Die 411 € Ersparnis aus diesem Jahr sind weg. Dafür kaufst du später vielleicht günstiger. So sieht die Rechnung aus, jeweils mit der besten Größe zum Preis und mit der entgangenen Ersparnis abgezogen:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Preis beim Kauf</th><th>Beste Größe</th><th>Jetzt kaufen</th><th>1 Jahr warten</th><th>2 Jahre warten</th></tr></thead>
<tbody>
<tr class="hl"><td>500 €/kWh</td><td class="num">6 kWh</td><td class="num">+3.165 €</td><td class="num">+2.754 €</td><td class="num">+2.343 €</td></tr>
<tr><td>450 €/kWh</td><td class="num">6 kWh</td><td class="num">–</td><td class="num">+3.054 €</td><td class="num">+2.643 €</td></tr>
<tr><td>400 €/kWh</td><td class="num">7 kWh</td><td class="num">–</td><td class="num">+3.386 €</td><td class="num">+2.975 €</td></tr>
<tr><td>350 €/kWh</td><td class="num">7 kWh</td><td class="num">–</td><td class="num">+3.736 €</td><td class="num">+3.325 €</td></tr>
<tr><td>300 €/kWh</td><td class="num">8 kWh</td><td class="num">–</td><td class="num">+4.129 €</td><td class="num">+3.718 €</td></tr>
</tbody></table></div>
<p>Die Grenze liegt bei rund 432 €/kWh. Kostet der Speicher nach einem Jahr mehr, war Warten ein Verlust. Wartest du zwei Jahre, muss er unter rund 373 €/kWh fallen. Das wären gut 13 % weniger in einem Jahr oder gut 25 % in zwei Jahren.</p>
<!--BARS-->

<h2>Der Preisunterschied zwischen Angeboten ist größer</h2>
<p>Für Speicher inklusive Einbau nennt die Verbraucherzentrale eine Spanne von 300 bis 700 €/kWh. Zwischen einem teuren und einem günstigen Angebot liegen also bis zu 400 €/kWh. Ein Jahr Warten müsste dir rund 70 €/kWh bringen. Mehrere Angebote einholen bringt dir meist mehr als Abwarten.</p>
<p>Wie du den Preis je kWh aus deinem Angebot ausrechnest und welche Größe zu welchem Preis passt, steht unter <a href="stromspeicher-preis-pro-kwh.html">Was darf ein Stromspeicher pro kWh kosten?</a></p>

<h2>Und mit dem neuen EEG?</h2>
<p>Stand 26.12.2026: Der Bundestag hat das neue EEG am 10.12.2026 beschlossen, der Bundesrat hat es am 18.12.2026 passieren lassen. Neue Dachanlagen unter 20 kW bekommen 20 Jahre lang eine feste Vergütung: 7 ct je kWh bei Inbetriebnahme 2027 oder 2028, 6,5 ct im Jahr 2029 und 6 ct im Jahr 2030 (<a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Bis ein Smart Meter mit Steuerbox eingebaut ist, dürfen sie höchstens 50 % ihrer Leistung einspeisen. Am 23.12.2026 wurde es im Bundesgesetzblatt verkündet (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>), es gilt ab 01.01.2027. Noch offen ist die Genehmigung der EU: Erst danach dürfen die neuen Vergütungssätze angewandt werden. Was das für deinen Speicher heißt, steht unter <a href="einspeiseverguetung-2027.html">Einspeisevergütung 2027</a>.</p>
<p>Die Zahlen oben rechnen schon mit 7 ct und der 50-%-Grenze. Geht deine Anlage noch 2026 ans Netz (7,70 ct, ohne 50-%-Grenze), spart der 6-kWh-Speicher 393 € im Jahr, und die Grenze fürs Warten liegt bei rund 435 €/kWh nach einem Jahr und rund 376 €/kWh nach zwei Jahren. Am Ergebnis ändert das fast nichts.</p>
<p>Was das neue EEG sonst für deinen Speicher ändert, steht unter <a href="stromspeicher-lohnt-sich-2027.html">Lohnt sich ein Stromspeicher 2027?</a></p>

<h2>Wann Warten doch sinnvoll ist</h2>
<ul>
<li><b>Dein Angebot ist teuer:</b> Liegt der Speicher am oberen Ende der Spanne, verhandle oder hol ein zweites Angebot. Das ist kein Warten auf den Markt, sondern auf einen fairen Preis.</li>
<li><b>Dein Verbrauch ändert sich bald:</b> Kommen in ein, zwei Jahren eine Wärmepumpe oder ein E-Auto dazu, passt heute vielleicht eine andere Größe. Rechne beide Fälle im Rechner durch.</li>
<li><b>Du kaufst nur die PV-Anlage jetzt:</b> Dann wird der Speicher später ein Nachrüst-Speicher. Der kostet oft mehr als der Kauf zusammen mit der Anlage. Wie sich das rechnet, steht unter <a href="stromspeicher-nachruesten.html">Stromspeicher nachrüsten</a>.</li>
</ul>

<h2>Was das Modell nicht abbildet</h2>
<p>Ich rechne ohne Zinsen und mit gleichbleibendem Strompreis. Steigt der Strompreis, kostet jedes Jahr Warten mehr. Die Alterung des Speichers ist nicht drin, und der Rechner weiß nicht, wie sich Technik und Garantien in den nächsten Jahren ändern. Die Preise in der Tabelle sind Annahmen zum Durchrechnen, keine Vorhersage.</p>
""",
"faq": [
("Werden Stromspeicher 2027 billiger?", "Das weiß vorher niemand. Im Beispiel lohnt sich ein Jahr Warten nur, wenn der Speicher dann unter rund 432 €/kWh statt 500 €/kWh kostet, also gut 13 % billiger ist."),
("Was kostet es, mit dem Speicher zu warten?", "Die Ersparnis, die der Speicher in der Zeit gebracht hätte. Im Beispiel mit 9 kWp und 4.500 kWh sind das 411 € pro Jahr für einen 6-kWh-Speicher."),
("Soll ich die PV-Anlage jetzt kaufen und den Speicher später?", "Das geht, ist aber oft teurer. Ein nachgerüsteter Speicher kostet meist mehr als einer, der gleich mit der Anlage eingebaut wird. Dazu fehlt dir die Ersparnis der Jahre ohne Speicher."),
],
},
{
"slug": "stromspeicher-rechner-test-echte-daten",
"updated": "2026-12-15",
"kennzahl": {"v": "1–2 Punkte", "t": "trifft der Rechner die Autarkie echter Häuser mit Speicher"},
"related": ["stromspeicher-groesse-berechnen", "ost-west-dach-speicher", "pv-angebot-pruefen"],
"bars": {"title": "Was der 10-kWh-Speicher an meiner Anlage im Jahr spart", "caption": "Netzstrom, den der Speicher ersetzt. Gemessen gegen drei Stände des Rechners.", "unit": "kWh",
         "rows": [["Gemessen", 1860], ["Rechner vorher", 2819, "Wärmepumpe mit Haushaltsspitzen"], ["Nach erster Korrektur", 1146, "Wetter zu wechselhaft"], ["Rechner heute", 1735]], "best": "Rechner heute", "mark": "Gemessen"},
"title": "Wie genau ist ein Stromspeicher-Rechner? Mein Test mit echten Messdaten",
"seo_title": "Stromspeicher-Rechner im Test mit Messdaten",
"h1": "Wie genau ist ein Stromspeicher-Rechner? Mein Test mit echten Messdaten",
"desc": "Ich habe meinen Rechner gegen fünf Jahre Messwerte meiner PV-Anlage und 30 gemessene Häuser geprüft. Ergebnis: auf 1–2 Punkte genau, nach zwei Korrekturen.",
"date": "2026-11-14",
"lead": "Mit Speicher trifft der Speicherklar-Rechner die Autarkie echter Häuser heute auf 1–2 Prozentpunkte. Auf dem Weg dahin habe ich zwei Fehler gefunden, die ich hier offen zeige, mit allen Zahlen.",
"body": """
<h2 id="kurz">Das Ergebnis in Kürze</h2>
<p>Geprüft habe ich den kostenlosen Speicherklar-Rechner mit Rechenstand vom 14.11.2026 an zwei Datenquellen. Die erste sind 30 Einfamilienhäuser aus dem öffentlichen Datensatz WPuQ des Instituts für Solarenergieforschung Hameln (ISFH), mit minutengenau gemessenem Haushaltsstrom und Wärmepumpe im Jahr 2019. Die zweite ist meine eigene Anlage in Krefeld (12,92 kWp Ost-West, 10 kWh Speicher, 5-Minuten-Werte vom 26.10.2025 bis 25.10.2026). Mit Speicher trifft der Rechner die Autarkie der 30 Häuser auf 1–2 Prozentpunkte. Mit Wärmepumpe rechnet er die Autarkie rund 4 Punkte zu hoch, den Zugewinn durch den Speicher trifft er aber: 19 Punkte im Rechner, 20 gemessen. Verschattung, langsam ladende Speicher, Überschussladen eines E-Autos und dynamische Stromtarife bildet er nicht ab.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Prüfung</th><th>Gemessen</th><th>Rechner</th></tr></thead>
<tbody>
<tr class="hl"><td>30 Häuser, 6 kWh je 4.500 kWh: Autarkie</td><td class="num">69 %</td><td class="num">70 %</td></tr>
<tr><td>30 Häuser, 10 kWh je 4.500 kWh: Autarkie</td><td class="num">76 %</td><td class="num">77 %</td></tr>
<tr><td>Dieselben Häuser mit Wärmepumpe, 6 kWh: Autarkie</td><td class="num">39 %</td><td class="num">43 %</td></tr>
<tr><td>Eigene Anlage, nur Speichermodell: Netzbezug an 336 Tagen</td><td class="num">9.493 kWh</td><td class="num">9.716 kWh</td></tr>
<tr><td>Eigene Anlage: Netzstrom, den der Speicher im Jahr ersetzt</td><td class="num">1.860 kWh</td><td class="num">1.735 kWh</td></tr>
<tr><td>Eigene Anlage: Ertrag im Jahr</td><td class="num">9.027–10.334 kWh (2022–2025)</td><td class="num">9.764 kWh</td></tr>
</tbody></table></div>
<p class="note">Quellen: WPuQ, Schlemminger u. a., ISFH 2022, CC BY 4.0, Wetter 2019 von PVGIS-SARAH3 für Hameln; eigene Messwerte aus dem Export meines Speichers. Anlagen der 30 Häuser wie im Standard-Beispiel bemessen, 9 kWp je 4.500 kWh Haushaltsstrom. Gerechnet mit <code>src/sim.js</code>, Stand 14.11.2026. Wie ich zu diesen Zahlen gekommen bin und welche zwei Fehler ich dabei gefunden habe, steht unten.</p>

<h2>Warum ich das geprüft habe</h2>
<p>Jeder Rechner ist ein Modell. Ob er stimmt, sieht man erst, wenn man ihn gegen echte Messwerte hält. Genau das habe ich gemacht, mit meiner eigenen PV-Anlage und mit einem öffentlichen Datensatz von 30 Einfamilienhäusern. Hier steht, wie ich vorgegangen bin, was herauskam und was ich deshalb am Rechner geändert habe.</p>

<h2>Das Setup: meine Anlage</h2>
<ul>
<li><b>PV-Anlage:</b> 34 Module mit je 380 Wp, also 12,92 kWp, auf einem Ost-West-Dach mit 45° Neigung in Krefeld. 14 Module zeigen nach Osten (5,32 kWp), 20 nach Westen (7,60 kWp).</li>
<li><b>Speicher:</b> 10 kWh nutzbar.</li>
<li><b>Verbrauch:</b> ein einziger Zähler für Haushalt, Erdwärmepumpe, Pool mit eigener Wärmepumpe und E-Auto. Das macht rund 19.000 kWh im Jahr, gut viermal so viel wie das Standard-Beispiel im Rechner.</li>
<li><b>Verschattung:</b> Bäume nehmen der Anlage morgens und vor allem abends Licht.</li>
<li><b>Daten:</b> der Export meines Speichers mit 5-Minuten-Werten für Erzeugung, Verbrauch, Netz und Speicher, rund 1.800 Tage seit Oktober 2021.</li>
</ul>
<p>Für den Test habe ich das letzte volle Jahr genommen, den 26.10.2025 bis 25.10.2026. An 336 Tagen sind die Daten lückenlos. Die Energiebilanz geht auf: Erzeugung, Netzbezug und Entladen ergeben genau Verbrauch, Einspeisung und Laden.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Gemessen an 336 Tagen</th><th>Wert</th></tr></thead>
<tbody>
<tr><td>Erzeugung</td><td class="num">9.405 kWh</td></tr>
<tr><td>Verbrauch</td><td class="num">17.610 kWh</td></tr>
<tr><td>Netzbezug</td><td class="num">9.493 kWh</td></tr>
<tr><td>Einspeisung</td><td class="num">1.149 kWh</td></tr>
<tr class="hl"><td>Autarkie</td><td class="num">46,1 %</td></tr>
<tr><td>Eigenverbrauch der Erzeugung</td><td class="num">87,8 %</td></tr>
</tbody></table></div>
<p>Mein Haus ist kein typischer Fall. Gerade deshalb ist es ein guter Test: Wo ein Rechner nur für den Durchschnitt passt, fällt es hier auf.</p>

<h2>Test 1: Rechnet der Speicher richtig?</h2>
<p>Zuerst habe ich nur das Speichermodell geprüft. Dafür bekommt es meine echte Erzeugung und meinen echten Verbrauch in 5-Minuten-Schritten. Es muss dann nur noch entscheiden, wann der Speicher lädt und entlädt.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>336 Tage</th><th>Gemessen</th><th>Rechner</th></tr></thead>
<tbody>
<tr class="hl"><td>Netzbezug</td><td class="num">9.493 kWh</td><td class="num">9.716 kWh</td></tr>
<tr><td>Einspeisung</td><td class="num">1.149 kWh</td><td class="num">1.052 kWh</td></tr>
<tr><td>Autarkie</td><td class="num">46,1 %</td><td class="num">44,8 %</td></tr>
</tbody></table></div>
<p>Der Netzbezug liegt 2,3 % daneben, und zwar in die vorsichtige Richtung. Mein Speicher ist dabei anders gebaut als der im Rechner: Er verliert weniger (94 % statt 88 % Wirkungsgrad je Zyklus), lädt aber langsamer (rund 2,5 statt 5 kW). Beides gleicht sich fast aus. Der Speicher-Teil stimmt also.</p>

<h2>Test 2: Stimmt der Ertrag?</h2>
<p>Für meine Anlage rechnet Speicherklar mit 9.764 kWh im Jahr. Gemessen habe ich in den vier vollen Jahren:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Jahr</th><th>Erzeugung gemessen</th></tr></thead>
<tbody>
<tr><td>2022</td><td class="num">10.334 kWh</td></tr>
<tr><td>2023</td><td class="num">10.034 kWh</td></tr>
<tr><td>2024</td><td class="num">9.027 kWh</td></tr>
<tr><td>2025</td><td class="num">9.993 kWh</td></tr>
</tbody></table></div>
<p>Der Rechner liegt mitten in dieser Spanne. 2024 war ein schwaches Sonnenjahr, der Rechner nimmt ein Mittel aus zehn Jahren. Im Tagesverlauf sieht man die Bäume: Im Juni liefert meine Anlage zwischen 19 und 21 Uhr nur 3,7 % ihres Tagesertrags, der Rechner erwartet 8,1 %. Dafür ist es mittags etwas mehr. Verschattung kennt der Rechner nicht, das steht auch in den Annahmen.</p>

<h2>Test 3: Die ganze Rechnung, und zwei Fehler</h2>
<p>Dann der eigentliche Test: Der Rechner bekommt nur, was du auch eingibst, also Anlage, Speicher und Verbrauch. Profil und Wetter erzeugt er selbst. Die Frage ist, wie viel Netzstrom der Speicher im Jahr ersetzt. Gemessen sind es bei mir 1.860 kWh.</p>
<!--BARS-->
<p><b>Fehler 1, die Wärmepumpe.</b> Der Rechner hat den ganzen Verbrauch mit den kurzen Spitzen eines Haushalts gerechnet: Wasserkocher an, Herd an, dann wieder fast nichts. Im Rechner lagen 62 % aller 5-Minuten-Werte unter dem halben Mittel ihrer Stunde, in meinem Haus sind es 12 %. Wärmepumpe und Pool laufen lange und gleichmäßig. Mein Haus braucht dadurch viel mehr Solarstrom direkt, und der Speicher hat weniger zu tun. Der alte Rechner zeigte 2.819 kWh, also die Hälfte zu viel.</p>
<p>Seit dem 14.11.2026 trägst du die Wärmepumpe im Rechner getrennt ein. Sie läuft dort ohne Spitzen, und wie sie sich auf Monate und Stunden verteilt, habe ich an echten Häusern abgelesen (unten mehr). Das E-Auto behält die Spitzen, weil eine Wallbox mehr Leistung zieht, als ein Speicher abgibt.</p>
<p><b>Fehler 2, das Wetter.</b> Danach lag der Rechner plötzlich zu niedrig, bei 1.146 kWh. Der Grund: Er hat jeden Tag einzeln ausgewürfelt, und im Sommer viel zu wechselhaft. Ich habe die Stundenwerte von PVGIS für alle zehn Regionen des Rechners nachgeprüft, 2014 bis 2023. Die trübsten 5 % der Julitage bringen dort 41 % eines durchschnittlichen Tages. Im Rechner waren es 11 %. Dafür fehlten Wolken mitten am Tag. Bei normalen Haushalten hob sich das zufällig auf, bei meinem großen Verbrauch nicht: An ganz trüben Tagen wird der Speicher nicht voll, an sehr sonnigen Tagen läuft er über.</p>
<p>Jetzt nimmt der Rechner den Wechsel von Sonne und Wolken Stunde für Stunde aus einem echten Jahr (2020), umgerechnet auf die Monatssummen deines Gebiets. Mit jedem der zehn Jahre bleibt die beste Größe im Standard-Beispiel bei 6 kWh, ich habe 2020 genommen, weil es in der Mitte liegt. Ergebnis für mein Haus: 1.735 kWh, gemessen 1.860 kWh.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Mein Haus, 10 kWh</th><th>Autarkie ohne Speicher</th><th>mit Speicher</th></tr></thead>
<tbody>
<tr><td>Gemessen</td><td class="num">35,3 %</td><td class="num">45,0 %</td></tr>
<tr><td>Rechner vorher</td><td class="num">22,4 %</td><td class="num">37,2 %</td></tr>
<tr class="hl"><td>Rechner heute</td><td class="num">33,1 %</td><td class="num">42,1 %</td></tr>
</tbody></table></div>
<p class="note">Gemessen: ein volles Jahr, 29 Lückentage aus dem Vorjahr ergänzt; „ohne Speicher“ gerechnet aus den gemessenen 5-Minuten-Werten. Im Rechner: 4.500 kWh als Haushaltsstrom angenommen, der Rest als gleichmäßiger Verbrauch nach meinen echten Monatswerten. Die Lücke bei der Autarkie kommt vor allem vom Ertrag: Mit dem Wetterjahr rechnet der Rechner etwas weniger, als meine Anlage im Prüfjahr erzeugt hat.</p>

<h2 id="dreissig-haeuser">Gegenprobe an 30 fremden Häusern</h2>
<p>Ein Haus kann Zufall sein. Deshalb habe ich den Rechner zusätzlich an einem öffentlichen Datensatz geprüft. Das Institut für Solarenergieforschung Hameln hat bei rund 40 Einfamilienhäusern Haushaltsstrom und Wärmepumpe getrennt gemessen, minutengenau (Datensatz WPuQ, frei verfügbar). 30 Häuser haben ein lückenloses Jahr 2019. Ich habe ihren echten Verbrauch mit dem echten Wetter 2019 am Ort durchgerechnet und mit dem verglichen, was der Rechner nur aus dem Jahresverbrauch macht. Die Anlagen sind wie im Standard-Beispiel bemessen, 9 kWp je 4.500 kWh Haushaltsstrom.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Autarkie, Speicher je 4.500 kWh</th><th>ohne</th><th>4 kWh</th><th>6 kWh</th><th>8 kWh</th><th>10 kWh</th></tr></thead>
<tbody>
<tr><td>30 Häuser gemessen</td><td class="num">39 %</td><td class="num">61 %</td><td class="num">69 %</td><td class="num">74 %</td><td class="num">76 %</td></tr>
<tr class="hl"><td>Rechner</td><td class="num">35 %</td><td class="num">62 %</td><td class="num">70 %</td><td class="num">75 %</td><td class="num">77 %</td></tr>
<tr><td>dieselben Häuser mit Wärmepumpe</td><td class="num">25 %</td><td class="num">35 %</td><td class="num">39 %</td><td class="num">42 %</td><td class="num">45 %</td></tr>
<tr><td>Rechner mit Wärmepumpe</td><td class="num">30 %</td><td class="num">39 %</td><td class="num">43 %</td><td class="num">46 %</td><td class="num">48 %</td></tr>
</tbody></table></div>
<p>Mit Speicher liegt der Rechner auf 1–2 Punkte genau. Ohne Speicher rechnet er etwas zu wenig Eigenverbrauch, das macht den Speicher eher einen Hauch zu gut. Mit Wärmepumpe liegt die Autarkie rund 4 Punkte zu hoch. Was der Speicher beiträgt, trifft er aber: 19 Punkte im Rechner, 20 Punkte gemessen. Für die Frage nach der Speichergröße zählt genau dieser Zugewinn.</p>

<h2>Was sich für dich ändert</h2>
<p>Für einen Haushalt ohne Wärmepumpe fast nichts. Im Standard-Beispiel (9 kWp Süd, 4.500 kWh, damals mit 7,70 ct Einspeisevergütung) bleibt 6 kWh die beste Größe, die Bilanz nach 15 Jahren liegt bei 2.899 € statt vorher 2.758 €. Alle Artikel habe ich neu gerechnet. Eine Aussage hat sich dabei gedreht: Bei einem Ost-West-Dach rechnen sich jetzt 5 statt 4 kWh. Den Artikel <a href="ost-west-dach-speicher.html">Ost-West-Dach</a> habe ich angepasst.</p>
<p>Mit Wärmepumpe trag ihren Stromverbrauch im Rechner getrennt ein, statt ihn zum Haushalt zu zählen. Sonst rechnet der Speicher sich zu gut.</p>

<h2>Wann der Rechner eher danebenliegt</h2>
<ul>
<li>Deine Anlage ist verschattet, durch Bäume, Gauben oder Nachbarhäuser.</li>
<li>Dein Speicher lädt deutlich langsamer als mit der halben Kapazität pro Stunde. Gib die Leistung im Angebots-Check an, wenn du sie kennst.</li>
<li>Du lädst ein E-Auto gezielt mit Überschuss oder hast einen dynamischen Stromtarif. Beides bildet der Rechner nicht ab.</li>
<li>Du hast viele große Verbraucher, die gleichmäßig laufen, aber keine Heizungs-Wärmepumpen sind, etwa eine Pool-Wärmepumpe im Sommer.</li>
</ul>
<p>Alle Annahmen und der Rechenweg stehen auf der <a href="../methodik.html#eigene-anlage">Methodik-Seite</a>. Der Code liegt offen auf GitHub, jede Änderung ist dort mit Datum nachzulesen.</p>
""",
"faq": [
 ("Wie genau ist der Speicherklar-Rechner?", "Mit Speicher trifft er die Autarkie von 30 gemessenen Einfamilienhäusern auf 1–2 Prozentpunkte. Mit Wärmepumpe liegt die Autarkie rund 4 Punkte zu hoch, den Zugewinn durch den Speicher trifft er."),
 ("Warum weicht meine echte Autarkie vom Rechner ab?", "Die häufigsten Gründe sind Verschattung, ein Speicher mit wenig Ladeleistung, große gleichmäßige Verbraucher wie Wärmepumpe oder Pool und das Wetter des einzelnen Jahres. Der Rechner nimmt ein mittleres Jahr."),
 ("Welche Daten hast du für den Test genutzt?", "Die 5-Minuten-Messwerte meines eigenen Speichers von 2021 bis 2026 und den öffentlichen Datensatz WPuQ des Instituts für Solarenergieforschung Hameln mit Minutenwerten von 30 Häusern aus dem Jahr 2019."),
],
},
{
"slug": "stromsteuer-stromspeicher",
"kennzahl": {"v": "2,32 ct", "t": "pro kWh wird Strom billiger, wenn die Senkung der Stromsteuer voll ankommt"},
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren: ohne Senkung und mit dauerhafter Senkung", "caption": "9 kWp Süd, 35°, 4.500 kWh Verbrauch, Speicher 500 €/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Strom 33 ct ohne Senkung, 30,68 ct mit Senkung aufs EU-Minimum.",
  "series": [{"label": "ohne Senkung (33 ct)", "p": {}}, {"label": "Senkung dauerhaft (30,68 ct)", "p": {"price": 30.68}}]},
"title": "Stromsteuer sinkt 2027: Was heißt das für deinen Stromspeicher?",
"seo_title": "Stromsteuer sinkt 2027: Folgen für Speicher",
"h1": "Stromsteuer sinkt 2027: Was heißt das für deinen Stromspeicher?",
"desc": "Der Bundestag hat beschlossen: Die Stromsteuer sinkt 2027 für alle aufs EU-Minimum. Strom wird 2,32 ct billiger. Die beste Speichergröße bleibt gleich.",
"date": "2026-11-13",
"updated": "2026-12-26",
"lead": "Kurze Antwort: Für deine Planung ändert sich fast nichts. Die beste Speichergröße bleibt gleich. Beschlossen ist die Senkung für 2027. Damit bezahlt sich der Speicher im Beispiel nach 7,4 statt 7,3 Jahren. Bliebe sie dauerhaft, wären es 8,1 Jahre.",
"body": """
<p>Am 13.11. sah es so aus, als käme die Senkung für Haushalte vorerst nicht. So stand es auch hier. Das ist überholt: Am 18.11. haben sich Union und SPD doch geeinigt, am 27.11. hat der Bundestag die Senkung beschlossen. Ich hab neu sortiert, was das für einen Stromspeicher heißt. Beispiel wie immer: 9 kWp auf einem Süddach im Ruhrgebiet, 4.500 kWh Verbrauch im Jahr, Einspeisevergütung 7 ct nach dem EEG 2027 mit höchstens 50 % Einspeisung.</p>

<h2>Was beschlossen ist (Stand 26.12.2026)</h2>
<p>Die Stromsteuer beträgt laut § 3 Stromsteuergesetz 20,50 € je Megawattstunde, also 2,05 ct je kWh. Darauf kommen 19 % Umsatzsteuer. Das EU-Minimum für Haushalte liegt bei 0,1 ct je kWh (Energiesteuerrichtlinie 2003/96/EG).</p>
<p>Der Bundestag hat am 27.11.2026 mit dem Haushaltsbegleitgesetz 2027 beschlossen, die Stromsteuer für alle Verbraucher aufs EU-Minimum zu senken. Sie gilt ab 1. Januar bis 31. Dezember 2027. Eine Fortsetzung danach ist angestrebt, muss aber im Haushalt 2028 finanziert werden (<a href="https://www.bundesregierung.de/breg-de/aktuelles/stromsteuer-spritpreisdeckel-2461514">Bundesregierung</a>, <a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1238868">Bundestag</a>, 27.11.2026).</p>
<p><b>Bundesrat:</b> Er hat das Haushaltsbegleitgesetz am 18.12.2026 gebilligt (<a href="https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html" rel="noopener">Bundesrat</a>). Am 21.12.2026 wurde es im Bundesgesetzblatt verkündet (<a href="https://www.recht.bund.de/bgbl/1/2026/393/VO.html" rel="noopener">BGBl. 2026 I Nr. 393</a>), die Senkung gilt ab 1. Januar 2027. Noch offen ist, ob die Senkung über 2027 hinaus bleibt. Ich aktualisiere den Artikel, wenn sich daran etwas ändert.</p>

<h2>Um wie viel wird Strom billiger?</h2>
<p>Die Senkung von 2,05 auf 0,1 ct macht 1,95 ct netto. Mit der Umsatzsteuer, die darauf wegfällt, sind es 2,32 ct je kWh. Aus 33 ct im Beispiel werden also 30,68 ct, wenn dein Versorger die Senkung voll weitergibt. Dazu soll er laut Bericht der Nachrichtenagentur dts grundsätzlich verpflichtet sein.</p>
<p>Wie viel das im Jahr ausmacht, hängt davon ab, wie viel Strom du noch aus dem Netz kaufst:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Haushalt mit 4.500 kWh</th><th>Strom aus dem Netz</th><th>Ersparnis durch Senkung/Jahr</th></tr></thead>
<tbody>
<tr><td>ohne PV-Anlage</td><td class="num">4.500 kWh</td><td class="num">104 €</td></tr>
<tr><td>9 kWp, ohne Speicher</td><td class="num">2.887 kWh</td><td class="num">67 €</td></tr>
<tr class="hl"><td>9 kWp, 6 kWh Speicher</td><td class="num">1.190 kWh</td><td class="num">28 €</td></tr>
</tbody></table></div>
<p>Mit PV-Anlage und Speicher hast du von der Senkung also am wenigsten. Du kaufst einfach kaum noch Netzstrom.</p>

<h2>Was das für den Speicher heißt</h2>
<p>Ein Speicher spart Geld, weil er Netzstrom ersetzt. Je billiger der Netzstrom, desto weniger ist jede gespeicherte kWh wert. Mit der Senkung verliert der Speicher also etwas. Wie viel, hängt daran, ob sie nur 2027 gilt oder bleibt:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>6-kWh-Speicher</th><th>bezahlt nach</th><th>Bilanz 15 J.</th></tr></thead>
<tbody>
<tr><td>ohne Senkung (33 ct)</td><td class="num">7,3 J.</td><td class="num">+3.165 €</td></tr>
<tr class="hl"><td>Senkung nur 2027, danach 33 ct</td><td class="num">7,4 J.</td><td class="num">+3.126 €</td></tr>
<tr><td>Senkung dauerhaft (30,68 ct)</td><td class="num">8,1 J.</td><td class="num">+2.574 €</td></tr>
</tbody></table></div>
<p>Und so sieht es für alle Größen aus, wenn die Senkung dauerhaft bleibt. In jeder Zelle oben: ohne Senkung. Unten: Senkung dauerhaft.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Ersparnis pro Jahr</th><th>bezahlt nach</th><th>Bilanz 15 J.</th></tr></thead>
<tbody>
<tr><td>4 kWh</td><td class="num">318 €<br>287 €</td><td class="num">6,3 J.<br>7,0 J.</td><td class="num">+2.770 €<br>+2.308 €</td></tr>
<tr class="hl"><td>6 kWh</td><td class="num">411 €<br>372 €</td><td class="num">7,3 J.<br>8,1 J.</td><td class="num">+3.165 €<br>+2.574 €</td></tr>
<tr><td>8 kWh</td><td class="num">463 €<br>419 €</td><td class="num">8,6 J.<br>9,6 J.</td><td class="num">+2.940 €<br>+2.278 €</td></tr>
<tr><td>10 kWh</td><td class="num">491 €<br>444 €</td><td class="num">10,2 J.<br>11,3 J.</td><td class="num">+2.363 €<br>+1.662 €</td></tr>
</tbody></table></div>
<p>Die beste Größe ist in allen Fällen 6 kWh. Der Unterschied liegt bei knapp 40 € Ersparnis im Jahr. Wer gerade eine PV-Anlage plant, muss wegen der Stromsteuer also nicht umplanen. Ein Speicher lohnt sich im Beispiel auch mit Senkung.</p>
<p>Mit E-Auto sieht es ähnlich aus. Lädt es 2.500 kWh im Jahr abends zu Hause, sind mit und ohne Senkung 10 kWh die beste Größe. Der 10-kWh-Speicher bezahlt sich dann in 7,5 Jahren ohne und in 8,3 Jahren mit dauerhafter Senkung.</p>

<h2>Wann du anders rechnen solltest</h2>
<ul>
<li>Dein Versorger senkt den Preis. Dann trag im Rechner deinen neuen Arbeitspreis ein. Ob die Senkung voll weitergegeben wird, ist offen; die Rechnung geht davon aus.</li>
<li>Dein Strompreis liegt deutlich über oder unter 33 ct. Dann zählt dein eigener Preis mehr als die Steuer.</li>
<li>Du hast eine Wärmepumpe. Dann trag ihren Strom im Rechner getrennt ein, sie verschiebt die beste Größe.</li>
<li>Du hast einen dynamischen Tarif. Den bildet der Rechner nicht ab, er rechnet mit festem Strompreis.</li>
</ul>
<p>„Senkung nur 2027“ heißt in der Rechnung: ein Jahr mit 30,68 ct, danach 14 Jahre mit 33 ct. Weitere Preisänderungen rechne ich hier nicht ein. Was ein höherer oder steigender Strompreis ändert, steht unter <a href="strompreis-speicher.html">Lohnt sich ein Speicher mehr, wenn der Strompreis steigt?</a></p>
""",
"faq": [
 ("Wie hoch ist die Stromsteuer für Haushalte?", "Bis Ende 2026 sind es 2,05 ct je kWh laut § 3 Stromsteuergesetz, plus 19 % Umsatzsteuer, also rund 2,44 ct je kWh auf deiner Rechnung. Für 2027 hat der Bundestag 0,1 ct beschlossen, das EU-Minimum."),
 ("Wird die Stromsteuer 2027 gesenkt?", "Ja. Der Bundestag hat am 27.11.2026 beschlossen, sie vom 1. Januar bis 31. Dezember 2027 für alle auf 0,1 ct je kWh zu senken. Der Bundesrat hat das Gesetz am 18.12.2026 gebilligt, verkündet wurde es am 21.12.2026. Ob die Senkung danach bleibt, entscheidet sich mit dem Haushalt 2028."),
 ("Lohnt sich ein Stromspeicher trotzdem?", "Ja. Im Beispiel bezahlt sich ein 6-kWh-Speicher mit der beschlossenen Senkung für 2027 in 7,4 Jahren, ohne Senkung wären es 7,3. Bliebe sie dauerhaft, wären es 8,1 Jahre. Die beste Größe bleibt gleich."),
],
},
{
"slug": "stromspeicher-lohnt-sich-2027",
"related": ["stromspeicher-groesse-berechnen", "dynamischer-stromtarif-speicher", "stromsteuer-stromspeicher"],
"kennzahl": {"v": "+3.165 €", "t": "Gewinn nach 15 Jahren mit 6 kWh, gerechnet mit dem EEG 2027"},
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße", "caption": "9 kWp Süd, 4.500 kWh Verbrauch, Speicher 500 €/kWh, Strom 33 ct/kWh. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "Anlage 2026 (7,7 ct Einspeisung)", "p": {"feed": 7.7, "feedLimit": 0}}, {"label": "Anlage 2027 (7 ct, max. 50 % Einspeisung)", "p": {}}, {"label": "Kabinettsentwurf (keine Vergütung, max. 50 %)", "p": {"feed": 0, "feedLimit": 0.5}}]},
"title": "Lohnt sich ein Stromspeicher 2027?",
"h1": "Lohnt sich ein Stromspeicher 2027?",
"desc": "Meistens ja, wenn er nicht zu groß ist: wann sich ein Stromspeicher rechnet, was das neue EEG ändert und welche Größe am meisten bringt.",
"date": "2026-11-09",
"updated": "2026-12-26",
"lead": "Kurze Antwort: Bei den heutigen Preisen meistens ja, wenn der Speicher nicht zu groß ist. Mit der niedrigeren Vergütung aus dem neuen EEG rechnet er sich sogar etwas schneller als bei einer Anlage, die noch 2026 ans Netz geht.",
"body": """
<p>Ob sich ein Speicher lohnt, hängt an vier Zahlen: was er kostet, was dein Netzstrom kostet, was du für eingespeisten Strom bekommst und wie viel Solarstrom er dir zusätzlich nutzbar macht. Ich habe das für ein typisches Einfamilienhaus durchgerechnet: 9 kWp auf einem Süddach, 4.500 kWh Verbrauch im Jahr.</p>

<h2>Das Ergebnis mit dem EEG 2027</h2>
<p>Gerechnet für eine Anlage, die 2027 ans Netz geht: 7 ct Einspeisevergütung, höchstens 50 % der Leistung ins Netz. Ohne Speicher deckt die Anlage 36 % des Verbrauchs. Mit Speicher steigt das deutlich, aber jede weitere Kilowattstunde Kapazität bringt weniger als die vorherige.</p>
<div class="tablewrap"><table>
<thead><tr><th>Speicher</th><th>Autarkie</th><th>Ersparnis/Jahr</th><th>Amortisation</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr><td>ohne</td><td class="num">36 %</td><td class="num">–</td><td class="num">–</td><td class="num">–</td></tr>
<tr><td>4 kWh</td><td class="num">65 %</td><td class="num">318 €</td><td class="num">6,3 Jahre</td><td class="num">+2.770 €</td></tr>
<tr class="hl"><td>6 kWh</td><td class="num">74 %</td><td class="num">411 €</td><td class="num">7,3 Jahre</td><td class="num">+3.165 €</td></tr>
<tr><td>8 kWh</td><td class="num">78 %</td><td class="num">463 €</td><td class="num">8,6 Jahre</td><td class="num">+2.940 €</td></tr>
<tr><td>10 kWh</td><td class="num">81 %</td><td class="num">491 €</td><td class="num">10,2 Jahre</td><td class="num">+2.363 €</td></tr>
<tr><td>15 kWh</td><td class="num">84 %</td><td class="num">526 €</td><td class="num">14,3 Jahre</td><td class="num">+393 €</td></tr>
</tbody></table></div>
<p>Am meisten bleibt bei 6 kWh übrig. Ein 15-kWh-Speicher macht das Haus kaum unabhängiger als einer mit 8 kWh, kostet aber fast doppelt so viel. Er braucht gut 14 Jahre, bis er seine Kosten wieder reingeholt hat. Übrig bleiben nach 15 Jahren 393 €.</p>

<h2>Was das neue EEG ändert</h2>
<p>Das Bundeskabinett hatte am 29. Juli 2026 einen Entwurf beschlossen, nach dem neue kleine Dachanlagen ab 2027 keine feste Einspeisevergütung mehr bekommen und höchstens die Hälfte ihrer Leistung einspeisen dürfen. So ist es nicht gekommen. Stand 26.12.2026: Der Bundestag hat das neue EEG am 10.12.2026 beschlossen, der Bundesrat hat es am 18.12.2026 passieren lassen. Neue Dachanlagen unter 20 kW bekommen 20 Jahre lang eine feste Vergütung: 7 ct je kWh bei Inbetriebnahme 2027 oder 2028, 6,5 ct im Jahr 2029 und 6 ct im Jahr 2030 (<a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Bis ein Smart Meter mit Steuerbox eingebaut ist, dürfen sie höchstens 50 % ihrer Leistung einspeisen. Am 23.12.2026 wurde es im Bundesgesetzblatt verkündet (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>), es gilt ab 01.01.2027. Noch offen ist die Genehmigung der EU: Erst danach dürfen die neuen Vergütungssätze angewandt werden. Die Tabelle unten zeigt den Entwurf ohne Vergütung als äußersten Fall. Was 7 ct für den Speicher heißen, steht unter <a href="einspeiseverguetung-2027.html">Einspeisevergütung 2027</a>.</p>
<p>Für den Speicher ist eine niedrigere Vergütung eine gute Nachricht. Jede Kilowattstunde, die du selbst nutzt, spart weiter 33 ct. Eine eingespeiste bringt weniger als heute. Und Strom, der wegen der 50-%-Grenze gar nicht ins Netz darf, geht verloren, wenn ihn kein Speicher auffängt. Im Beispielhaus wären das ohne Speicher rund 560 kWh im Jahr.</p>
<div class="tablewrap"><table>
<thead><tr><th>Szenario</th><th>Beste Größe</th><th>Ersparnis/Jahr</th><th>Amortisation</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr><td>Anlage 2026 (7,70 ct)</td><td class="num">6 kWh</td><td class="num">393 €</td><td class="num">7,6 Jahre</td><td class="num">+2.899 €</td></tr>
<tr><td>Anlage 2027 (7 ct, max. 50 %)</td><td class="num">6 kWh</td><td class="num">411 €</td><td class="num">7,3 Jahre</td><td class="num">+3.165 €</td></tr>
<tr><td>Kabinettsentwurf (0 ct, max. 50 %)</td><td class="num">7 kWh</td><td class="num">598 €</td><td class="num">5,9 Jahre</td><td class="num">+5.467 €</td></tr>
</tbody></table></div>

<h2>Was am stärksten zählt: der Speicherpreis</h2>
<p>Die Verbraucherzentrale nennt für 2026 eine Spanne von etwa 300 bis 700 € pro kWh inklusive Einbau. Das macht einen größeren Unterschied als fast alles andere:</p>
<ul>
<li><b>350 €/kWh:</b> beste Größe 7 kWh, bezahlt nach 5,6 Jahren</li>
<li><b>500 €/kWh:</b> beste Größe 6 kWh, bezahlt nach 7,3 Jahren</li>
<li><b>700 €/kWh:</b> beste Größe 5 kWh, bezahlt nach 9,4 Jahren</li>
</ul>
<p>Hol dir deshalb mindestens zwei Angebote und rechne den Preis pro kWh nutzbarer Kapazität aus. Wird der Speicher mit der PV-Anlage zusammen gekauft, ist er meist günstiger als beim Nachrüsten. Wie stark der Strompreis das Ergebnis verschiebt, steht unter <a href="strompreis-speicher.html">Lohnt sich ein Speicher mehr, wenn der Strompreis steigt?</a></p>

<h2>Wann sich ein Speicher eher nicht lohnt</h2>
<ul>
<li>Der Verbrauch ist klein. Bei 3.000 kWh im Jahr rechnen sich nur 4 kWh, ein 8-kWh-Speicher braucht gut 11 Jahre.</li>
<li>Der Angebotspreis liegt deutlich über 700 €/kWh.</li>
<li>Du bist tagsüber zu Hause und verbrauchst den Solarstrom ohnehin direkt.</li>
</ul>

<h2>Und das E-Auto?</h2>
<p>Ein E-Auto mit 2.500 kWh im Jahr verschiebt die Rechnung. Lädt es meist abends, nutzt es den Speicher kräftig: Dann darf er größer sein, bis etwa 10 kWh. Lädt es tagsüber direkt vom Dach, reichen 7 kWh. Bevor du einen großen Speicher fürs Auto kaufst, prüf also, ob es nicht einfach tagsüber laden kann. Alle Zahlen dazu stehen unter <a href="speicher-e-auto.html">Stromspeicher mit E-Auto</a>.</p>
""",
"faq": [
 ("Wie lange hält ein Stromspeicher?", "Hersteller geben meist 10 Jahre Garantie und 6.000 und mehr Ladezyklen an. Ich rechne mit 15 Jahren Nutzung."),
 ("Gibt es eine Förderung für Stromspeicher?", "Einen bundesweiten Zuschuss gibt es 2026 nicht. Auf Speicher mit einer PV-Anlage fällt aber keine Umsatzsteuer an, und manche Länder und Kommunen haben eigene Förderprogramme."),
 ("Wie groß sollte mein Speicher sein?", "Als grobe Regel rechnen sich etwa 1 bis 1,5 kWh Speicher je 1.000 kWh Jahresverbrauch. Genauer geht es mit dem Rechner, weil Ausrichtung, Verbrauch und Preise viel ausmachen."),
],
},
{
"slug": "speichergroesse-4500-kwh",
"related": ["stromspeicher-groesse-berechnen", "speicher-e-auto", "pv-angebot-pruefen"],
"kennzahl": {"v": "5–7 kWh", "t": "rechnen sich bei Süddach am besten"},
"chart": {"kind": "day", "title": "Ein Durchschnittstag mit 6 kWh Speicher", "caption": "9 kWp Süd, 4.500 kWh Verbrauch. Alles unter der schwarzen Linie versorgt das Haus, darüber geht der Überschuss in den Speicher oder ins Netz.",
  "p": {}, "cap": 6, "months": [5, 11]},
"title": "Welche Speichergröße bei 4.500 kWh Verbrauch?",
"seo_title": "Speicher bei 4.500 kWh im Jahr: 6 kWh reichen",
"h1": "Welche Speichergröße bei 4.500 kWh Verbrauch?",
"desc": "Bei 4.500 kWh im Jahr rechnet sich ein Speicher mit 6 kWh am besten: +3.165 € nach 15 Jahren, bezahlt nach 7,3 Jahren. Mit Tabelle für 6 bis 12 kWp.",
"date": "2026-11-09",
"updated": "2026-12-25",
"lead": "Bei 4.500 kWh Jahresverbrauch und einem Süddach rechnet sich meist ein Speicher mit 5 bis 7 kWh nutzbarer Kapazität. Mehr macht dich kaum unabhängiger, nur die Rechnung schlechter.",
"body": """
<p>4.500 kWh im Jahr ist typisch für eine Familie mit zwei Kindern ohne Wärmepumpe und ohne E-Auto. Viele Angebote kommen in diesem Fall mit 10 kWh Speicher oder mehr. Ich habe nachgerechnet, ab welcher Größe sich das nicht mehr lohnt, für eine Anlage, die 2027 ans Netz geht (EEG 2027: 7 ct, höchstens 50 % Einspeisung).</p>

<h2>Die beste Größe je Anlagengröße</h2>
<div class="tablewrap"><table>
<thead><tr><th>PV-Anlage (Süd)</th><th>Beste Speichergröße</th><th>Amortisation</th><th>Autarkie mit Speicher</th><th>Zum Vergleich: 8 kWh</th></tr></thead>
<tbody>
<tr><td>6 kWp</td><td class="num">6 kWh</td><td class="num">7,7 Jahre</td><td class="num">67 %</td><td class="num">9,3 Jahre</td></tr>
<tr class="hl"><td>9 kWp</td><td class="num">6 kWh</td><td class="num">7,3 Jahre</td><td class="num">74 %</td><td class="num">8,6 Jahre</td></tr>
<tr><td>12 kWp</td><td class="num">6 kWh</td><td class="num">7,1 Jahre</td><td class="num">77 %</td><td class="num">8,4 Jahre</td></tr>
</tbody></table></div>
<p>Auffällig: Ob 6, 9 oder 12 kWp, die beste Speichergröße bleibt 6 kWh. Ab 9 kWp ist im Sommer ohnehin mehr Strom da, als das Haus abends und nachts verbraucht. Der Engpass ist der Verbrauch in der Nacht, nicht die Erzeugung.</p>

<h2>Warum ein großer Speicher im Winter nicht hilft</h2>
<p>Mit 8 kWh Speicher deckt das Beispielhaus im Juni seinen Verbrauch fast ganz selbst, im Dezember nur 38 %. Im Dezember erzeugt die Anlage rund 240 kWh, das Haus braucht 450 kWh. Was nicht erzeugt wird, kann auch kein Speicher speichern. Ein größerer Speicher macht nur im Sommer zusätzlichen Überschuss nutzbar, und davon gibt es dann schon genug.</p>

<h2>Die Faustregel</h2>
<p>Rund 1 bis 1,5 kWh Speicher je 1.000 kWh Jahresverbrauch. Bei 4.500 kWh sind das 4,5 bis 7 kWh. Meine Simulation landet genau in diesem Bereich. Wie nah KIs wie ChatGPT an die beste Größe kommen, steht unter <a href="speichergroesse-ki-chatgpt.html">Speichergröße mit ChatGPT berechnen</a>.</p>
<p>Etwas größer darf es sein, wenn</p>
<ul>
<li>ein E-Auto meist abends oder nachts lädt (siehe <a href="speicher-e-auto.html">Stromspeicher mit E-Auto</a>),</li>
<li>du keine Einspeisevergütung bekommst, etwa ab 2027 mit einer Anlage ab 20 kW (im Beispiel dann 7 statt 6 kWh),</li>
<li>du den Speicher deutlich günstiger als 500 €/kWh bekommst.</li>
</ul>
<p>Kleiner reicht, wenn dein Dach nach Osten und Westen zeigt oder du tagsüber viel zu Hause bist.</p>

<h2>Und bei anderem Verbrauch?</h2>
<ul>
<li><b>3.000 kWh:</b> beste Größe 4 kWh (mehr unter <a href="speichergroesse-3000-kwh.html">Speichergröße bei 3.000 kWh</a>)</li>
<li><b>4.500 kWh:</b> beste Größe 6 kWh</li>
<li><b>6.000 kWh:</b> beste Größe 8 kWh (mehr unter <a href="speichergroesse-6000-kwh.html">Speichergröße bei 6.000 kWh</a>)</li>
</ul>
<p>(jeweils 9 kWp Süd)</p>
""",
"faq": [
 ("Brutto oder netto: Welche Speichergröße ist gemeint?", "Ich rechne immer mit der nutzbaren Kapazität. Manche Angebote nennen die Bruttokapazität, die 5 bis 10 % höher liegt. Frag im Zweifel nach."),
 ("Kann ich den Speicher später erweitern?", "Viele Systeme sind modular und lassen sich um weitere Batteriemodule ergänzen. Das ist ein guter Weg, mit 5 bis 6 kWh zu starten und erst bei E-Auto oder Wärmepumpe zu erweitern."),
],
},
{
"slug": "ost-west-dach-speicher",
"kennzahl": {"v": "5 kWh", "t": "reichen bei Ost-West, bei Süd sind es 6"},
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren: Süd gegen Ost-West", "caption": "Je 9 kWp, 35° Neigung, 4.500 kWh Verbrauch, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027).",
  "series": [{"label": "Süd", "p": {}}, {"label": "Ost-West", "p": {"roofs": [{"kwp": 4.5, "tilt": 35, "aspect": -90}, {"kwp": 4.5, "tilt": 35, "aspect": 90}]}}]},
"title": "Ost-West-Dach: Braucht es einen Speicher?",
"h1": "Ost-West-Dach: Braucht es einen Speicher?",
"desc": "Eine Ost-West-Anlage liefert morgens und abends Strom. Deshalb reicht meist ein kleinerer Speicher als bei Süd. Die Zahlen im Vergleich.",
"date": "2026-11-09",
"updated": "2026-12-25",
"lead": "Ja, aber einen kleineren. Bei einer Ost-West-Anlage rechnet sich meist ein Speicher mit etwa 5 kWh, bei einem Süddach mit gleicher Leistung eher 6 kWh.",
"body": """
<p>Ost-West-Dächer gelten oft als zweite Wahl. Für den Eigenverbrauch sind sie aber besser als ihr Ruf: Sie liefern morgens und am späten Nachmittag Strom, also dann, wenn im Haus Kaffeemaschine, Herd und Waschmaschine laufen.</p>

<h2>Süd gegen Ost-West im Vergleich</h2>
<p>Beide Anlagen haben 9 kWp, 35° Neigung, das Haus verbraucht 4.500 kWh, gerechnet mit dem EEG 2027 (7 ct, höchstens 50 % Einspeisung). Bei Ost-West ist die Leistung je zur Hälfte auf beide Dachseiten verteilt.</p>
<div class="tablewrap"><table>
<thead><tr><th></th><th>Süd</th><th>Ost-West</th></tr></thead>
<tbody>
<tr><td>Erzeugung pro Jahr</td><td class="num">9.040 kWh</td><td class="num">7.000 kWh</td></tr>
<tr><td>Solarstrom, der ohne Speicher im Haus bleibt</td><td class="num">18 %</td><td class="num">23 %</td></tr>
<tr><td>Wirtschaftlichste Speichergröße</td><td class="num">6 kWh</td><td class="num">5 kWh</td></tr>
<tr><td>Amortisation dieser Größe</td><td class="num">7,3 Jahre</td><td class="num">7,5 Jahre</td></tr>
<tr><td>Amortisation mit 8 kWh</td><td class="num">8,6 Jahre</td><td class="num">10,5 Jahre</td></tr>
</tbody></table></div>
<p>Ost-West erzeugt bei gleicher Leistung gut ein Fünftel weniger, verteilt den Strom aber gleichmäßiger über den Tag. Mittags bleibt weniger Überschuss übrig, der in einen Speicher gehen könnte. Deshalb lohnt sich ein großer Speicher hier noch weniger als bei Süd.</p>

<h2>Der teure Fehler</h2>
<p>Ein 8-kWh-Speicher an einer Ost-West-Anlage kostet 1.500 € mehr als einer mit 5 kWh, bringt pro Jahr aber nur rund 50 € zusätzlich. Nach 15 Jahren bleiben rund 780 € weniger übrig. Er braucht gut 10 Jahre, bis er sich bezahlt hat. Wenn dir ein Angebot für ein Ost-West-Dach einen großen Speicher vorschlägt, frag nach dem Grund.</p>

<h2>Mehr Fläche statt mehr Speicher</h2>
<p>Ein Ost-West-Dach bietet oft mehr Platz als eine einzelne Südseite. Bei 12 kWp Ost-West ist die beste Speichergröße immer noch 5 kWh, bei einer Amortisation von 7,2 Jahren. Statt mehr Speicher lohnt sich hier eher mehr Modulfläche.</p>

<h2>Mit dem EEG 2027</h2>
<p>Die Zahlen oben rechnen mit den 7 ct, die Bundestag und Bundesrat im Dezember 2026 für neue Anlagen unter 20 kW ab 2027 verabschiedet haben (EU-Genehmigung steht aus). Geht die Anlage noch 2026 ans Netz (7,70 ct), bleibt es bei Ost-West bei 5 kWh, bezahlt nach 7,8 statt 7,5 Jahren. Die 50-%-Grenze trifft Ost-West kaum: Im Beispiel kappt sie nur rund 26 kWh im Jahr, weil die Anlage mittags nie ihre volle Leistung erreicht. Ganz ohne Vergütung wären es weiter 5 kWh, bezahlt nach 5,4 Jahren.</p>
""",
"faq": [
 ("Lohnt sich Ost-West überhaupt?", "Ja. Die Erzeugung ist etwas geringer, aber der Strom kommt zu Zeiten, in denen du ihn brauchst, und die Fläche ist oft größer. Für den Eigenverbrauch ist Ost-West oft eine sehr gute Wahl."),
 ("Brauche ich bei Ost-West zwei Wechselrichter?", "Meist nicht. Moderne Wechselrichter haben zwei getrennte Eingänge, einen für jede Dachseite."),
],
},
{
"slug": "stromspeicher-nachruesten",
"related": ["stromspeicher-groesse-berechnen", "stromspeicher-preis-pro-kwh", "stromspeicher-lohnt-sich-2027"],
"kennzahl": {"v": "unter 8 ct", "t": "Einspeisevergütung: Dann lohnt sich Nachrüsten meist"},
"chart": {"kind": "sweep", "title": "Nachrüsten: Gewinn nach 15 Jahren je Einspeisevergütung", "caption": "7 kWp Süd, 4.500 kWh Verbrauch, Speicher 700 €/kWh (Nachrüsten), Strom 33 ct/kWh.",
  "series": [{"label": "0 ct", "p": {"roofs": [{"kwp": 7, "tilt": 35, "aspect": 0}], "bprice": 700, "feed": 0, "feedLimit": 0}}, {"label": "7,7 ct", "p": {"roofs": [{"kwp": 7, "tilt": 35, "aspect": 0}], "bprice": 700, "feed": 7.7, "feedLimit": 0}}, {"label": "12 ct", "p": {"roofs": [{"kwp": 7, "tilt": 35, "aspect": 0}], "bprice": 700, "feed": 12, "feedLimit": 0}}, {"label": "20 ct", "p": {"roofs": [{"kwp": 7, "tilt": 35, "aspect": 0}], "bprice": 700, "feed": 20, "feedLimit": 0}}]},
"title": "Stromspeicher nachrüsten: Lohnt sich das?",
"h1": "Stromspeicher nachrüsten: Lohnt sich das?",
"desc": "Ob sich ein Speicher für deine bestehende PV-Anlage lohnt, entscheidet vor allem deine Einspeisevergütung. Ab etwa 12 ct wird es knapp, bei 20 ct nie.",
"date": "2026-11-09",
"updated": "2026-12-10",
"lead": "Kurze Antwort: Das hängt vor allem an deiner Einspeisevergütung. Bekommst du unter 8 ct pro kWh, lohnt sich ein kleiner Speicher meist. Bekommst du 20 ct oder mehr, lohnt er sich nicht.",
"body": """
<p>Du hast schon eine PV-Anlage und überlegst, einen Speicher dazuzukaufen? Dann ist die Rechnung anders als bei einer neuen Anlage. Der Speicher spart dir Netzstrom, aber jede Kilowattstunde, die er auffängt, speist du nicht mehr ein. Je mehr du fürs Einspeisen bekommst, desto weniger bleibt übrig.</p>
<p>Mein Beispiel: eine 7-kWp-Anlage auf einem Süddach, 4.500 kWh Verbrauch im Jahr, Strompreis 33 ct. Weil Nachrüsten oft teurer ist als der Kauf zusammen mit der Anlage, rechne ich hier mit 700 €/kWh statt 500 €/kWh.</p>

<h2>Deine Einspeisevergütung entscheidet</h2>
<div class="tablewrap"><table>
<thead><tr><th>Deine Vergütung</th><th>Beste Speichergröße</th><th>Ersparnis/Jahr</th><th>Amortisation</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr class="hl"><td>0 ct (keine Vergütung mehr)</td><td class="num">6 kWh</td><td class="num">542 €</td><td class="num">7,8 Jahre</td><td class="num">+3.929 €</td></tr>
<tr><td>7,7 ct</td><td class="num">5 kWh</td><td class="num">344 €</td><td class="num">10,2 Jahre</td><td class="num">+1.657 €</td></tr>
<tr><td>12 ct</td><td class="num">4 kWh</td><td class="num">221 €</td><td class="num">12,7 Jahre</td><td class="num">+510 €</td></tr>
<tr><td>20 ct</td><td class="num">keine</td><td class="num">–</td><td class="num">–</td><td class="num">jede Größe im Minus</td></tr>
</tbody></table></div>
<p>Bei 20 ct Vergütung bringt selbst ein 5-kWh-Speicher nur rund 100 € im Jahr. Er bräuchte über 30 Jahre, bis er bezahlt ist. Der Grund: Jede gespeicherte Kilowattstunde spart dir 33 ct, kostet dich aber 20 ct Vergütung. Dazu kommen Verluste beim Laden und Entladen. Da bleibt kaum etwas.</p>
<p>Deine Vergütung steht auf der Jahresabrechnung deines Netzbetreibers. Sie hängt davon ab, wann deine Anlage in Betrieb ging.</p>

<h2>Wenn die feste Vergütung ausläuft</h2>
<p>Die EEG-Vergütung gibt es 20 Jahre lang, plus den Rest des Jahres, in dem die Anlage in Betrieb ging. Danach bekommst du für eingespeisten Strom deutlich weniger. Wie viel genau, hängt vom Marktwert und deinem Abnehmer ab. Ich rechne hier den ungünstigsten Fall mit 0 ct.</p>
<p>Dann sieht es ganz anders aus: Der Speicher rechnet sich in knapp 8 Jahren, auch bei 700 €/kWh. Wenn deine Anlage bald aus der Vergütung fällt, ist das der beste Zeitpunkt für einen Speicher. Prüf aber vorher, ob Module und Wechselrichter noch einige Jahre durchhalten.</p>

<h2>Was der Preis ausmacht</h2>
<p>Gleiche Anlage, Vergütung 7,7 ct. Nur der Speicherpreis ändert sich:</p>
<div class="tablewrap"><table>
<thead><tr><th>Preis inkl. Einbau</th><th>Beste Größe</th><th>Amortisation</th><th>Bilanz nach 15 Jahren</th><th>Zum Vergleich: 10 kWh</th></tr></thead>
<tbody>
<tr><td>500 €/kWh</td><td class="num">6 kWh</td><td class="num">7,9 Jahre</td><td class="num">+2.699 €</td><td class="num">11,1 Jahre</td></tr>
<tr class="hl"><td>700 €/kWh</td><td class="num">5 kWh</td><td class="num">10,2 Jahre</td><td class="num">+1.657 €</td><td class="num">15,6 Jahre</td></tr>
<tr><td>900 €/kWh</td><td class="num">4 kWh</td><td class="num">12,3 Jahre</td><td class="num">+807 €</td><td class="num">20,0 Jahre</td></tr>
</tbody></table></div>
<p>Beim Nachrüsten gilt noch mehr als beim Neukauf: lieber klein. Ein 10-kWh-Speicher holt seine Kosten ab 700 €/kWh in 15 Jahren nicht mehr rein.</p>

<h2>Wann sich Nachrüsten eher nicht lohnt</h2>
<ul>
<li>Du bekommst 12 ct oder mehr für eingespeisten Strom und die Vergütung läuft noch viele Jahre.</li>
<li>Deine Anlage speist voll ein. Ein Speicher hilft nur, wenn du den Strom selbst verbrauchst.</li>
<li>Die Anlage ist alt und der Wechselrichter muss bald ohnehin getauscht werden. Dann rechne beides zusammen und hol ein Angebot für das Gesamtpaket.</li>
</ul>

<h2>Was das Modell nicht abbildet</h2>
<p>Viele Nachrüst-Speicher haben einen eigenen Wechselrichter (AC-gekoppelt). Dabei wird der Strom öfter umgewandelt, das kostet etwas Wirkungsgrad. Der Rechner rechnet für alle Speicher mit 88 % je Zyklus. Er weiß auch nicht, wie lange deine Module und dein Wechselrichter noch halten. Das neue EEG, das der Bundestag am 10.12.2026 beschlossen hat, gilt für neue Anlagen ab 2027, nicht für deine bestehende.</p>
""",
"faq": [
 ("Kann ich an jede PV-Anlage einen Speicher nachrüsten?", "Meist ja. Hat dein Wechselrichter keinen Anschluss für einen Speicher, gibt es Speicher mit eigenem Wechselrichter. Die schließt ein Elektriker am Hausnetz an."),
 ("Wo finde ich meine Einspeisevergütung?", "Auf der Jahresabrechnung deines Netzbetreibers. Dort steht der Satz in Cent pro Kilowattstunde. Gib ihn im Rechner unter Einspeisevergütung ein."),
 ("Lohnt sich ein Speicher nach 20 Jahren EEG?", "Oft ja. Ohne feste Vergütung ist jede selbst genutzte Kilowattstunde viel mehr wert als eine eingespeiste. Im Beispiel rechnet sich ein 5-kWh-Speicher dann in gut 7 Jahren, ein 6-kWh-Speicher in knapp 8."),
],
},
{
"slug": "pv-angebot-pruefen",
"cta": "pro",
"kennzahl": {"v": "6 statt 10 kWh", "t": "Speichergröße, die im Beispiel am meisten bringt"},
"bars": {"title": "Bilanz nach 15 Jahren je Speichergröße", "caption": "Angebot: 10 kWh für 6.500 €. Am meisten bleibt bei 6 kWh übrig.",
         "rows": [["4 kWh", 1068], ["5 kWh", 1349], ["6 kWh", 1485], ["7 kWh", 1462], ["8 kWh", 1350], ["10 kWh", 863, "Angebot"]], "best": "6 kWh", "mark": "10 kWh"},
"title": "PV-Angebot prüfen: Ist der Speicher zu groß?",
"h1": "PV-Angebot prüfen: Ist der Speicher zu groß?",
"desc": "Im Beispiel bringt ein 6-kWh-Speicher in 15 Jahren rund 620 € mehr als die angebotenen 10 kWh. So prüfst du dein PV-Angebot, bevor du unterschreibst.",
"date": "2026-11-10",
"updated": "2026-12-25",
"lead": "Oft ja. In meinem Beispielhaushalt mit 4.500 kWh Verbrauch steht ein 10-kWh-Speicher im Angebot, am meisten bringt aber einer mit 6 kWh. Der kleinere spart pro Jahr etwas weniger, kostet dafür deutlich weniger.",
"body": """
<p>Mein Beispiel: 9 kWp auf einem Süddach mit 35° Neigung im Ruhrgebiet, 4.500 kWh Verbrauch im Jahr, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027, die Anlage geht 2027 ans Netz). Im Angebot steht ein Speicher mit 10 kWh nutzbarer Kapazität und 5 kW Leistung. Der Aufpreis für den Speicher beträgt 6.500 €, also 650 €/kWh.</p>

<h2>Warum Angebote oft größer ausfallen</h2>
<p>Ein größerer Speicher fängt im Sommer mehr Strom ab. Das sieht im Prospekt gut aus. Im Winter wird er aber selten voll, weil die Anlage dann kaum Überschuss hat. Jede zusätzliche Kilowattstunde Speicher bringt deshalb weniger als die vorherige. Ab einer bestimmten Größe kostet sie mehr, als sie über die Jahre spart.</p>
<p>Das ist kein Vorwurf an den Installateur. Viele Systeme gibt es nur in festen Stufen, und manche Haushalte planen später ein E-Auto. Du solltest nur wissen, welche Größe für deinen Verbrauch reicht.</p>

<h2>Beispielrechnung: 10 kWh im Angebot</h2>
<!--BARS-->
<div class="tablewrap"><table>
<thead><tr><th>Speicher</th><th>Ersparnis/Jahr</th><th>Kosten</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr><td>4 kWh</td><td class="num">323 €</td><td class="num">3.770 €</td><td class="num">+1.068 €</td></tr>
<tr><td>5 kWh</td><td class="num">372 €</td><td class="num">4.225 €</td><td class="num">+1.349 €</td></tr>
<tr class="hl"><td>6 kWh</td><td class="num">411 €</td><td class="num">4.680 €</td><td class="num">+1.485 €</td></tr>
<tr><td>7 kWh</td><td class="num">440 €</td><td class="num">5.135 €</td><td class="num">+1.462 €</td></tr>
<tr><td>8 kWh</td><td class="num">463 €</td><td class="num">5.590 €</td><td class="num">+1.350 €</td></tr>
<tr><td>10 kWh (Angebot)</td><td class="num">491 €</td><td class="num">6.500 €</td><td class="num">+863 €</td></tr>
</tbody></table></div>
<p>Die Kosten der kleineren Speicher habe ich aus dem Angebot heruntergerechnet. Dabei gilt: Rund 30 % des Preises sinken nicht mit der Größe, etwa Wechselrichter, Montage und Anschluss.</p>
<p>Der 10-kWh-Speicher spart nur 80 € pro Jahr mehr als der mit 6 kWh. Dafür kostet er 1.820 € mehr. Über 15 Jahre bleiben beim kleineren Speicher rund 620 € mehr übrig. Zwischen 5 und 7 kWh liegt die Bilanz eng beieinander. Diese Spanne passt zum Beispielhaushalt.</p>

<h2>Diese Angaben brauchst du aus dem Angebot</h2>
<ul>
<li><b>Nutzbare Kapazität</b>, nicht brutto. Brutto ist die Gesamtkapazität, nutzbar etwas weniger. Steht nur eine Zahl da, frag nach.</li>
<li><b>Aufpreis für den Speicher.</b> Steht oft als eigene Position. Fehlt er, frag nach dem Preis derselben Anlage ohne Speicher.</li>
<li><b>Lade- und Entladeleistung</b> in kW.</li>
<li><b>Dein Jahresverbrauch</b> von der letzten Stromrechnung, dazu E-Auto oder Wärmepumpe, wenn sie geplant sind.</li>
</ul>
<p>Mit diesen Werten ordnet der <a href="../pro/" data-umami-event="artikel-zu-pro" data-umami-event-artikel="pv-angebot-pruefen">Angebots-Check</a> dein Angebot kostenlos ein.</p>

<h2>Wann ein großer Speicher doch passt</h2>
<p>Mit einem E-Auto, das meist abends lädt, sieht es anders aus. Kommen im Beispiel 2.500 kWh fürs Auto dazu, passt das 10-kWh-Angebot. Lädt das Auto meist tagsüber direkt aus der Anlage, braucht es weniger Speicher.</p>
<p>Ein höherer Strompreis oder ein günstigerer Speicherpreis verschieben die passende Größe ebenfalls nach oben.</p>

<h2>Was du den Installateur fragen kannst</h2>
<ul>
<li>Gibt es dasselbe System mit 5 oder 6 kWh, und was kostet es dann?</li>
<li>Ist der Speicher modular, und was kostet später ein weiteres Modul?</li>
<li>Welche Garantie gibt es auf die Restkapazität?</li>
<li>Ist Notstrom oder Ersatzstrom enthalten, und was kostet er extra?</li>
</ul>

<h2>Was das Modell nicht abbildet</h2>
<p>Die Rechnung kennt keine Verschattung, keine Alterung des Speichers und keinen Notstrom. Eine Wärmepumpe trägst du im kostenlosen Rechner und im Angebots-Check getrennt ein. Wie genau der Rechner ist, habe ich an 30 gemessenen Häusern geprüft: mit Speicher auf 1–2 Prozentpunkte bei der Autarkie (<a href="stromspeicher-rechner-test-echte-daten.html#kurz">Test mit echten Messdaten</a>).</p>
""",
"faq": [
 ("Wie groß sollte ein Speicher bei 4.500 kWh sein?", "Im Beispiel mit 9 kWp lohnen sich 5 bis 7 kWh am meisten. Mit E-Auto oder anderer Dachausrichtung kann es anders aussehen."),
 ("Ist ein zu großer Speicher schlimm?", "Er schadet nicht, kostet aber mehr, als er zusätzlich spart. Im Beispiel bleiben mit 10 statt 6 kWh rund 620 € weniger übrig."),
 ("Woran erkenne ich, ob das Angebot brutto oder nutzbar angibt?", "Am Datenblatt des Speichers. Dort stehen beide Werte. Im Angebot fehlt die Angabe oft."),
],
},
{
"slug": "stromspeicher-groesse-berechnen",
"related": ["strompreis-speicher", "speichergroesse-ki-chatgpt", "speichergroesse-6000-kwh"],
"kennzahl": {"v": "1 kWh", "t": "Speicher je 1.000 kWh Jahresverbrauch trifft meist die beste Größe"},
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße und Verbrauch", "caption": "9 kWp Süd, 35°, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "3.000 kWh Verbrauch", "p": {"cons": 3000}}, {"label": "4.500 kWh", "p": {}}, {"label": "6.000 kWh", "p": {"cons": 6000}}]},
"title": "Stromspeicher-Größe berechnen: Wie viel kWh brauche ich?",
"seo_title": "PV-Speicher-Größe berechnen: Wie viel kWh?",
"h1": "Stromspeicher-Größe berechnen: Wie viel kWh brauche ich?",
"desc": "PV-Speicher-Größe berechnen: rund 1 kWh je 1.000 kWh Verbrauch. Bei 10 kWp und 4.500 kWh sind es 6 kWh. Tabellen für 3.000 bis 6.000 kWh und Rechner.",
"date": "2026-11-12",
"updated": "2026-12-25",
"lead": "Rechne mit deinem Verbrauch, nicht mit der Anlagengröße. Rund 1 kWh nutzbarer Speicher je 1.000 kWh Jahresverbrauch liegt fast immer nah an der wirtschaftlichsten Größe. Die oft genannte Regel „1 kWh je kWp“ führt bei großen Anlagen zu Speichern, die sich kaum noch rechnen.",
"body": """
<p>Ob du Stromspeicher, Batteriespeicher, PV-Speicher oder Solarspeicher liest: Gemeint ist dasselbe, eine Batterie im Haus, die Solarstrom vom Mittag für den Abend aufhebt. Für ihre Größe kursieren drei Faustformeln. Ich habe alle drei gegen eine Jahressimulation in 5-Minuten-Schritten gerechnet.</p>

<h2>So berechnest du die Größe in drei Schritten</h2>
<ol>
<li><b>Jahresverbrauch nehmen:</b> Er steht auf deiner Stromrechnung. Ein E-Auto oder eine Wärmepumpe zählst du getrennt, siehe unten.</li>
<li><b>Durch 1.000 teilen:</b> Das Ergebnis ist die nutzbare Speichergröße in kWh als Startwert. Bei 4.500 kWh also rund 5 kWh.</li>
<li><b>Im Rechner prüfen:</b> Trag Verbrauch, Dach und Speicherpreis in den <a href="../#rechner">kostenlosen Rechner</a> ein. Er rechnet jede Größe von 1 bis 15 kWh ein ganzes Jahr lang durch und zeigt die wirtschaftlichste. Im Beispiel landet er bei 6 kWh.</li>
</ol>
<p>Die Dimensionierung eines Batteriespeichers ist damit kein Hexenwerk. Wichtig ist nur, dass du vom Verbrauch ausgehst und nicht von der Anlagengröße. Warum, zeigen die Zahlen unten.</p>

<h2>Drei Faustformeln im Test</h2>
<ul>
<li><b>1 kWh je 1.000 kWh Jahresverbrauch</b></li>
<li><b>1,5 kWh je 1.000 kWh Jahresverbrauch</b></li>
<li><b>1 kWh je kWp Anlagenleistung</b></li>
</ul>
<p>Für den typischen Haushalt mit 4.500 kWh und 9 kWp Süd ergibt sich:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Regel</th><th>Speichergröße</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr class="hl"><td>Simulation (beste Größe)</td><td class="num">6 kWh</td><td class="num">+3.165 €</td></tr>
<tr><td>1 kWh je 1.000 kWh</td><td class="num">5 kWh</td><td class="num">+3.074 €</td></tr>
<tr><td>1,5 kWh je 1.000 kWh</td><td class="num">7 kWh</td><td class="num">+3.097 €</td></tr>
<tr><td>1 kWh je kWp</td><td class="num">9 kWh</td><td class="num">+2.688 €</td></tr>
</tbody></table></div>
<p>Die beiden Verbrauchs-Regeln liegen nur rund 70 bis 90 € neben dem besten Wert. Die kWp-Regel verschenkt schon hier rund 480 €.</p>

<h2>Wo die kWp-Regel richtig teuer wird</h2>
<p>Je größer die Anlage im Verhältnis zum Verbrauch, desto weiter liegt „1 kWh je kWp“ daneben. Die Tabelle zeigt die Bilanz nach 15 Jahren für neun Kombinationen:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Verbrauch, Anlage</th><th>Beste Größe</th><th>Regel 1 kWh je 1.000 kWh</th><th>Regel 1 kWh je kWp</th></tr></thead>
<tbody>
<tr><td>3.000 kWh<br>6 kWp</td><td class="num">4 kWh<br>+1.898 €</td><td class="num">3 kWh<br>+1.729 €</td><td class="num">6 kWh<br>+1.607 €</td></tr>
<tr><td>3.000 kWh<br>9 kWp</td><td class="num">4 kWh<br>+2.045 €</td><td class="num">3 kWh<br>+1.849 €</td><td class="num">9 kWh<br>+767 €</td></tr>
<tr><td>3.000 kWh<br>12 kWp</td><td class="num">5 kWh<br>+2.114 €</td><td class="num">3 kWh<br>+1.856 €</td><td class="num">12 kWh<br>−404 €</td></tr>
<tr><td>4.500 kWh<br>6 kWp</td><td class="num">6 kWh<br>+2.819 €</td><td class="num">5 kWh<br>+2.775 €</td><td class="num">6 kWh<br>+2.819 €</td></tr>
<tr class="hl"><td>4.500 kWh<br>9 kWp</td><td class="num">6 kWh<br>+3.165 €</td><td class="num">5 kWh<br>+3.074 €</td><td class="num">9 kWh<br>+2.688 €</td></tr>
<tr><td>4.500 kWh<br>12 kWp</td><td class="num">6 kWh<br>+3.315 €</td><td class="num">5 kWh<br>+3.204 €</td><td class="num">12 kWh<br>+1.860 €</td></tr>
<tr><td>6.000 kWh<br>6 kWp</td><td class="num">7 kWh<br>+3.514 €</td><td class="num">6 kWh<br>+3.415 €</td><td class="num">6 kWh<br>+3.415 €</td></tr>
<tr><td>6.000 kWh<br>9 kWp</td><td class="num">8 kWh<br>+4.133 €</td><td class="num">6 kWh<br>+3.935 €</td><td class="num">9 kWh<br>+4.043 €</td></tr>
<tr><td>6.000 kWh<br>12 kWp</td><td class="num">8 kWh<br>+4.430 €</td><td class="num">6 kWh<br>+4.163 €</td><td class="num">12 kWh<br>+3.692 €</td></tr>
</tbody></table></div>
<p>Die Verbrauchs-Regel liegt höchstens rund 270 € neben dem besten Wert. Die kWp-Regel kostet bei 4.500 kWh und 12 kWp rund 1.460 €. Bei 3.000 kWh und 12 kWp holt der 12-kWh-Speicher seine Kosten in 15 Jahren gar nicht rein.</p>

<h2>Wie groß sollte der Speicher bei 10 kWp sein?</h2>
<p>Diese Frage kommt oft, weil viele Angebote rund 10 kWp haben. Die Antwort hängt am Verbrauch. Gerechnet mit 10 kWp Süd, 35°, sonst wie im Beispiel unten:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Verbrauch</th><th>Beste Größe</th><th>Bilanz nach 15 Jahren</th><th>Autarkie ohne → mit</th></tr></thead>
<tbody>
<tr><td>3.000 kWh</td><td class="num">4 kWh</td><td class="num">+2.071 €<br>bezahlt nach 7,4 J.</td><td class="num">40 → 79 %</td></tr>
<tr><td>4.000 kWh</td><td class="num">6 kWh</td><td class="num">+2.846 €<br>bezahlt nach 7,7 J.</td><td class="num">38 → 78 %</td></tr>
<tr class="hl"><td>4.500 kWh</td><td class="num">6 kWh</td><td class="num">+3.235 €<br>bezahlt nach 7,2 J.</td><td class="num">37 → 75 %</td></tr>
<tr><td>5.000 kWh</td><td class="num">7 kWh</td><td class="num">+3.580 €<br>bezahlt nach 7,4 J.</td><td class="num">36 → 75 %</td></tr>
<tr><td>6.000 kWh</td><td class="num">8 kWh</td><td class="num">+4.248 €<br>bezahlt nach 7,3 J.</td><td class="num">34 → 71 %</td></tr>
</tbody></table></div>
<p>Ein 10-kWh-Speicher nach der kWp-Regel bringt bei 4.500 kWh nach 15 Jahren +2.469 €, also rund 770 € weniger als 6 kWh. Bei 3.000 kWh bleiben mit 10 kWh nur noch +410 €. Wie es bei kleinem Verbrauch mit Ost-West oder anderem Speicherpreis aussieht, steht unter <a href="speichergroesse-3000-kwh.html">Speichergröße bei 3.000 kWh</a>.</p>

<h2>Warum die Anlagengröße kaum zählt</h2>
<p>Ein Speicher lohnt sich nur mit dem Strom, den du abends und nachts verbrauchst. Der hängt an deinem Haushalt, nicht am Dach. Im Sommer liefert schon eine mittelgroße Anlage mehr, als das Haus abends und nachts braucht. Eine größere Anlage füllt den Speicher nur früher am Tag, und im Winter reicht der Strom vom Dach trotzdem nicht. Bei 4.500 kWh Verbrauch ist die beste Größe deshalb mit 9 kWp und mit 12 kWp dieselbe: 6 kWh.</p>

<h2>Warum größer trotzdem verlockend aussieht</h2>
<p>Mit 10 statt 6 kWh steigt die Autarkie im Beispiel von 74 auf 81 %. Das klingt nach viel. In Euro sind es 80 € Ersparnis mehr pro Jahr, dafür kostet der Speicher 2.000 € mehr. Nach 15 Jahren bleiben mit 10 kWh rund 800 € weniger übrig als mit 6 kWh. Wer ein Angebot mit großem Speicher hat, findet die Rechnung dazu unter <a href="pv-angebot-pruefen.html">PV-Angebot prüfen</a>.</p>

<h2>Wann die Faustformel nicht passt</h2>
<ul>
<li><b>E-Auto, das abends lädt:</b> Mit 2.500 kWh fürs Auto zusätzlich lohnen sich im Beispiel 10 kWh. Lädt das Auto meist tagsüber, sind es 7 kWh.</li>
<li><b>Ost-West-Dach:</b> Die Anlage liefert morgens und abends selbst Strom, im Beispiel reichen 5 kWh. Mehr dazu im Artikel <a href="ost-west-dach-speicher.html">Ost-West-Dach</a>.</li>
<li><b>Speicherpreis:</b> Bei 400 €/kWh lohnen sich 7 kWh, bei 700 €/kWh nur 5 kWh.</li>
<li><b>Wärmepumpe:</b> Ihr Verbrauch fällt vor allem im Winter an, wenn die Anlage wenig liefert. Mit 3.500 kWh Wärmepumpe zusätzlich lohnen sich im Beispiel 7 kWh statt 6, es bleibt aber weniger übrig: 2.804 € statt 3.165 €. Trag sie im Rechner getrennt ein, statt sie in die Faustformel zu rechnen.</li>
</ul>
<p>Was der kostenlose Rechner außerdem nicht abbildet: Notstrom, Verschattung und Alterung des Speichers. Dynamische Stromtarife und Modul 3 rechnet <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. An 30 gemessenen Häusern trifft er die Autarkie mit Speicher auf 1–2 Prozentpunkte, nachzulesen im <a href="stromspeicher-rechner-test-echte-daten.html#kurz">Test mit echten Messdaten</a>.</p>
""",
"faq": [
 ("Wie viel kWh Speicher brauche ich bei 10 kWp?", "Das hängt vom Verbrauch ab, nicht von den 10 kWp. Mit 10 kWp Süd: 4 kWh bei 3.000 kWh, 6 kWh bei 4.500 kWh und 8 kWh bei 6.000 kWh Jahresverbrauch."),
 ("Gibt es einen Rechner für die Speichergröße?", "Ja. Der kostenlose Speicherklar-Rechner auf der Startseite rechnet mit deinem Verbrauch, deinem Dach und deinem Speicherpreis jede Größe von 1 bis 15 kWh durch und zeigt die wirtschaftlichste. Ohne Anmeldung."),
 ("Gilt die Faustformel für brutto oder nutzbare Kapazität?", "Für die nutzbare Kapazität. Die Bruttokapazität im Datenblatt liegt meist etwas höher. Steht im Angebot nur eine Zahl, frag nach."),
 ("Ist ein etwas zu großer Speicher schlimm?", "Im Standard-Beispiel (4.500 kWh, 9 kWp) kostet 1 kWh mehr oder weniger rund 70 bis 90 €. Teuer wird es erst, wenn der Speicher deutlich größer ist, als der Verbrauch am Abend und in der Nacht hergibt."),
],
},
{
"slug": "stromspeicher-preis-pro-kwh",
"cta": "pro",
"kennzahl": {"v": "rund 740 €", "t": "je kWh: ab da bringt ein 10-kWh-Speicher im Beispiel nach 15 Jahren nichts mehr"},
"related": ["pv-angebot-pruefen", "stromspeicher-groesse-berechnen", "stromspeicher-lohnt-sich-2027"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße und Speicherpreis", "caption": "9 kWp Süd, 35°, 4.500 kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "400 €/kWh", "p": {"bprice": 400}}, {"label": "500 €/kWh", "p": {}}, {"label": "700 €/kWh", "p": {"bprice": 700}}]},
"title": "Was darf ein Stromspeicher pro kWh kosten?",
"h1": "Was darf ein Stromspeicher pro kWh kosten?",
"desc": "Im Beispiel bringt ein 10-kWh-Speicher ab rund 740 € je kWh nach 15 Jahren nichts mehr. Je teurer der Speicher, desto kleiner sollte er sein.",
"date": "2026-11-16",
"updated": "2026-12-25",
"lead": "Das hängt an der Größe. Im Beispielhaushalt mit 4.500 kWh macht sich ein 6-kWh-Speicher bis rund 1.030 € je kWh gerade noch bezahlt, ein 10-kWh-Speicher nur bis rund 740 €. Je teurer die Kilowattstunde Speicher, desto kleiner ist die Größe, bei der am meisten übrig bleibt.",
"body": """
<p>Mein Beispiel: 9 kWp auf einem Süddach mit 35° Neigung im Ruhrgebiet, 4.500 kWh Verbrauch im Jahr, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027), 15 Jahre Lebensdauer. Ich hab's mit dem Speicherklar-Rechner durchgerechnet und nur den Speicherpreis verändert. Gemeint ist immer der Preis je kWh <b>nutzbarer</b> Kapazität, inklusive Einbau.</p>

<h2>Speicherpreis und beste Größe</h2>
<p>Was ein Stromspeicher einer bestimmten Größe im Jahr spart, hängt nicht von seinem Preis ab. Das gilt für jeden Batteriespeicher, PV-Speicher oder Solarspeicher. Der Preis entscheidet nur, bei welcher Größe nach 15 Jahren am meisten übrig bleibt:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Preis je kWh</th><th>Beste Größe</th><th>Bezahlt nach</th><th>Bilanz nach 15 Jahren</th></tr></thead>
<tbody>
<tr><td>300 €</td><td class="num">8 kWh</td><td class="num">5,2 Jahren</td><td class="num">+4.540 €</td></tr>
<tr><td>400 €</td><td class="num">7 kWh</td><td class="num">6,4 Jahren</td><td class="num">+3.797 €</td></tr>
<tr class="hl"><td>500 €</td><td class="num">6 kWh</td><td class="num">7,3 Jahren</td><td class="num">+3.165 €</td></tr>
<tr><td>600 €</td><td class="num">5 kWh</td><td class="num">8,1 Jahren</td><td class="num">+2.574 €</td></tr>
<tr><td>700 €</td><td class="num">5 kWh</td><td class="num">9,4 Jahren</td><td class="num">+2.074 €</td></tr>
<tr><td>800 €</td><td class="num">5 kWh</td><td class="num">10,8 Jahren</td><td class="num">+1.574 €</td></tr>
<tr><td>1.000 €</td><td class="num">4 kWh</td><td class="num">12,6 Jahren</td><td class="num">+770 €</td></tr>
</tbody></table></div>
<p>Ein teurer Speicher ist also nicht gleich ein Fehlkauf. Du solltest dann nur kleiner kaufen. Bei 700 € je kWh bringen 5 kWh nach 15 Jahren noch rund 2.070 €, ein 10-kWh-Speicher zum selben Preis kommt nur auf +363 €.</p>

<h2>Bis zu welchem Preis rechnet sich welche Größe?</h2>
<p>Jede Größe hat einen Höchstpreis. Darüber holt der Speicher seine Kosten in 15 Jahren nicht mehr herein. Ohne Zinsen, mit gleichbleibendem Strompreis:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Ersparnis pro Jahr</th><th>Höchstpreis je kWh</th></tr></thead>
<tbody>
<tr><td>4 kWh</td><td class="num">318 €</td><td class="num">1.193 €</td></tr>
<tr><td>5 kWh</td><td class="num">372 €</td><td class="num">1.115 €</td></tr>
<tr class="hl"><td>6 kWh</td><td class="num">411 €</td><td class="num">1.027 €</td></tr>
<tr><td>7 kWh</td><td class="num">440 €</td><td class="num">942 €</td></tr>
<tr><td>8 kWh</td><td class="num">463 €</td><td class="num">868 €</td></tr>
<tr><td>10 kWh</td><td class="num">491 €</td><td class="num">736 €</td></tr>
<tr><td>12 kWh</td><td class="num">508 €</td><td class="num">636 €</td></tr>
</tbody></table></div>
<p>Der Höchstpreis heißt: Bilanz genau null nach 15 Jahren. Willst du am Ende etwas übrig haben, musst du deutlich darunter bleiben. Für einen 10-kWh-Speicher liegt die Grenze bei rund 740 €, für 12 kWh schon bei rund 640 €.</p>
<p>Warum große Speicher so schnell an die Grenze kommen, siehst du an den Zyklen. Jede zusätzliche kWh wird seltener voll. Der 6-kWh-Speicher macht im Beispiel rund 283 volle Zyklen im Jahr, der mit 10 kWh nur rund 201. Eine Kilowattstunde aus dem Speicher ist dabei rund 24 ct wert, nicht 33 ct. Ohne Speicher hättest du den Strom für 7 ct eingespeist (oder wegen der 50-%-Grenze gar nicht), und ein Teil geht beim Laden und Entladen verloren.</p>

<h2>Wenn der Speicher nur 10 Jahre hält</h2>
<p>Die Verbraucherzentrale Rheinland-Pfalz nennt für Batteriespeicher eine Lebensdauer zwischen 10 und 15 Jahren (<a href="https://verbraucherzentrale-rlp.de/node/92408" rel="noopener">Faktencheck „Die richtige Speichergröße“</a>, Stand 01/2024). Mit 10 statt 15 Jahren sieht die Rechnung so aus:</p>
<ul>
<li>Bei 500 € je kWh lohnen sich 5 kWh am meisten, mit +1.216 €. Der 10-kWh-Speicher landet bei −91 €.</li>
<li>Bei 700 € je kWh bleiben mit 6 kWh −90 €. Am meisten bringen dann 3 kWh, mit +390 €.</li>
</ul>
<p>Wie lange dein Speicher hält, weiß vorher keiner. Ich auch nicht. Die Garantie im Datenblatt gibt einen Anhaltspunkt. Je kürzer du rechnest, desto stärker zählt ein niedriger Preis je kWh.</p>

<h2>So rechnest du den Preis je kWh aus deinem Angebot</h2>
<p>Teile den Aufpreis für den Speicher durch die nutzbare Kapazität. Ein Beispiel: 6.500 € für 10 kWh nutzbar sind 650 € je kWh. Mehr braucht's dafür nicht. Steht der Speicher nicht als eigene Position im Angebot, frag nach dem Preis derselben Anlage ohne Speicher.</p>
<p>Kleine Speicher sind je kWh meist teurer, weil Wechselrichter, Montage und Anschluss nicht mit der Größe sinken. Der kostenlose Rechner nimmt einen festen Preis je kWh an. Für ein echtes Angebot ordnet der <a href="../pro/" data-umami-event="artikel-zu-pro" data-umami-event-artikel="stromspeicher-preis-pro-kwh">Angebots-Check</a> den Preis je kWh kostenlos ein, als Ampel: grün, gelb oder rot. Dazu bewertet er die Speichergröße, die Größe der PV-Anlage und deren Preis je kWp. Der Bericht von Speicherklar Pro zeigt dann, welche PV-Anlage und welcher Speicher am besten zusammenpassen. Wie das an einem Angebot mit 10 kWh aussieht, steht unter <a href="pv-angebot-pruefen.html">PV-Angebot prüfen</a>.</p>

<h2>Wann sich ein Speicher eher nicht rechnet</h2>
<ul>
<li><b>Großer Speicher zum hohen Preis:</b> Im Beispiel bringen 10 kWh ab rund 740 € je kWh nach 15 Jahren nichts mehr, 12 kWh schon ab rund 640 €.</li>
<li><b>Sehr hoher Preis je kWh:</b> Bei 1.000 € je kWh bleiben selbst mit der besten Größe (4 kWh) nach 15 Jahren nur rund 770 €.</li>
<li><b>Kurze Lebensdauer:</b> Hält der Speicher nur 10 Jahre, rutscht ein 6-kWh-Speicher bei 700 € je kWh ins Minus.</li>
<li><b>Kleiner Verbrauch:</b> Bei 3.000 statt 4.500 kWh im Jahr sinkt der Höchstpreis für 6 kWh von rund 1.030 € auf rund 800 € je kWh, für 10 kWh auf rund 540 €.</li>
</ul>
<p>Was das Modell nicht abbildet: Alterung des Speichers, Notstrom, Verschattung, Zinsen und steigende Strompreise. Dynamische Stromtarife und Modul 3 rechnet <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Eine Wärmepumpe trägst du im Rechner getrennt ein. Mit Wärmepumpe rechnet er die Autarkie rund 4 Punkte zu hoch, den Zugewinn durch den Speicher trifft er.</p>
""",
"faq": [
 ("Ab welchem Preis pro kWh lohnt sich ein Stromspeicher nicht mehr?", "Das hängt von der Größe ab. Im Beispiel mit 4.500 kWh und 9 kWp kommt ein 6-kWh-Speicher bis rund 1.030 € je kWh in 15 Jahren auf null, ein 10-kWh-Speicher nur bis rund 740 €. Ohne Zinsen und Alterung."),
 ("Lohnt sich ein größerer Speicher, wenn er je kWh günstiger ist?", "Nur bei deutlichem Preisunterschied. Im Beispiel bringen 6 kWh zu 500 € je kWh +3.165 €. Ein 10-kWh-Speicher holt das erst ein, wenn er unter rund 420 € je kWh kostet."),
 ("Zählt beim Preis je kWh die Brutto- oder die nutzbare Kapazität?", "Rechne mit der nutzbaren Kapazität. Sie steht im Datenblatt und liegt etwas unter der Bruttokapazität. Mit brutto gerechnet sieht der Speicher günstiger aus, als er ist."),
],
},
{
"slug": "stromspeicher-region",
"kennzahl": {"v": "6 kWh", "t": "beste Speichergröße im Beispielhaus in neun von zehn Regionen, in Oberbayern 7 kWh mit 7 € Vorsprung"},
"related": ["stromspeicher-groesse-berechnen", "ost-west-dach-speicher", "speichergroesse-4500-kwh"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße: gleiches Haus, drei Regionen", "caption": "9 kWp Süd, 35°, 4.500 kWh, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "Oberbayern (PLZ 8)", "p": {"region": "8"}}, {"label": "Ruhrgebiet (PLZ 4)", "p": {}}, {"label": "Schleswig-Holstein (PLZ 2)", "p": {"region": "2"}}]},
"title": "Stromspeicher im Süden oder Norden: Was ändert die Region?",
"seo_title": "Stromspeicher: Was ändert die Region?",
"h1": "Stromspeicher im Süden oder Norden: Was ändert die Region?",
"desc": "Im Süden gibt's mehr Sonne, die beste Speichergröße bleibt aber fast gleich: im Beispielhaus 6 kWh, nur in Oberbayern 7 kWh. Die Region ändert vor allem, wie viel übrig bleibt.",
"date": "2026-11-19",
"updated": "2026-12-25",
"lead": "Weniger, als du denkst. Ich hab dasselbe Haus durch alle zehn Regionen des Rechners geschickt: Die beste Speichergröße ist in neun Regionen 6 kWh, in Oberbayern 7 kWh, und auch dort liegen 6 kWh nur 7 € dahinter. Die Region verschiebt vor allem, wie viel nach 15 Jahren übrig bleibt, im Beispiel zwischen rund 2.920 € und 3.700 €.",
"body": """
<p>Das Beispiel ist mein Standard-Haus: 9 kWp auf einem Süddach mit 35° Neigung, 4.500 kWh Verbrauch im Jahr, Speicher 500 € je kWh nutzbar inklusive Einbau, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027), 15 Jahre. Ich hab nichts daran verändert außer dem Ort. Der Rechner ordnet deinen Ort über die erste Ziffer der Postleitzahl einer von zehn Regionen zu, mit Sonnendaten aus PVGIS.</p>

<h2>Alle zehn Regionen im Vergleich</h2>
<p>Gleiches Haus, gleicher Stromspeicher, nur die Postleitzahl ändert sich. Die beste Größe ist in neun Regionen 6 kWh. In Oberbayern bringen 7 kWh nach 15 Jahren 7 € mehr als 6 kWh, also praktisch gleich viel. Die Tabelle zeigt für alle Regionen 6 kWh.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Region</th><th>Ertrag<br>je kWp</th><th>Plus nach 15 J.<br>bezahlt nach</th></tr></thead>
<tbody>
<tr><td>PLZ 0: Sachsen, Thüringen-Ost, Sachsen-Anhalt-Süd</td><td class="num">1.064 kWh</td><td class="num">+3.194 €<br>7,3 J.</td></tr>
<tr><td>PLZ 1: Berlin, Brandenburg, Mecklenburg-Vorpommern</td><td class="num">1.010 kWh</td><td class="num">+2.987 €<br>7,5 J.</td></tr>
<tr><td>PLZ 2: Schleswig-Holstein, Bremen, Niedersachsen-Nord</td><td class="num">969 kWh</td><td class="num">+2.919 €<br>7,6 J.</td></tr>
<tr><td>PLZ 3: Hannover, Braunschweig, Magdeburg, Kassel</td><td class="num">992 kWh</td><td class="num">+2.989 €<br>7,5 J.</td></tr>
<tr class="hl"><td>PLZ 4: Ruhrgebiet, Niederrhein, Münsterland, Westfalen</td><td class="num">1.004 kWh</td><td class="num">+3.165 €<br>7,3 J.</td></tr>
<tr><td>PLZ 5: Köln, Bonn, Aachen, Koblenz, Trier</td><td class="num">1.013 kWh</td><td class="num">+3.202 €<br>7,3 J.</td></tr>
<tr><td>PLZ 6: Rhein-Main, Pfalz, Saarland, Mannheim</td><td class="num">1.095 kWh</td><td class="num">+3.232 €<br>7,2 J.</td></tr>
<tr><td>PLZ 7: Stuttgart, Baden, Bodensee</td><td class="num">1.121 kWh</td><td class="num">+3.594 €<br>6,8 J.</td></tr>
<tr><td>PLZ 8: München, Augsburg, Allgäu, Oberbayern</td><td class="num">1.115 kWh</td><td class="num">+3.696 €<br>6,7 J.</td></tr>
<tr><td>PLZ 9: Nürnberg, Würzburg, Franken, Thüringen-Süd</td><td class="num">1.061 kWh</td><td class="num">+3.221 €<br>7,2 J.</td></tr>
</tbody></table></div>
<p>Zwischen dem besten und dem schwächsten Ort liegen beim Ertrag rund 16 %. Beim Plus durch den Speicher sind es 777 € in 15 Jahren. Die beste Größe bleibt fast überall dieselbe.</p>

<h2>Warum die Größe gleich bleibt</h2>
<p>Die Mehr-Sonne im Süden kommt fast nur im Winter dazu. Im Sommer erzeugen alle Regionen ähnlich viel. Ein Durchschnittstag mit dem Beispielhaus:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Region</th><th>Juni<br>kWh am Tag</th><th>Dezember<br>kWh am Tag</th><th>Speicher voll<br>Juni / Dezember</th></tr></thead>
<tbody>
<tr><td>Oberbayern (PLZ 8)</td><td class="num">39,3</td><td class="num">12,5</td><td class="num">99 % / 65 %</td></tr>
<tr><td>Rhein-Main (PLZ 6)</td><td class="num">40,8</td><td class="num">7,7</td><td class="num">99 % / 38 %</td></tr>
<tr class="hl"><td>Ruhrgebiet (PLZ 4)</td><td class="num">37,7</td><td class="num">7,8</td><td class="num">98 % / 39 %</td></tr>
<tr><td>Schleswig-Holstein (PLZ 2)</td><td class="num">38,5</td><td class="num">6,0</td><td class="num">99 % / 33 %</td></tr>
</tbody></table></div>
<p>„Speicher voll“ heißt: so weit ist der 6-kWh-Speicher am Nachmittag eines Durchschnittstags geladen. Im Juni wird er überall voll. Mehr Sonne bringt dann nichts mehr, der Rest geht ins Netz. Im Dezember wird er nirgends voll, auch nicht in Oberbayern. Wie groß der Speicher sein sollte, entscheidet deshalb dein Verbrauch am Abend und in der Nacht. Und der hängt nicht an der Postleitzahl.</p>

<h2>Mehr Sonne heißt nicht automatisch mehr Plus</h2>
<p>Rhein-Main erzeugt im Jahr fast so viel wie Oberbayern, 1.095 statt 1.115 kWh je kWp. Beim Speicher bleiben dort aber nur +3.232 €, kaum mehr als im Ruhrgebiet. Der Grund steht in der Tabelle oben: Die Extra-Sonne kommt in Rhein-Main im Sommer, wenn der Speicher eh voll ist. In Oberbayern und am Bodensee scheint sie auch im Winter öfter. Dann füllt sie den Speicher an Tagen, an denen er sonst halb leer bliebe.</p>
<p>Für die PV-Anlage selbst zählt jede kWh. Für den Batteriespeicher zählt vor allem die Sonne von Oktober bis Februar.</p>

<h2>Was die Größe wirklich verschiebt</h2>
<p>Statt der Region solltest du dir drei andere Dinge ansehen. Mit dem Beispielhaus gerechnet:</p>
<ul>
<li><b>Verbrauch:</b> Bei 3.000 kWh im Jahr ist die beste Größe 4 kWh, im Süden (PLZ 7 und 8) 5 kWh. Bei 6.000 kWh sind es 8 kWh, im Norden (PLZ 2 und 3) 7 kWh.</li>
<li><b>Dach:</b> Ein Ost-West-Dach mit gleicher Leistung braucht 5 statt 6 kWh, auch in Schleswig-Holstein. Mehr dazu unter <a href="ost-west-dach-speicher.html">Ost-West-Dach</a>.</li>
<li><b>Speicherpreis:</b> Je teurer die kWh, desto kleiner die beste Größe. Siehe <a href="stromspeicher-preis-pro-kwh.html">Was darf ein Stromspeicher pro kWh kosten?</a></li>
</ul>
<p>Wie du die Größe für deinen Verbrauch abschätzt, steht unter <a href="stromspeicher-groesse-berechnen.html">Stromspeicher-Größe berechnen</a>.</p>

<h2>Wann sich ein Speicher eher nicht rechnet</h2>
<ul>
<li><b>Zu groß im Norden:</b> Ein 10-kWh-Speicher bringt in Schleswig-Holstein nach 15 Jahren +2.037 €, also 882 € weniger als 6 kWh. In Oberbayern sind es mit 10 kWh +3.076 €.</li>
<li><b>Kleiner Verbrauch:</b> Wer wenig Strom braucht, profitiert überall weniger. Das gilt im Süden genauso wie im Norden.</li>
<li><b>Teurer Speicher:</b> Die Region gleicht einen hohen Preis je kWh nicht aus. Rund 780 € Unterschied zwischen Nord und Süd sind schnell weg, wenn der Speicher 2 kWh zu groß ist oder deutlich mehr als 500 € je kWh kostet.</li>
</ul>
<p>Was das Modell nicht abbildet: Verschattung, Alterung des Speichers, Notstrom, Zinsen und steigende Strompreise. Dynamische Stromtarife und Modul 3 rechnet <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Der Rechner nimmt für alle Regionen den Stunden-Verlauf eines echten Wetterjahres (2020) und bringt ihn auf die Monatssummen der Region aus PVGIS. Wie oft im Süden Sonne und Wolken innerhalb eines Monats wechseln, bildet er deshalb nur über die Monatssumme ab. Speicherklar Pro rechnet mit genaueren Sonnendaten je PLZ-Gebiet.</p>
""",
"faq": [
 ("Brauche ich in Süddeutschland einen größeren Stromspeicher?", "Nein. Im Beispielhaus mit 9 kWp und 4.500 kWh ist die beste Größe in neun von zehn Regionen 6 kWh, in Oberbayern 7 kWh mit nur 7 € Vorsprung. Die Mehr-Sonne im Süden kommt vor allem im Winter, wenn der Speicher ohnehin nicht voll wird."),
 ("Lohnt sich ein Stromspeicher in Norddeutschland?", "Im Beispiel ja. In Schleswig-Holstein und Niedersachsen-Nord (PLZ 2) bringen 6 kWh nach 15 Jahren +2.919 €, bezahlt nach 7,6 Jahren. Das sind 777 € weniger als in Oberbayern."),
 ("Wo lohnt sich ein Stromspeicher am meisten?", "Im Beispiel in Oberbayern und im Allgäu (PLZ 8) mit +3.696 € nach 15 Jahren (6 kWh), knapp vor Stuttgart, Baden und Bodensee (PLZ 7) mit +3.594 €. Dort scheint auch im Winter mehr Sonne, und die füllt den Speicher."),
],
},
{
"slug": "pv-anlage-groesse",
"cta": "pro",
"kennzahl": {"v": "14,5 kWp", "t": "statt 9 kWp: Empfehlung im Beispiel mit dem EEG 2027"},
"related": ["pv-angebot-pruefen", "stromspeicher-groesse-berechnen", "stromspeicher-lohnt-sich-2027"],
"bars": {"title": "Überschuss je PV-Größe mit dem EEG 2027", "caption": "Speicherklar Pro, PLZ-Gebiet 47, Süddach 35°, 4.500 kWh, Dach bis 15 kWp, Einspeisung 7 ct mit höchstens 50 % (EEG 2027). PV über 20 Jahre plus bester Speicher über 15 Jahre, abzüglich aller Kosten.",
         "rows": [["6,5 kWp", 8183], ["9 kWp", 9922, "Angebot"], ["10,5 kWp", 10791], ["12,5 kWp", 11815], ["14,5 kWp", 12728, "Empfehlung"], ["15 kWp", 12947]], "best": "14,5 kWp", "mark": "9 kWp"},
"title": "Wie groß soll meine PV-Anlage sein?",
"h1": "Wie groß soll meine PV-Anlage sein?",
"desc": "Auch mit dem EEG 2027 lohnt sich meist ein volles Dach: im Beispiel 14,5 statt 9 kWp. Mit der Vergütung für Anlagen von 2026 bliebe mehr übrig.",
"date": "2026-11-23",
"updated": "2026-12-26",
"lead": "Meist so groß, wie dein Dach es hergibt, solange die Anlage unter 20 kW bleibt. In meinem Beispiel empfiehlt Speicherklar Pro mit dem EEG 2027 (7 ct, höchstens 50 % Einspeisung) 14,5 statt der angebotenen 9 kWp. Mit der Vergütung für Anlagen, die noch 2026 ans Netz gehen, wäre es dieselbe Größe.",
"body": """
<p>Das Beispiel ist mein Musterangebot: 9 kWp auf einem Süddach mit 35° Neigung, 4.500 kWh Verbrauch im Jahr, Speicher mit 10 kWh nutzbar, Gesamtpreis 19.000 €, davon 6.500 € für den Speicher. Die PV-Anlage allein kostet also 12.500 €, rund 1.390 € je kWp. Aufs Dach passen höchstens 15 kWp. Gerechnet hab ich mit Speicherklar Pro und den Sonnendaten für das PLZ-Gebiet 47 (Duisburg, Niederrhein), Stunde für Stunde mit Sonne, Wolken und Temperatur: 1.031 kWh je kWp im Jahr. Strompreis 33 ct, Einspeisevergütung nach dem EEG 2027: 7 ct, höchstens 50 % der Leistung einspeisen. Zum Vergleich steht daneben die Vergütung für Anlagen, die noch 2026 ans Netz gehen (7,70 ct bis 10 kWp, 6,66 ct für den Teil darüber).</p>

<h2>Wie die Rechnung funktioniert</h2>
<p>Jede kWp mehr bringt Strom, den du entweder selbst nutzt (33 ct gespart) oder einspeist (7 ct mit dem EEG 2027). Dagegen stehen die Kosten. Gerüst, Zählerschrank, Anmeldung und Planung zahlst du einmal, egal wie groß die Anlage wird. In der Rechnung sind das 25 % des PV-Preises. Jedes weitere kWp kostet deshalb nicht 1.390 €, sondern rund 1.040 €.</p>
<p>Die PV-Anlage rechne ich über 20 Jahre, so lange läuft die Einspeisevergütung. Den Speicher über 15 Jahre. Für jede PV-Größe sucht die Rechnung die passende Speichergröße mit, weil beides zusammenhängt. Das Ergebnis ist der Überschuss: was nach allen Kosten übrig bleibt, ohne Zinsen und ohne steigende Strompreise.</p>

<h2>Beispielrechnung: 9 kWp im Angebot, Platz für 15</h2>
<!--BARS-->
<div class="tablewrap"><table class="fit">
<thead><tr><th>PV-Anlage</th><th>EEG 2027<br>Überschuss, Speicher</th><th>Anlage 2026<br>Überschuss, Speicher</th></tr></thead>
<tbody>
<tr><td>4,5 kWp</td><td class="num">+6.140 €<br>6 kWh</td><td class="num">+6.614 €<br>6 kWh</td></tr>
<tr><td>5,5 kWp</td><td class="num">+7.266 €<br>6 kWh</td><td class="num">+7.966 €<br>6 kWh</td></tr>
<tr><td>7,5 kWp</td><td class="num">+8.949 €<br>6 kWh</td><td class="num">+10.110 €<br>6 kWh</td></tr>
<tr><td>9 kWp (Angebot)</td><td class="num">+9.922 €<br>7 kWh</td><td class="num">+11.435 €<br>6 kWh</td></tr>
<tr><td>10,5 kWp</td><td class="num">+10.791 €<br>7 kWh</td><td class="num">+12.576 €<br>7 kWh</td></tr>
<tr><td>12,5 kWp</td><td class="num">+11.815 €<br>7 kWh</td><td class="num">+13.774 €<br>7 kWh</td></tr>
<tr class="hl"><td>14,5 kWp</td><td class="num">+12.728 €<br>7 kWh</td><td class="num">+14.838 €<br>7 kWh</td></tr>
<tr><td>15 kWp</td><td class="num">+12.947 €<br>7 kWh</td><td class="num">+15.092 €<br>7 kWh</td></tr>
</tbody></table></div>
<p><b>Mit dem EEG 2027</b> (7 ct, höchstens 50 % der Leistung einspeisen) steigt der Überschuss bis zum vollen Dach. 14,5 kWp bringen 2.806 € mehr als die angebotenen 9 kWp. Speicherklar Pro empfiehlt die kleinste Größe, die höchstens 500 € unter der besten liegt, deshalb 14,5 und nicht 15 kWp. Der Speicher wächst dabei kaum mit: von 6 auf 7 kWh. Die 7 ct gelten nur unter 20 kW. Darüber rechne ich ohne Vergütung, und die 50-%-Grenze gilt dann dauerhaft.</p>
<p><b>Geht die Anlage noch 2026 ans Netz</b>, bleibt in jeder Größe mehr übrig, die Reihenfolge ist aber dieselbe: Die Empfehlung bleibt bei 14,5 kWp, 3.403 € mehr als die angebotenen 9 kWp.</p>
<p>In beiden Fällen ist der 10-kWh-Speicher aus dem Angebot größer als nötig. Mehr dazu unter <a href="pv-angebot-pruefen.html">PV-Angebot prüfen</a>.</p>

<h2>Was gerade beim EEG gilt</h2>
<p>Stand 10.12.2026. Für neue Anlagen mit Inbetriebnahme bis 31.12.2026 gilt das EEG 2023: bei Überschusseinspeisung 7,70 ct je kWh bis 10 kWp und 6,66 ct für den Teil darüber, 20 Jahre lang (<a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html" rel="noopener">Bundesnetzagentur</a>).</p>
<p>Für Anlagen ab 2027 hat der Bundestag am 10.12.2026 das neue EEG beschlossen (<a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Neue Dachanlagen unter 20 kW bekommen 20 Jahre lang 7 ct je kWh bei Inbetriebnahme 2027 oder 2028, 6,5 ct im Jahr 2029 und 6 ct im Jahr 2030. Bis ein Smart Meter mit Steuerbox eingebaut ist, dürfen sie höchstens 50 % ihrer Leistung einspeisen. Ab 20 kW gibt es keine feste Vergütung mehr, und Anlagen von 20 bis unter 100 kW dürfen dauerhaft höchstens 50 % einspeisen. Der Kabinettsentwurf vom Juli hatte für kleine Anlagen gar keine Vergütung mehr vorgesehen.</p>
<p><b>Bundesrat und EU:</b> Der Bundesrat hat das Gesetz am 18.12.2026 passieren lassen (<a href="https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html" rel="noopener">Bundesrat</a>). Am 23.12.2026 wurde es im Bundesgesetzblatt verkündet (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>), es gilt ab 01.01.2027. Noch offen ist die Genehmigung der Förderung durch die EU. Für deine Planung heißt das: Der Tag der Inbetriebnahme entscheidet mit über die richtige Größe, und 20 kW sind eine Grenze, die du kennen solltest. Frag deinen Installateur, wann die Anlage ans Netz gehen kann.</p>

<h2>Und der Speicher? Wächst kaum mit</h2>
<p>Das siehst du auch im kostenlosen Rechner. Gleiches Haus, Region Ruhrgebiet (PLZ 4), Speicher 500 € je kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), nur die Größe der PV-Anlage ändert sich:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>PV-Anlage</th><th>Erzeugung<br>im Jahr</th><th>Autarkie ohne<br>mit Speicher</th><th>Beste Größe<br>Plus nach 15 J.</th></tr></thead>
<tbody>
<tr><td>6 kWp</td><td class="num">6.024 kWh</td><td class="num">32 %<br>67 %</td><td class="num">6 kWh<br>+2.819 €</td></tr>
<tr class="hl"><td>9 kWp</td><td class="num">9.035 kWh</td><td class="num">36 %<br>74 %</td><td class="num">6 kWh<br>+3.165 €</td></tr>
<tr><td>12 kWp</td><td class="num">12.047 kWh</td><td class="num">38 %<br>77 %</td><td class="num">6 kWh<br>+3.315 €</td></tr>
<tr><td>15 kWp</td><td class="num">15.059 kWh</td><td class="num">40 %<br>83 %</td><td class="num">7 kWh<br>+3.395 €</td></tr>
</tbody></table></div>
<p>Die Anlage wird zweieinhalbmal so groß, der beste Speicher wächst höchstens von 6 auf 7 kWh, und bei 15 kWp liegen 7 kWh nur 3 € vor 6 kWh. Was der Speicher abends liefern kann, hängt an deinem Verbrauch, nicht an der Dachfläche. Die Regel „1 kWh Speicher je kWp“ führt deshalb bei großen Anlagen zu großen Speichern, die sich nicht rechnen. Siehe <a href="stromspeicher-groesse-berechnen.html">Stromspeicher-Größe berechnen</a>.</p>
<p>Der kostenlose Rechner bewertet nur den Speicher, nicht die Kosten der PV-Anlage. Welche PV-Größe und welcher Speicher zusammen am meisten bringen, rechnet der <a href="../pro/" data-umami-event="artikel-zu-pro" data-umami-event-artikel="pv-anlage-groesse">Angebots-Check</a> von Speicherklar Pro aus deinem Angebot. Vorab bekommst du kostenlos eine erste Einschätzung als Ampel: grün, gelb oder rot, für Speichergröße, Größe der PV-Anlage, Speicherpreis je kWh und PV-Preis je kWp. Trag dafür ein, wie viel kWp höchstens aufs Dach passen. Der Bericht zeigt dann die beste Kombination, mit dem EEG 2027 und zum Vergleich mit der Vergütung für Anlagen von 2026.</p>

<h2>Wann eine große Anlage eher nicht passt</h2>
<ul>
<li><b>Die Anlage käme auf 20 kW oder mehr:</b> Ab 2027 gibt es dann keine feste Vergütung mehr, und eingespeist werden darf dauerhaft höchstens die Hälfte der Leistung. Den Marktwert, den es dafür gibt, rechne ich nicht ein. Passen im Beispiel 25 kWp aufs Dach, empfiehlt Speicherklar Pro deshalb 19,5 kWp.</li>
<li><b>Kleiner Verbrauch:</b> Bei 3.000 kWh im Jahr lohnt sich das volle Dach auch hier, nur mit weniger Abstand. Mit dem EEG 2027 bringen 15 kWp +8.774 €, 9 kWp +6.313 €. Für eine Anlage von 2026 wären es +11.098 € und +8.042 €.</li>
<li><b>Teure Zusatzmodule:</b> Die Rechnung nimmt an, dass jedes weitere kWp rund 1.040 € kostet. Wird es deutlich teurer, etwa wegen einer zweiten Dachfläche mit eigenem Gerüst, kippt die Rechnung früher.</li>
<li><b>Schatten oder Norddach:</b> Flächen, die wenig Sonne abbekommen, bringen weniger, als die Tabelle zeigt.</li>
</ul>
<p>Was das Modell nicht abbildet: Verschattung, Alterung von Modulen und Speicher, Notstrom, Zinsen und steigende Strompreise. Dynamische Stromtarife und Modul 3 zeigt Speicherklar Pro in einem eigenen Abschnitt des Berichts, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Auch die 60-%-Grenze des Solarspitzengesetzes für Anlagen ohne Smart Meter und die Stunden mit negativen Börsenpreisen, in denen es keine Vergütung gibt, rechnet es im Fall „EEG heute“ (Anlagen von 2026) nicht ein. Beides trifft große Anlagen stärker als kleine. Eine Wärmepumpe trägst du getrennt ein; mit Wärmepumpe rechnet der Rechner die Autarkie rund 4 Punkte zu hoch, den Zugewinn durch den Speicher trifft er.</p>
""",
"faq": [
 ("Wie viel kWp brauche ich bei 4.500 kWh Verbrauch?", "Im Beispiel lohnt sich mehr, als du verbrauchst: Speicherklar Pro empfiehlt 14,5 kWp, wenn 15 aufs Dach passen. Das gilt mit den 7 ct, die der Bundestag am 10.12.2026 für Anlagen unter 20 kW ab 2027 beschlossen hat (verkündet am 23.12.2026, EU-Genehmigung steht aus), und ebenso mit der Vergütung für Anlagen von 2026."),
 ("Brauche ich bei einer größeren PV-Anlage auch einen größeren Speicher?", "Kaum. Im kostenlosen Rechner bleibt die beste Größe bei 4.500 kWh Verbrauch von 6 bis 12 kWp bei 6 kWh, bei 15 kWp sind es 7 kWh, nur 3 € vor 6 kWh. Der Speicher richtet sich nach deinem Verbrauch am Abend, nicht nach der Dachfläche."),
 ("Lohnt sich ein volles Dach auch mit dem EEG 2027?", "Im Beispiel ja. Mit 7 ct und höchstens 50 % Einspeisung bringen 14,5 kWp +12.728 €, die angebotenen 9 kWp +9.922 €. Ab 20 kW gibt es ab 2027 keine feste Vergütung mehr."),
],
},
{
"slug": "speicher-e-auto",
"kennzahl": {"v": "7 kWh", "t": "reichen im Beispiel, wenn das E-Auto tagsüber lädt. Abends geladen sind es 10 kWh"},
"related": ["dynamischer-stromtarif-speicher", "stromspeicher-groesse-berechnen", "speichergroesse-4500-kwh"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße: E-Auto abends oder tagsüber geladen", "caption": "9 kWp Süd, 35°, 4.500 kWh Haushalt plus 2.500 kWh E-Auto, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "ohne E-Auto", "p": {}}, {"label": "E-Auto lädt abends", "p": {"ev": 2500, "evTime": "eve"}}, {"label": "E-Auto lädt tagsüber", "p": {"ev": 2500, "evTime": "day"}}]},
"title": "Stromspeicher mit E-Auto: Welche Größe passt?",
"h1": "Stromspeicher mit E-Auto: Welche Größe passt?",
"desc": "Lädt das E-Auto abends, passen im Beispiel 10 kWh Speicher. Lädt es tagsüber, reichen 7 kWh, und dein Strom kostet in 15 Jahren rund 3.580 € weniger.",
"date": "2026-11-30",
"updated": "2026-12-26",
"lead": "Das hängt vor allem daran, wann das Auto lädt. Im Beispiel mit 2.500 kWh fürs E-Auto ist abends geladen ein 10-kWh-Speicher am wirtschaftlichsten. Lädt das Auto tagsüber vom Dach, reichen 7 kWh, und du zahlst unterm Strich deutlich weniger.",
"body": """
<p>Das Beispiel ist mein Standard-Haus: Ruhrgebiet, 9 kWp auf einem Süddach mit 35° Neigung, 4.500 kWh Haushaltsstrom im Jahr. Dazu kommt ein E-Auto, das zu Hause 2.500 kWh im Jahr lädt, also knapp 7 kWh am Tag. Speicher 500 € je kWh nutzbar inklusive Einbau, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027), 15 Jahre. Im Rechner gibst du das Auto mit dem Feld „E-Auto pro Jahr“ ein und wählst, ob es meist abends oder tagsüber lädt. Abends heißt im Rechner 18 bis 23 Uhr, tagsüber 10 bis 16 Uhr.</p>

<h2>Abends oder tagsüber: zwei verschiedene Speicher</h2>
<p>Gleiches Haus, gleiches Auto, gleiche Strommenge. Nur die Ladezeit ist anders.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Auto lädt abends<br>Plus nach 15 J.</th><th>Auto lädt tagsüber<br>Plus nach 15 J.</th></tr></thead>
<tbody>
<tr><td>4 kWh</td><td class="num">+2.844 €</td><td class="num">+3.640 €</td></tr>
<tr><td>6 kWh</td><td class="num">+3.874 €</td><td class="num">+4.261 €</td></tr>
<tr class="hl"><td>7 kWh</td><td class="num">+4.278 €</td><td class="num">+4.280 €<br>bezahlt nach 6,7 J.</td></tr>
<tr><td>8 kWh</td><td class="num">+4.600 €</td><td class="num">+4.192 €</td></tr>
<tr class="hl"><td>10 kWh</td><td class="num">+4.935 €<br>bezahlt nach 7,5 J.</td><td class="num">+3.732 €</td></tr>
<tr><td>12 kWh</td><td class="num">+4.611 €</td><td class="num">+2.937 €</td></tr>
</tbody></table></div>
<p>Lädt das Auto abends, ist der Speicher tagsüber das Zwischenlager für den Autostrom. Dann lohnt sich jede kWh bis 10 kWh. Lädt das Auto tagsüber, nimmt es den Solarstrom direkt vom Dach. Der Speicher muss nur noch den Haushalt am Abend versorgen, und da reichen 6 bis 7 kWh. Beide Größen liegen fast gleichauf, 6 kWh sind schon nach 6,2 Jahren bezahlt. Ohne E-Auto sind es im selben Haus 6 kWh mit +3.165 €.</p>

<h2>Was dich das Laden insgesamt kostet</h2>
<p>Die Tabelle oben zeigt nur, was der Speicher bringt. Für die Entscheidung zählt aber, was du am Ende für Strom bezahlst. Dafür hab ich Netzstrom minus Einspeisevergütung über 15 Jahre plus den Kaufpreis des Speichers zusammengezählt. Die PV-Anlage selbst ist in allen Zeilen gleich und fehlt deshalb.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Fall</th><th>Netzstrom<br>im Jahr</th><th>Kosten in 15 J.<br>inkl. Speicher</th></tr></thead>
<tbody>
<tr><td>abends laden, ohne Speicher</td><td class="num">5.288 kWh</td><td class="num">19.065 €</td></tr>
<tr><td>abends laden, 10 kWh</td><td class="num">2.599 kWh</td><td class="num">14.130 €</td></tr>
<tr><td>tagsüber laden, ohne Speicher</td><td class="num">4.250 kWh</td><td class="num">14.831 €</td></tr>
<tr class="hl"><td>tagsüber laden, 7 kWh</td><td class="num">2.132 kWh</td><td class="num">10.551 €</td></tr>
</tbody></table></div>
<p>Tagsüber laden mit 7 kWh kostet in 15 Jahren rund 3.580 € weniger als abends laden mit 10 kWh. Und wer tagsüber lädt und gar keinen Speicher hat, zahlt nur rund 700 € mehr als jemand mit 10-kWh-Speicher, der abends lädt. Die Ladezeit macht hier mehr aus als die Speichergröße.</p>
<p>Die Autarkie steigt dabei von 24 auf 63 % (abends, 10 kWh) bzw. von 39 auf 70 % (tagsüber, 7 kWh).</p>

<h2>Wie viel kWh fährt dein Auto?</h2>
<p>Mehr Autostrom verschiebt die Größe nur, wenn abends geladen wird. Gleiches Haus, drei Strommengen fürs Auto:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>E-Auto<br>im Jahr</th><th>abends<br>beste Größe</th><th>tagsüber<br>beste Größe</th></tr></thead>
<tbody>
<tr><td class="num">1.500 kWh</td><td class="num">9 kWh<br>+4.354 €</td><td class="num">6 kWh<br>+3.799 €</td></tr>
<tr class="hl"><td class="num">2.500 kWh</td><td class="num">10 kWh<br>+4.935 €</td><td class="num">7 kWh<br>+4.280 €</td></tr>
<tr><td class="num">3.500 kWh</td><td class="num">11 kWh<br>+5.264 €</td><td class="num">7 kWh<br>+4.662 €</td></tr>
</tbody></table></div>
<p>Viel über 10 kWh geht es auch bei viel Autostrom nicht. Bei 3.500 kWh fürs Auto bringen 11 kWh nur 20 € mehr als 10 kWh. Jede weitere kWh kostet 500 €, bringt in 15 Jahren aber immer weniger zurück: Im Dezember wird schon der 10-kWh-Speicher an einem Durchschnittstag nur zu rund einem Drittel voll. Mit einer größeren PV-Anlage ändert sich das kaum: Bei 12 kWp und 2.500 kWh fürs Auto bleiben es 10 kWh abends (+5.414 €) und 7 kWh tagsüber (+4.341 €).</p>

<h2>Wann ein großer Speicher fürs Auto eher nicht passt</h2>
<ul>
<li><b>Das Auto kann tagsüber laden.</b> Homeoffice, Wochenende, Zweitwagen, der oft zu Hause steht: Dann ist ein 10-kWh-Speicher im Beispiel 548 € schlechter als 7 kWh.</li>
<li><b>Der Speicher lädt das Auto gar nicht mit.</b> Ob der Speicher ins Auto entladen darf, hängt an Wechselrichter und Wallbox. Frag deinen Installateur, wie es bei deinem Angebot eingestellt ist. Lädt das Auto nur aus Netz und Dach, rechne im Rechner mit „lädt meist tagsüber“ oder ganz ohne Auto.</li>
<li><b>Die Wallbox lädt schnell.</b> Der Rechner verteilt das Laden über mehrere Stunden. Eine Wallbox zieht oft mehr Leistung, als ein Speicher abgeben kann (im Rechner höchstens 5 kW). Dann kommt ein Teil aus dem Netz, obwohl der Speicher noch voll ist. Der Vorteil des großen Speichers fällt in echt eher kleiner aus.</li>
<li><b>Das Auto kommt erst in ein paar Jahren.</b> Dann reicht heute die Größe für den Haushalt. Viele Speicher lassen sich später um Module erweitern. Frag danach, bevor du kaufst.</li>
</ul>
<p>Was das Modell sonst nicht abbildet: Das Auto lädt im Rechner jeden Tag gleich viel, auch am Wochenende und im Urlaub. Überschussladen, das nur bei genug Sonne startet, Verschattung, Alterung des Speichers, Notstrom und dynamische Stromtarife rechnet er nicht. Dynamische Stromtarife und Modul 3 zeigt <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Den Strompreis setzt er 15 Jahre lang auf 33 ct, einen eigenen Autostromtarif kennt er nicht.</p>
<p>Zur Einspeisevergütung, Stand 26.12.2026: Ich rechne mit dem EEG 2027, weil eine Anlage, die du jetzt planst, kaum noch 2026 ans Netz geht. Für neue Dachanlagen unter 20 kW ab 2027 hat der Bundestag am 10.12.2026 7 ct beschlossen und bis zum Smart Meter höchstens 50 % Einspeisung, der Bundesrat hat es am 18.12.2026 passieren lassen. Verkündet wurde es am 23.12.2026, offen ist noch die Genehmigung durch die EU (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>, <a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Mit den 7,70 ct für Anlagen von 2026 (<a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html" rel="noopener">Bundesnetzagentur</a>) blieben die besten Größen gleich: 10 kWh abends, 7 kWh tagsüber. Mehr dazu unter <a href="einspeiseverguetung-2027.html">Einspeisevergütung 2027</a>.</p>

<h2>Du hast schon ein Angebot mit E-Auto-Paket?</h2>
<p>Kommt dein Angebot mit Wallbox und großem Speicher, kann das passen, wenn das Auto abends lädt. Trag im Rechner dein Auto mit der Ladezeit ein, die bei dir wirklich vorkommt, und vergleich die beste Größe mit dem Angebot. Wenn du das Angebot direkt prüfen willst: <a href="../pro/">Speicherklar Pro</a> rechnet mit E-Auto und zeigt dir kostenlos eine erste Einschätzung als Ampel (grün, gelb oder rot). Im Bericht steht dann, welche PV-Anlage und welcher Speicher am besten zusammenpassen.</p>
""",
"faq": [
 ("Brauche ich mit E-Auto einen größeren Stromspeicher?", "Nur wenn das Auto meist abends lädt. Im Beispiel mit 9 kWp, 4.500 kWh Haushalt und 2.500 kWh fürs Auto sind es dann 10 kWh. Lädt das Auto tagsüber vom Dach, reichen 7 kWh, kaum mehr als ohne Auto (6 kWh)."),
 ("Kann ich mein E-Auto nachts aus dem Stromspeicher laden?", "Rechnerisch ja, wenn der Speicher dafür freigegeben ist. Ein Speicher mit 10 kWh reicht im Beispiel aber im Winter nicht für Haus und Auto, er wird im Dezember an einem Durchschnittstag nur zu rund einem Drittel voll. Und eine schnelle Wallbox zieht oft mehr Leistung, als der Speicher abgibt."),
 ("Was ist günstiger: großer Speicher oder tagsüber laden?", "Im Beispiel tagsüber laden. Mit 7 kWh Speicher kostet dich der Strom in 15 Jahren rund 3.580 € weniger als abends laden mit 10 kWh. Tagsüber laden ohne Speicher kostet nur rund 700 € mehr als abends laden mit 10 kWh."),
],
},
{
"slug": "einspeiseverguetung-2027",
"kennzahl": {"v": "6 kWh", "t": "liegen im Beispiel bei jeder Einspeisevergütung von 7,70 ct bis 0 ct höchstens 66 € neben der besten Speichergröße"},
"related": ["stromspeicher-lohnt-sich-2027", "pv-anlage-groesse", "stromspeicher-preisentwicklung-2027"],
"chart": {"kind": "sweep", "title": "Gewinn des Speichers nach 15 Jahren je Größe, bei drei Einspeisevergütungen", "caption": "9 kWp Süd, 35°, 4.500 kWh Verbrauch, Speicher 500 €/kWh, Strom 33 ct/kWh, 15 Jahre. 7 ct mit 50-%-Grenze gelten laut Bundestagsbeschluss vom 10.12.2026 für Anlagen ab 2027 (verkündet am 23.12.2026, EU-Genehmigung steht aus); 0 ct ist eine Annahme zum Durchrechnen. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "7,7 ct (Anlage 2026)", "p": {"feed": 7.7, "feedLimit": 0}}, {"label": "7 ct, max. 50 % (Anlage 2027)", "p": {"feed": 7, "feedLimit": 0.5}}, {"label": "0 ct (Annahme)", "p": {"feed": 0, "feedLimit": 0}}]},
"title": "Einspeisevergütung 2027: Was das neue EEG für deinen Stromspeicher heißt",
"seo_title": "Einspeisevergütung 2027: Was gilt jetzt?",
"h1": "Einspeisevergütung 2027: Was das neue EEG für deinen Stromspeicher heißt",
"desc": "Bundestag und Bundesrat haben entschieden: 7 ct je kWh für neue Dachanlagen unter 20 kW ab 2027, verkündet am 23.12.2026. Die beste Speichergröße bleibt im Beispiel bei 6 kWh.",
"date": "2026-11-30",
"updated": "2026-12-26",
"lead": "Die feste Einspeisevergütung für kleine PV-Anlagen bleibt: Der Bundestag hat am 10.12.2026 für neue Dachanlagen unter 20 kW 7 ct je kWh ab 2027 beschlossen, der Bundesrat hat es am 18.12.2026 passieren lassen, am 23.12.2026 wurde es verkündet. Für die Speichergröße ändert sich im Beispiel nichts, sie bleibt bei 6 kWh.",
"body": """
<h2>Was der Bundestag beschlossen hat</h2>
<p>Stand 26.12.2026. Das Bundeskabinett hatte am 29.07.2026 einen Entwurf vorgelegt, nach dem neue Anlagen unter 25 kW ab 2027 keine feste Einspeisevergütung mehr bekommen sollten (<a href="https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Pressemitteilungen/2026/07/20260729-eeg-novelle-und-netzanschlusspaket.html" rel="noopener">Bundeswirtschaftsministerium</a>). Nach der Einigung von Union und SPD vom 30.11.2026 hat der Wirtschaftsausschuss den Entwurf am 09.12.2026 geändert, und der Bundestag hat ihn am 10.12.2026 in dieser Fassung beschlossen (<a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag, Ausschuss für Wirtschaft und Energie, 09.12.2026</a>; <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Für neue Anlagen heißt das:</p>
<ul>
<li><b>Feste Vergütung unter 20 kW:</b> Neue Solaranlagen auf Gebäuden mit weniger als 20 kW bekommen weiter 20 Jahre lang eine feste Einspeisevergütung, wenn sie bis Ende 2030 in Betrieb gehen.</li>
<li><b>Die Sätze:</b> 7 ct je kWh bei Inbetriebnahme 2027 und 2028, 6,5 ct im Jahr 2029, 6 ct im Jahr 2030. Ab 2031 gibt es für neue kleine Anlagen nur noch den Marktwert des Vorjahres.</li>
<li><b>50 % Einspeisung bis zum Smart Meter:</b> Bis ein Smart Meter mit Steuerbox eingebaut ist, dürfen neue Dachanlagen unter 20 kW höchstens 50 % ihrer Leistung ins Netz geben (§ 9 Abs. 2 in der Fassung der <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Heute sind es 60 %. Anlagen von 20 bis unter 100 kW bleiben dauerhaft bei 50 %.</li>
<li><b>Bundesrat:</b> Er hat das Gesetz am 18.12.2026 passieren lassen, ohne den Vermittlungsausschuss anzurufen (<a href="https://www.bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html" rel="noopener">Bundesrat</a>).</li>
<li><b>Verkündet:</b> am 23.12.2026 im Bundesgesetzblatt (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>). Das Gesetz gilt ab 01.01.2027.</li>
<li><b>Noch offen:</b> Die EU muss die Förderung beihilferechtlich genehmigen. Erst danach dürfen die neuen Vergütungssätze angewandt werden (§ 104 EEG 2027). Wann das kommt, ist nicht bekannt.</li>
</ul>
<p>Für Anlagen, die bis 31.12.2026 in Betrieb gehen, ändert sich nichts: Bei Überschusseinspeisung gibt es 7,70 ct je kWh für den Anteil bis 10 kWp und 6,66 ct für den Anteil darüber, 20 Jahre lang (<a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html" rel="noopener">Bundesnetzagentur</a>). Ob das bei dir noch klappt, hängt an Installateur und Netzbetreiber.</p>

<h2>Was die neue Vergütung für den Speicher heißt</h2>
<p>Ich hab mein Standard-Haus mit den beschlossenen Sätzen durchgerechnet: Ruhrgebiet, 9 kWp Süd, 35°, 4.500 kWh Verbrauch, Speicher 500 € je kWh inklusive Einbau, Strompreis 33 ct, 15 Jahre. Ab 2027 rechne ich mit der 50-%-Grenze, also ohne Smart Meter. Die Zeile mit 0 ct ist eine Annahme zum Durchrechnen.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Inbetrieb&shy;nahme</th><th>Beste Größe</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr><td>2026: 7,70 ct</td><td class="num">6 kWh</td><td class="num">+2.899 €</td><td class="num">7,6 Jahre</td></tr>
<tr class="hl"><td>2027/28: 7 ct, max. 50 %</td><td class="num">6 kWh</td><td class="num">+3.165 €</td><td class="num">7,3 Jahre</td></tr>
<tr><td>2029: 6,5 ct, max. 50 %</td><td class="num">6 kWh</td><td class="num">+3.325 €</td><td class="num">7,1 Jahre</td></tr>
<tr><td>2030: 6 ct, max. 50 %</td><td class="num">6 kWh</td><td class="num">+3.484 €</td><td class="num">6,9 Jahre</td></tr>
<tr><td>0 ct (Annahme)</td><td class="num">7 kWh</td><td class="num">+5.467 €</td><td class="num">5,9 Jahre</td></tr>
</tbody></table></div>
<p>Je weniger du für eingespeisten Strom bekommst, desto mehr ist jede selbst genutzte kWh wert, und desto mehr bringt der Speicher. Die beste Größe bleibt mit den beschlossenen Sätzen bei 6 kWh. Erst bei 0 ct rutscht sie auf 7 kWh, und auch dann liegt ein 6-kWh-Speicher nur 66 € dahinter. Ein 10-kWh-Speicher kommt bei 7 ct mit 50-%-Grenze auf +2.363 €, bei 7,70 ct auf +2.053 €. Zu groß bleibt also zu groß.</p>
<p>Die 50-%-Grenze kappt im Beispiel ohne Speicher rund 560 kWh im Jahr, mit 6 kWh Speicher rund 520 kWh. Fällt sie mit dem Smart Meter weg, bleibt es bei 6 kWh: +3.126 € bei 7 ct.</p>

<h2>Was sich stärker ändert: der Wert der PV-Anlage</h2>
<p>Ohne Speicher nutzt das Beispielhaus rund 1.600 kWh seines Solarstroms selbst und speist rund 7.400 kWh ein. Damit hängt mehr als die Hälfte dessen, was die Anlage im Jahr bringt, an der Einspeisevergütung:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Einspeise&shy;vergütung</th><th>PV ohne Speicher pro Jahr</th><th>PV mit bestem Speicher pro Jahr</th></tr></thead>
<tbody>
<tr><td>7,70 ct (2026)</td><td class="num">1.102 €</td><td class="num">1.495 €</td></tr>
<tr class="hl"><td>7 ct, max. 50 % (2027)</td><td class="num">1.011 €</td><td class="num">1.422 €</td></tr>
<tr><td>0 ct (Annahme)</td><td class="num">530 €</td><td class="num">1.127 €</td></tr>
</tbody></table></div>
<p>„Pro Jahr“ heißt: gesparter Netzstrom zu 33 ct plus Einspeisevergütung, ohne die Kosten der Anlage. Mit den beschlossenen 7 ct und der 50-%-Grenze bringt die PV-Anlage ohne Speicher im Beispiel rund 90 € im Jahr weniger als eine Anlage von 2026. Ohne Vergütung wäre es weniger als die Hälfte gewesen. Die Höhe der Vergütung trifft vor allem die Frage, wie groß die PV-Anlage sein soll. Dazu steht mehr unter <a href="pv-anlage-groesse.html">Wie groß soll meine PV-Anlage sein?</a></p>

<h2>Wann dir das wenig bringt</h2>
<ul>
<li><b>Deine Anlage geht 2026 in Betrieb:</b> Dann gelten die 7,70 ct für 20 Jahre, das neue EEG betrifft dich nicht. Wähl im Rechner unter „Annahmen anpassen“ den Knopf „EEG heute“.</li>
<li><b>Du hast schon eine Anlage:</b> Laufende Anlagen behalten ihre Vergütung. Ob ein Nachrüst-Speicher sich lohnt, steht unter <a href="stromspeicher-nachruesten.html">Stromspeicher nachrüsten</a>.</li>
<li><b>Du willst auf die EU-Genehmigung warten:</b> Kann man machen, verkündet ist das Gesetz seit 23.12.2026. Was längeres Warten beim Speicher kostet, steht unter <a href="stromspeicher-preisentwicklung-2027.html">Lohnt sich Warten bis 2027?</a></li>
</ul>

<h2>Was das Modell nicht abbildet</h2>
<p>Der Rechner kennt keine Direktvermarktung und keine Börsenpreise. Für Anlagen ab dem 25.02.2025 gilt das Solarspitzengesetz: Bei negativen Börsenpreisen gibt es keine Vergütung, und ohne Smart Meter mit Steuerbox dürfen sie höchstens 60 % ihrer Leistung einspeisen (<a href="https://www.pv-magazine.de/2025/02/18/bsw-solar-veroeffentlicht-merkblatt-zum-solarspitzen-gesetz/" rel="noopener">pv magazine</a>). Beides rechnet der Rechner im Modus „EEG heute“ nicht mit. Die Zahlen für 2027 bis 2030 oben rechnen die 50-%-Grenze mit, die Stunden mit negativen Preisen nicht. Dazu fehlen Verschattung, Alterung des Speichers, Notstrom und dynamische Tarife. Der Strompreis bleibt 15 Jahre bei 33 ct. Im Rechner ist „EEG 2027“ seit 25.12.2026 voreingestellt (unter „Annahmen anpassen“). Den Regler für die Einspeisevergütung kannst du zusätzlich frei einstellen, etwa auf 6 ct für 2030.</p>
""",
"faq": [
 ("Wird die Einspeisevergütung 2027 abgeschafft?", "Nein. Der Bundestag hat am 10.12.2026 beschlossen, dass neue Dachanlagen unter 20 kW weiter 20 Jahre lang eine feste Vergütung bekommen: 7 ct je kWh bei Inbetriebnahme 2027 und 2028, 6,5 ct 2029, 6 ct 2030. Der Bundesrat hat es am 18.12.2026 passieren lassen, verkündet wurde es am 23.12.2026. Die EU muss die Förderung noch genehmigen (Stand 26.12.2026)."),
 ("Wie viel Einspeisevergütung gibt es 2027?", "Laut Bundestagsbeschluss vom 10.12.2026 7 ct je kWh für neue Dachanlagen unter 20 kW, 20 Jahre lang. Bis ein Smart Meter mit Steuerbox eingebaut ist, dürfen sie höchstens 50 % ihrer Leistung einspeisen. Der Bundesrat hat am 18.12.2026 zugestimmt, verkündet wurde es am 23.12.2026, die EU-Genehmigung steht noch aus."),
 ("Welche Einspeisevergütung gilt, wenn meine Anlage 2026 in Betrieb geht?", "Bei Inbetriebnahme vom 01.08. bis 31.12.2026 gibt es bei Überschusseinspeisung 7,70 ct je kWh für den Anteil bis 10 kWp und 6,66 ct darüber, 20 Jahre lang (Bundesnetzagentur)."),
 ("Brauche ich mit dem neuen EEG einen größeren Stromspeicher?", "Nein. Im Beispiel mit 9 kWp und 4.500 kWh bleibt die beste Größe bei 7 ct und 50-%-Grenze bei 6 kWh. Der Speicher rechnet sich etwas schneller: nach 7,3 statt 7,6 Jahren. Selbst bei 0 ct lägen 6 kWh nur 66 € hinter der besten Größe."),
],
},
{
"slug": "speichergroesse-3000-kwh",
"kennzahl": {"v": "4 kWh", "t": "rechnen sich bei 3.000 kWh im Jahr und Süddach am besten"},
"related": ["speichergroesse-4500-kwh", "stromspeicher-groesse-berechnen", "ost-west-dach-speicher"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße bei 3.000 kWh Verbrauch", "caption": "9 kWp, 35°, Ruhrgebiet, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Ost-West: je 4,5 kWp nach Osten und Westen. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "3.000 kWh, Süd", "p": {"cons": 3000}}, {"label": "3.000 kWh, Ost-West", "p": {"cons": 3000, "roofs": [{"kwp": 4.5, "tilt": 35, "aspect": -90}, {"kwp": 4.5, "tilt": 35, "aspect": 90}]}}, {"label": "zum Vergleich 4.500 kWh, Süd", "p": {}}]},
"title": "Welche Speichergröße bei 3.000 kWh Verbrauch?",
"seo_title": "Sind 3.000 kWh viel? Welcher Speicher passt",
"h1": "Welche Speichergröße bei 3.000 kWh Verbrauch?",
"desc": "3.000 kWh im Jahr sind für zwei Personen im Haus normal, für eine viel. Am besten rechnet sich dann ein Speicher mit 4 kWh: +2.045 € nach 15 Jahren.",
"date": "2026-12-07",
"updated": "2026-12-31",
"lead": "Bei 3.000 kWh im Jahr rechnet sich im Beispiel ein Stromspeicher mit 4 kWh nutzbarer Kapazität am besten. 3 und 5 kWh liegen knapp dahinter. Ab 8 kWh bleibt vom Speicher nach 15 Jahren nur noch wenig übrig.",
"body": """
<p>3.000 kWh im Jahr verbraucht zum Beispiel ein Paar ohne Wärmepumpe und ohne E-Auto, oder ein Single in einem älteren Haus mit vielen Geräten. Gerechnet hab ich mit meinem Standard-Haus, nur mit kleinerem Verbrauch: Ruhrgebiet, 9 kWp auf einem Süddach mit 35° Neigung, Speicher 500 € je kWh inklusive Einbau, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027), 15 Jahre Nutzung.</p>

<h2>Sind 3.000 kWh im Jahr viel?</h2>
<p>Für zwei Personen im Einfamilienhaus sind 3.000 kWh normal. Für eine Person ist das viel, für vier wenig. So viel verbrauchen Haushalte im Einfamilienhaus im Schnitt pro Jahr:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Personen</th><th>Warmwasser ohne Strom</th><th>Warmwasser mit Strom</th></tr></thead>
<tbody>
<tr><td>1</td><td class="num">1.800 kWh</td><td class="num">2.100 kWh</td></tr>
<tr class="hl"><td>2</td><td class="num">2.700 kWh</td><td class="num">3.200 kWh</td></tr>
<tr><td>3</td><td class="num">3.500 kWh</td><td class="num">4.100 kWh</td></tr>
<tr><td>4</td><td class="num">3.800 kWh</td><td class="num">4.700 kWh</td></tr>
</tbody></table></div>
<p>Quelle: <a href="https://www.co2online.de/energie-sparen/strom-sparen/strom-sparen-stromspartipps/stromverbrauch-im-haushalt/" rel="noopener">co2online, Durchschnittswerte aus dem Stromspiegel</a>, Stand Mai 2025. In einer Wohnung ist der Verbrauch niedriger, dort sind es bei zwei Personen im Schnitt 1.900 kWh. Deinen eigenen Wert findest du auf der letzten Jahresabrechnung.</p>

<h2>Die beste Größe bei 3.000 kWh</h2>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th><th>Autarkie</th></tr></thead>
<tbody>
<tr><td>ohne</td><td class="num">0 €</td><td class="num">–</td><td class="num">39 %</td></tr>
<tr><td>2 kWh</td><td class="num">+1.305 €</td><td class="num">6,5 J.</td><td class="num">62 %</td></tr>
<tr><td>3 kWh</td><td class="num">+1.849 €</td><td class="num">6,7 J.</td><td class="num">71 %</td></tr>
<tr class="hl"><td>4 kWh</td><td class="num">+2.045 €</td><td class="num">7,4 J.</td><td class="num">77 %</td></tr>
<tr><td>5 kWh</td><td class="num">+2.022 €</td><td class="num">8,3 J.</td><td class="num">82 %</td></tr>
<tr><td>6 kWh</td><td class="num">+1.832 €</td><td class="num">9,3 J.</td><td class="num">84 %</td></tr>
<tr><td>8 kWh</td><td class="num">+1.156 €</td><td class="num">11,6 J.</td><td class="num">87 %</td></tr>
<tr><td>10 kWh</td><td class="num">+363 €</td><td class="num">14,0 J.</td><td class="num">89 %</td></tr>
</tbody></table></div>
<p>Die ersten 3 bis 4 kWh bringen am meisten. Sie reichen, um den Abend und einen Teil der Nacht zu überbrücken. Jede kWh darüber kostet wieder 500 €, füllt sich aber nur noch an guten Sommertagen ganz. Ein 10-kWh-Speicher hebt die Autarkie von 77 auf 89 %, lässt dir nach 15 Jahren aber 1.682 € weniger übrig als 4 kWh. Er braucht fast die ganze Lebensdauer, bis er bezahlt ist.</p>
<p>Zum Vergleich: Bei 4.500 kWh ist im selben Haus 6 kWh die beste Größe (+3.165 €, mehr dazu unter <a href="speichergroesse-4500-kwh.html">Speichergröße bei 4.500 kWh</a>). Bei 2.500 kWh bleibt es bei 4 kWh (+1.655 €), bei 3.500 kWh sind es 5 kWh (+2.436 €), bei 6.000 kWh 8 kWh (+4.133 €, mehr unter <a href="speichergroesse-6000-kwh.html">Speichergröße bei 6.000 kWh</a>). Die Faustregel 1 kWh Speicher je 1.000 kWh Verbrauch trifft das gut.</p>

<h2>Größeres Dach, gleicher Speicher</h2>
<p>Auch bei kleinem Verbrauch passt oft eine große PV-Anlage aufs Dach. Am Speicher ändert das fast nichts:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>PV-Anlage</th><th>Beste Größe</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr><td>6 kWp Süd</td><td class="num">4 kWh</td><td class="num">+1.898 €</td><td class="num">7,7 J.</td></tr>
<tr class="hl"><td>9 kWp Süd</td><td class="num">4 kWh</td><td class="num">+2.045 €</td><td class="num">7,4 J.</td></tr>
<tr><td>12 kWp Süd</td><td class="num">5 kWh</td><td class="num">+2.114 €</td><td class="num">8,1 J.</td></tr>
<tr><td>6 kWp Ost-West</td><td class="num">3 kWh</td><td class="num">+1.418 €</td><td class="num">7,7 J.</td></tr>
<tr><td>9 kWp Ost-West</td><td class="num">4 kWh</td><td class="num">+1.646 €</td><td class="num">8,2 J.</td></tr>
</tbody></table></div>
<p>Bei 12 kWp liegen 4 und 5 kWh nur 26 € auseinander. Der Engpass ist der Verbrauch am Abend und in der Nacht. Mehr Module machen im Sommer noch mehr Überschuss, den ein kleiner Haushalt abends nicht verbraucht. Im Winter hilft auch ein großer Speicher wenig: An einem Durchschnittstag im Dezember erzeugt die 9-kWp-Anlage 7,8 kWh, das Haus braucht 9,7 kWh, und der 4-kWh-Speicher wird nur zu gut der Hälfte voll. An einem Durchschnittstag im Juni wird er voll.</p>
<p>Bei Ost-West ist die beste Größe eher 3 bis 4 kWh. Die Anlage liefert morgens und am späten Nachmittag Strom, also dann, wenn ohnehin verbraucht wird. Bei 9 kWp Ost-West liegen 3 kWh (+1.618 €) und 4 kWh (+1.646 €) fast gleichauf. Mehr dazu unter <a href="ost-west-dach-speicher.html">Ost-West-Dach: Braucht es einen Speicher?</a> Auch weiter im Norden bleibt es klein: Ein Paar in Schleswig-Holstein mit 8 kWp Ost-West und 3.000 kWh kommt auf 3 kWh, +1.389 €, bezahlt nach 7,8 Jahren.</p>

<h2>Was die Größe noch verschiebt</h2>
<ul>
<li><b>Der Speicherpreis.</b> Bei 400 € je kWh lohnen sich 5 kWh (+2.522 €), bei 600 € bleiben es 4 kWh (+1.645 €), bei 700 € sind es 3 kWh (+1.249 €, bezahlt nach 9,4 Jahren). Rechne deshalb mit dem Preis aus deinem Angebot. Was üblich ist, steht unter <a href="stromspeicher-preis-pro-kwh.html">Was darf ein Stromspeicher pro kWh kosten?</a></li>
<li><b>Die Einspeisevergütung.</b> Bekäme die Anlage gar keine Vergütung mehr, wären 5 kWh am besten (+3.748 €, bezahlt nach 6,0 Jahren). Das ist eine Annahme zum Durchrechnen. Stand 26.12.2026: Für neue Dachanlagen unter 20 kW ab 2027 hat der Bundestag 7 ct mit höchstens 50 % Einspeisung beschlossen, der Bundesrat hat es am 18.12.2026 passieren lassen, verkündet ist es seit 23.12.2026, die EU-Genehmigung steht noch aus (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>, <a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Geht die Anlage noch 2026 ans Netz, gelten 7,70 ct (<a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html" rel="noopener">Bundesnetzagentur</a>), und es bleibt bei 4 kWh (+1.858 €). Mehr unter <a href="einspeiseverguetung-2027.html">Einspeisevergütung 2027</a>.</li>
<li><b>Tagsüber zu Hause.</b> Der Rechner nutzt für den Haushalt ein typisches Lastprofil mit Spitzen am Morgen und am Abend. Bist du tagsüber viel zu Hause, etwa im Homeoffice oder in Rente, verbrauchst du mehr Solarstrom direkt. Dann bleibt für den Abend weniger übrig, und eher das untere Ende (3 kWh) passt. Wie viel genau, bildet das Modell nicht ab.</li>
<li><b>Ein E-Auto oder eine Wärmepumpe kommt dazu.</b> Dann bist du keine 3.000 kWh mehr. Trag den Strom dafür im Rechner in die eigenen Felder ein. Wie stark ein E-Auto die Größe verschiebt, steht unter <a href="speicher-e-auto.html">Stromspeicher mit E-Auto</a>.</li>
</ul>

<h2>Wann ein Speicher bei 3.000 kWh eher nicht passt</h2>
<ul>
<li><b>Der Speicher ist sehr teuer.</b> Bei 1.000 € je kWh bleiben im Beispiel mit 3 kWh nach 15 Jahren nur +349 €, bei 1.200 € je kWh rechnet sich keine Größe mehr.</li>
<li><b>Das Angebot hat 8 kWh oder mehr.</b> Bei 3.000 kWh holt ein 10-kWh-Speicher seine Kosten im Beispiel gerade so in 15 Jahren rein. Frag nach, warum die Größe so gewählt ist. Gute Gründe sind ein E-Auto oder eine Wärmepumpe, die bald kommen.</li>
<li><b>Du erwartest Unabhängigkeit im Winter.</b> Im Dezember fehlt Solarstrom, kein Speicher kann ihn herzaubern.</li>
</ul>
<p>Was der kostenlose Rechner nicht abbildet: Notstrom, Verschattung und Alterung des Speichers. Dynamische Stromtarife und Modul 3 rechnet <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Der Strompreis bleibt 15 Jahre bei 33 ct. Die Sonnendaten sind ein echtes Wetterjahr (2020) für die Region, kein Wetter für deine Adresse.</p>

<h2>Du hast schon ein Angebot?</h2>
<p>Dein Speicher soll zu deinem Haus passen, auch wenn der Verbrauch klein ist. Ich verdiene nichts daran, ob du 3, 4 oder 10 kWh kaufst. Trag im <a href="../#rechner">Rechner</a> deinen Verbrauch, dein Dach und deinen Speicherpreis ein, dann siehst du die beste Größe für dein Haus. Liegt ein Angebot auf dem Tisch, gibt dir <a href="../pro/">Speicherklar Pro</a> kostenlos eine erste Einschätzung als Ampel: grün, gelb oder rot. Im Bericht steht dann, welche PV-Anlage und welcher Speicher am besten zusammenpassen. Passt dein Angebot, sage ich dir das auch.</p>
""",
"faq": [
 ("Sind 3.000 kWh Strom im Jahr viel?", "Für zwei Personen im Einfamilienhaus ist das normal: Im Schnitt sind es 2.700 kWh, mit elektrischer Warmwasserbereitung 3.200 kWh (co2online, Stromspiegel, Stand Mai 2025). Für eine Person ist es viel (Schnitt 1.800 kWh), für vier Personen wenig (Schnitt 3.800 kWh)."),
 ("Wie groß sollte ein Stromspeicher bei 3.000 kWh im Jahr sein?", "Im Beispiel mit 9 kWp Süd, 500 € je kWh Speicherpreis, 33 ct Strompreis und 7 ct Einspeisevergütung mit höchstens 50 % Einspeisung (EEG 2027) rechnen sich 4 kWh am besten: +2.045 € nach 15 Jahren, bezahlt nach 7,4 Jahren. 3 und 5 kWh liegen knapp dahinter."),
 ("Lohnt sich ein Speicher bei kleinem Verbrauch überhaupt?", "Im Beispiel ja, wenn er klein bleibt. Schon 2 kWh bringen nach 15 Jahren +1.305 €. Ein 10-kWh-Speicher bringt bei 3.000 kWh nur noch +363 €, bei Speicherpreisen ab rund 1.200 € je kWh rechnet sich keine Größe mehr."),
 ("Brauche ich bei 3.000 kWh und Ost-West-Dach einen kleineren Speicher?", "Etwas kleiner. Mit 9 kWp Ost-West liegen 3 und 4 kWh fast gleichauf (+1.618 € und +1.646 €), mit 6 kWp Ost-West sind 3 kWh am besten (+1.418 €)."),
],
},
{
"slug": "speichergroesse-6000-kwh",
"kennzahl": {"v": "8 kWh", "t": "rechnen sich bei 6.000 kWh im Jahr und Süddach am besten"},
"related": ["speichergroesse-4500-kwh", "speicher-e-auto", "stromspeicher-preis-pro-kwh"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße bei 6.000 kWh Verbrauch", "caption": "9 kWp Süd, 35°, Ruhrgebiet, Speicher 500 €/kWh, Strom 33 ct/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. Gesamtverbrauch jeweils 6.000 kWh im Jahr. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "6.000 kWh Haushalt", "p": {"cons": 6000}}, {"label": "4.500 Haushalt + 1.500 E-Auto abends", "p": {"cons": 4500, "ev": 1500, "evTime": "eve"}}, {"label": "3.500 Haushalt + 2.500 Wärmepumpe", "p": {"cons": 3500, "hp": 2500}}]},
"title": "Welche Speichergröße bei 6.000 kWh Verbrauch?",
"seo_title": "Stromspeicher bei 6.000 kWh: 8 kWh reichen",
"h1": "Welche Speichergröße bei 6.000 kWh Verbrauch?",
"desc": "Bei 6.000 kWh im Jahr rechnet sich ein Speicher mit 8 kWh am besten: +4.133 € nach 15 Jahren. Mit E-Auto, Wärmepumpe, Ost-West und Preis je kWh.",
"date": "2026-12-14",
"updated": "2026-12-26",
"lead": "Bei 6.000 kWh im Jahr rechnet sich im Beispiel ein Stromspeicher mit 8 kWh nutzbarer Kapazität am besten, 7 kWh liegen nur 23 € dahinter. Ob es eher 6 oder 9 kWh werden, hängt daran, was die 6.000 kWh verbraucht: Haushalt, E-Auto oder Wärmepumpe.",
"body": """
<p>6.000 kWh im Jahr verbraucht zum Beispiel eine große Familie, ein Haus mit Einliegerwohnung oder ein Haushalt, in dem E-Auto oder Wärmepumpe schon mitzählen. Gerechnet hab ich mit meinem Standard-Haus: Ruhrgebiet, 9 kWp auf einem Süddach mit 35° Neigung, Speicher 500 € je kWh inklusive Einbau, Strompreis 33 ct, Einspeisevergütung 7 ct mit höchstens 50 % Einspeisung (EEG 2027), 15 Jahre Nutzung.</p>

<h2>Die beste Größe bei 6.000 kWh</h2>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th><th>Autarkie</th></tr></thead>
<tbody>
<tr><td>ohne</td><td class="num">0 €</td><td class="num">–</td><td class="num">33 %</td></tr>
<tr><td>4 kWh</td><td class="num">+3.075 €</td><td class="num">5,9 J.</td><td class="num">56 %</td></tr>
<tr><td>6 kWh</td><td class="num">+3.935 €</td><td class="num">6,5 J.</td><td class="num">65 %</td></tr>
<tr><td>7 kWh</td><td class="num">+4.110 €</td><td class="num">6,9 J.</td><td class="num">68 %</td></tr>
<tr class="hl"><td>8 kWh</td><td class="num">+4.133 €</td><td class="num">7,4 J.</td><td class="num">70 %</td></tr>
<tr><td>10 kWh</td><td class="num">+3.872 €</td><td class="num">8,5 J.</td><td class="num">73 %</td></tr>
<tr><td>12 kWh</td><td class="num">+3.277 €</td><td class="num">9,7 J.</td><td class="num">75 %</td></tr>
<tr><td>15 kWh</td><td class="num">+2.105 €</td><td class="num">11,7 J.</td><td class="num">76 %</td></tr>
</tbody></table></div>
<p>7 und 8 kWh sind praktisch gleich gut. Darüber wird es langsam schlechter: 10 kWh lassen dir nach 15 Jahren 261 € weniger übrig als 8 kWh, 12 kWh schon 856 € weniger. Die Autarkie steigt von 8 auf 12 kWh nur noch um 5 Prozentpunkte.</p>
<p>Im Sommer passt ein 8-kWh-Speicher gut. An einem Durchschnittstag im Juni erzeugt die Anlage 37,7 kWh, das Haus braucht 13,6 kWh, und der Speicher wird fast ganz voll. Im Dezember erzeugt sie an einem Durchschnittstag 7,8 kWh, das Haus braucht 19,4 kWh. Dann füllt sich der Speicher im Schnitt nur zu rund einem Drittel. Mehr Kapazität hilft im Winter also kaum.</p>
<p>Zum Vergleich im selben Haus: Bei 4.500 kWh sind 6 kWh am besten (+3.165 €, mehr unter <a href="speichergroesse-4500-kwh.html">Speichergröße bei 4.500 kWh</a>), bei 3.000 kWh sind es 4 kWh (+2.045 €, siehe <a href="speichergroesse-3000-kwh.html">Speichergröße bei 3.000 kWh</a>). Die Faustregel 1 bis 1,5 kWh Speicher je 1.000 kWh Verbrauch passt auch hier. Was ChatGPT und andere KIs bei 6.000 kWh empfehlen, steht unter <a href="speichergroesse-ki-chatgpt.html">Speichergröße mit ChatGPT berechnen</a>.</p>

<h2>Was steckt in deinen 6.000 kWh?</h2>
<p>Für den Speicher zählt, wann der Strom gebraucht wird. Ich habe fünf Häuser mit je 6.000 kWh im Jahr gerechnet, alle mit 9 kWp Süd:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Verbrauch</th><th>Beste Größe</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr class="hl"><td>6.000 kWh Haushalt</td><td class="num">8 kWh</td><td class="num">+4.133 €</td><td class="num">7,4 J.</td></tr>
<tr><td>4.500 Haushalt + 1.500 E-Auto, lädt abends</td><td class="num">9 kWh</td><td class="num">+4.354 €</td><td class="num">7,6 J.</td></tr>
<tr><td>4.500 Haushalt + 1.500 E-Auto, lädt tagsüber</td><td class="num">6 kWh</td><td class="num">+3.799 €</td><td class="num">6,6 J.</td></tr>
<tr><td>3.500 Haushalt + 2.500 Wärmepumpe</td><td class="num">6 kWh</td><td class="num">+2.290 €</td><td class="num">8,5 J.</td></tr>
<tr><td>3.000 Haushalt + 3.000 Wärmepumpe</td><td class="num">5 kWh</td><td class="num">+1.953 €</td><td class="num">8,4 J.</td></tr>
</tbody></table></div>
<p>Lädt das E-Auto abends (im Rechner 18 bis 23 Uhr), braucht es Strom, wenn die Sonne weg ist. Dann lohnt sich etwas mehr Speicher. Lädt es tagsüber, nimmt es den Solarstrom direkt, und 6 kWh reichen. Mehr dazu unter <a href="speicher-e-auto.html">Stromspeicher mit E-Auto</a>.</p>
<p>Bei der Wärmepumpe ist es umgekehrt. Sie braucht ihren Strom vor allem von November bis März, wenn die Anlage wenig liefert. Im Sommer, wenn der Speicher voll wird, läuft sie kaum. Deshalb ist bei 6.000 kWh mit Wärmepumpe die beste Größe kleiner, und der Speicher bringt deutlich weniger Plus. Im Rechner gibt es dafür das Feld „Wärmepumpe pro Jahr“. Wie sich ihr Verbrauch über Monate und Stunden verteilt, habe ich an rund <a href="stromspeicher-rechner-test-echte-daten.html#dreissig-haeuser">30 gemessenen Häusern mit Wärmepumpe</a> abgelesen (WPuQ, ISFH Hameln, 2019–2020). Dein Haus kann davon abweichen.</p>

<h2>Dach, Preis und Einspeisevergütung</h2>
<div class="tablewrap"><table class="fit">
<thead><tr><th>PV-Anlage</th><th>Beste Größe</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr><td>6 kWp Süd</td><td class="num">7 kWh</td><td class="num">+3.514 €</td><td class="num">7,5 J.</td></tr>
<tr class="hl"><td>9 kWp Süd</td><td class="num">8 kWh</td><td class="num">+4.133 €</td><td class="num">7,4 J.</td></tr>
<tr><td>12 kWp Süd</td><td class="num">8 kWh</td><td class="num">+4.430 €</td><td class="num">7,1 J.</td></tr>
<tr><td>15 kWp Süd</td><td class="num">8 kWh</td><td class="num">+4.582 €</td><td class="num">7,0 J.</td></tr>
<tr><td>9 kWp Ost-West</td><td class="num">6 kWh</td><td class="num">+3.163 €</td><td class="num">7,3 J.</td></tr>
<tr><td>12 kWp Ost-West</td><td class="num">6 kWh</td><td class="num">+3.552 €</td><td class="num">6,9 J.</td></tr>
</tbody></table></div>
<p>Ab 9 kWp Süd bleibt es bei 8 kWh, auch mit 15 kWp. Mehr Module bringen im Sommer noch mehr Überschuss, den das Haus nachts nicht braucht. Bei Ost-West reichen 6 kWh, weil die Anlage morgens und am späten Nachmittag liefert, wenn ohnehin verbraucht wird (mehr unter <a href="ost-west-dach-speicher.html">Ost-West-Dach: Braucht es einen Speicher?</a>).</p>
<ul>
<li><b>Der Speicherpreis.</b> Bei 400 € je kWh sind es 9 kWh (+4.943 €), bei 600 € 7 kWh (+3.410 €), bei 700 € 6 kWh (+2.735 €, bezahlt nach 9,1 Jahren). Bei 1.000 € je kWh rechnen sich nur noch 5 kWh mit +1.082 €. Was üblich ist, steht unter <a href="stromspeicher-preis-pro-kwh.html">Was darf ein Stromspeicher pro kWh kosten?</a></li>
<li><b>Die Einspeisevergütung.</b> Stand 26.12.2026: Für neue Dachanlagen unter 20 kW ab 2027 hat der Bundestag am 10.12.2026 7 ct beschlossen, mit höchstens 50 % Einspeiseleistung bis zum Smart Meter mit Steuerbox. Der Bundesrat hat es am 18.12.2026 passieren lassen, verkündet ist es seit 23.12.2026, die Zustimmung der EU steht noch aus (<a href="https://www.recht.bund.de/bgbl/1/2026/426/VO.html" rel="noopener">BGBl. 2026 I Nr. 426</a>, <a href="https://www.bundestag.de/presse/hib/kurzmeldungen-1244174" rel="noopener">Bundestag</a>, <a href="https://dserver.bundestag.de/btd/21/096/2109691.pdf" rel="noopener">Drucksache 21/9691</a>). Damit rechne ich oben. Geht die Anlage noch bis 31.12.2026 ans Netz, gelten 7,70 ct (<a href="https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/start.html" rel="noopener">Bundesnetzagentur</a>), und es bleibt bei 8 kWh: +3.787 €, bezahlt nach 7,7 Jahren. Bekäme die Anlage gar keine Vergütung, wären 9 kWh am besten (+7.006 €). Das ist nur eine Annahme zum Durchrechnen. Mehr unter <a href="einspeiseverguetung-2027.html">Einspeisevergütung 2027</a>.</li>
</ul>

<h2>Wann ein großer Speicher bei 6.000 kWh eher nicht passt</h2>
<ul>
<li><b>Ein großer Teil ist Wärmepumpe.</b> Dann verbrauchst du viel im Winter, wenn kaum Sonne da ist. Im Beispiel sind mit 3.000 kWh Wärmepumpe 5 kWh am besten, ein 10-kWh-Speicher bringt dort nur noch +1.174 €.</li>
<li><b>Das Angebot hat 12 kWh oder mehr.</b> Bei reinem Haushaltsstrom bleiben mit 12 kWh im Beispiel 856 € weniger übrig als mit 8 kWh, mit 15 kWh 2.028 € weniger. Frag nach, warum die Größe so gewählt ist. Ein guter Grund ist ein E-Auto, das abends lädt und bald kommt.</li>
<li><b>Der Speicher ist teuer.</b> Ab etwa 1.000 € je kWh bleibt im Beispiel nur ein kleiner Speicher mit 5 kWh übrig, und das Plus schrumpft auf +1.082 €.</li>
<li><b>Du bist tagsüber viel zu Hause.</b> Der Rechner nutzt für den Haushalt ein typisches Lastprofil mit Spitzen morgens und abends. Wer im Homeoffice arbeitet, verbraucht mehr Solarstrom direkt. Dann passt eher eine kleinere Größe. Wie viel kleiner, bildet das Modell nicht ab.</li>
</ul>
<p>Was der kostenlose Rechner nicht abbildet: Notstrom, Verschattung und Alterung des Speichers. Dynamische Stromtarife und Modul 3 rechnet <a href="../pro/">Speicherklar Pro</a> in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Der Strompreis bleibt 15 Jahre bei 33 ct. Die Sonnendaten sind ein echtes Wetterjahr (2020) für die Region, kein Wetter für deine Adresse.</p>

<h2>Rechne dein Haus</h2>
<p>Dein Speicher soll zu deinem Haus passen: zu deinem Verbrauch, deinem Dach und auch zum November. Ich verdiene nichts daran, ob du 6, 8 oder 12 kWh kaufst. Trag im <a href="../#rechner">Rechner</a> Haushaltsstrom, E-Auto und Wärmepumpe getrennt ein, dazu dein Dach und deinen Speicherpreis. Dann siehst du die beste Größe für dein Haus. Liegt schon ein Angebot auf dem Tisch, gibt dir <a href="../pro/">Speicherklar Pro</a> kostenlos eine erste Einschätzung als Ampel. Im Bericht steht dann, welche PV-Anlage und welcher Speicher am besten zusammenpassen. Passt dein Angebot, sage ich dir das auch.</p>
""",
"faq": [
 ("Wie groß sollte ein Stromspeicher bei 6.000 kWh im Jahr sein?", "Im Beispiel mit 9 kWp Süd, 500 € je kWh Speicherpreis, 33 ct Strompreis und 7 ct Einspeisevergütung mit höchstens 50 % Einspeisung (EEG 2027) rechnen sich 8 kWh am besten: +4.133 € nach 15 Jahren, bezahlt nach 7,4 Jahren. 7 kWh sind praktisch gleich gut."),
 ("Brauche ich bei 6.000 kWh mit Wärmepumpe einen größeren Speicher?", "Eher einen kleineren. Die Wärmepumpe braucht ihren Strom vor allem im Winter, wenn wenig Sonne da ist. Bei 3.500 kWh Haushalt und 2.500 kWh Wärmepumpe sind im Beispiel 6 kWh am besten (+2.290 €), bei je 3.000 kWh sind es 5 kWh."),
 ("Lohnt sich bei 6.000 kWh ein 10-kWh-Speicher?", "Im Beispiel ja, aber 8 kWh lohnen sich mehr: 10 kWh bringen nach 15 Jahren +3.872 €, 8 kWh +4.133 €. Lädt ein E-Auto abends, liegen 9 und 10 kWh vorn (+4.354 € und +4.321 €)."),
],
},
{
"slug": "speichergroesse-ki-chatgpt",
"kennzahl": {"v": "−871 €", "t": "bringt im Test das 10-kWh-Angebot nach 15 Jahren. Alle vier KIs raten davon ab"},
"related": ["pv-angebot-pruefen", "speichergroesse-4500-kwh", "stromspeicher-rechner-test-echte-daten"],
"title": "Speichergröße mit ChatGPT berechnen: Wie gut liegt die KI?",
"seo_title": "Speichergröße mit ChatGPT: 4 KIs im Test",
"h1": "Speichergröße mit ChatGPT berechnen: Wie gut liegt die KI?",
"desc": "Ich habe ChatGPT, Claude, Gemini und Copilot nach der Speichergröße gefragt. Beim Standard-Haus liegen alle nah dran, bei Ost-West und E-Auto nicht immer.",
"date": "2026-12-21",
"lead": "Bei einem normalen Haus mit Süddach liegen ChatGPT, Claude, Gemini und Copilot mit ihrer Speichergröße nah an meiner Rechnung, höchstens 171 € nach 15 Jahren daneben. Größer werden die Abstände bei Ost-West-Dach und E-Auto, und die Euro-Werte der KIs gehen weit auseinander.",
"body": """
<p>Viele fragen inzwischen erst eine KI, bevor sie einen Rechner öffnen. Ich wollte wissen, wie gut das klappt. Am 19.12.2026 habe ich vier KIs dieselben sieben Fragen gestellt: ChatGPT, Claude, Gemini und Microsoft Copilot, jeweils in der Web-Version. Welches Modell dahinter lief, zeigten die Seiten nicht an. Jede Empfehlung habe ich dann mit meinem Rechner durchgerechnet.</p>
<p>Die Grundfrage lautete so: „Ich plane eine PV-Anlage in Essen: 9 kWp, Süddach, 35 Grad Neigung. Wir verbrauchen 4.500 kWh Strom im Jahr. Ein Speicher kostet etwa 500 € pro kWh inklusive Einbau, Strom kostet 33 ct/kWh, die Einspeisevergütung ist 7,7 ct/kWh. Der Speicher soll 15 Jahre halten. Wie groß sollte mein Stromspeicher sein?“ In den anderen Fragen habe ich nur den Verbrauch, das Dach oder den Zusatz geändert. Gerechnet ist mit denselben Werten im Rechner: Ruhrgebiet, 9 kWp, 35°, 500 € je kWh, 33 ct, 7,70 ct, 15 Jahre. Der Rechner startet seit 25.12.2026 mit dem EEG 2027 (7 ct, höchstens 50 % Einspeisung); für den Vergleich mit den KIs bleibt es hier bei den 7,70 ct aus der Frage.</p>

<h2>Was die KIs empfehlen</h2>
<p>In der Spalte Rechner steht die beste Größe in kWh. Bei jeder KI steht oben ihre Empfehlung in kWh und darunter, wie viele Euro sie nach 15 Jahren weniger übrig lässt als die beste Größe.</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Haus</th><th>Rechner</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th><th>Copilot</th></tr></thead>
<tbody>
<tr><td>3.000 kWh</td><td class="num">4</td><td class="num">4<br>0</td><td class="num">5<br>−40</td><td class="num">5<br>−40</td><td class="num">3<br>−171</td></tr>
<tr class="hl"><td>4.500 kWh</td><td class="num">6</td><td class="num">6<br>0</td><td class="num">6<br>0</td><td class="num">7<br>−84</td><td class="num">5<br>−69</td></tr>
<tr><td>6.000 kWh</td><td class="num">8</td><td class="num">8<br>0</td><td class="num">8<br>0</td><td class="num">9<br>−107</td><td class="num">6<br>−153</td></tr>
<tr><td>Ost-West, 4.500 kWh</td><td class="num">5</td><td class="num">5<br>0</td><td class="num">4<br>−48</td><td class="num">7<br>−449</td><td class="num">4<br>−48</td></tr>
<tr><td>4.500 kWh + E-Auto 2.500 kWh, lädt abends</td><td class="num">10</td><td class="num">6<br>−928</td><td class="num">9<br>−90</td><td class="num">8<br>−275</td><td class="num">8<br>−275</td></tr>
<tr><td>4.500 kWh + Wärmepumpe 3.500 kWh</td><td class="num">7</td><td class="num">6<br>−65</td><td class="num">7<br>0</td><td class="num">6<br>−65</td><td class="num">6<br>−65</td></tr>
</tbody></table></div>
<p>Bei den drei Süddach-Häusern liegen alle nah dran. Das hat einen einfachen Grund: Rund um die beste Größe ändert sich das Ergebnis kaum. Bei 4.500 kWh trennen 5, 6 und 7 kWh nach 15 Jahren weniger als 90 €. Copilot nennt selbst die Faustregel 1 kWh je 1.000 kWh Verbrauch und liegt damit meist 1 bis 2 kWh unter der besten Größe. Gemini liegt meist 1 kWh darüber.</p>
<p>Bei Ost-West empfiehlt Gemini 7 kWh, weil der Überschuss breiter über den Tag verteilt sei. Mein Rechner kommt auf 5 kWh: Die Anlage liefert morgens und abends, wenn das Haus ohnehin verbraucht, und der Speicher hat weniger zu tun. 7 kWh lassen hier 449 € weniger übrig. Beim E-Auto nimmt ChatGPT an, dass es an drei Abenden pro Woche lädt, und nennt selbst 10 bis 12 kWh für tägliches Laden. Mein Rechner verteilt die 2.500 kWh gleichmäßig auf jeden Abend. Die −928 € gelten also nur, wenn das Auto wirklich täglich lädt. Wie oft dein Auto lädt, weißt nur du.</p>
<p>Ein Hinweis zu Claude: Die Fragen 4 bis 7 standen im selben Chat wie die ersten drei. Claude kannte da also schon die Antworten auf die Süddach-Häuser.</p>

<h2>Das Angebot: Alle vier raten ab</h2>
<p>Die siebte Frage: 3.000 kWh Verbrauch, und der Installateur bietet 10 kWh Speicher für 6.000 € an. Ist das sinnvoll?</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Speicher</th><th>Preis</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr><td>Angebot: 10 kWh</td><td class="num">6.000 €</td><td class="num">−871 €</td><td class="num">17,5 J.</td></tr>
<tr class="hl"><td>4 kWh</td><td class="num">2.000 €</td><td class="num">+1.858 €</td><td class="num">7,8 J.</td></tr>
</tbody></table></div>
<p>Alle vier KIs raten von den 10 kWh ab und schlagen 3 bis 5 kWh vor. Das ist richtig. Laut Rechner holt der 10-kWh-Speicher in 15 Jahren seine Kosten nicht herein, 4 kWh lassen dir 2.729 € mehr übrig. ChatGPT merkt zusätzlich an, dass 600 € je kWh über üblichen Preisen liegen.</p>
<p>Bei den Euro-Werten gehen die Antworten weit auseinander. Claude schätzt das Angebot auf etwa −140 €, mit Alterung auf −720 €. Mein Rechner kommt auf −871 €. Bei den Süddach-Häusern nennt Claude für 15 Jahre eher zu hohe Gewinne, etwa 2.200 bis 2.800 € für 5 kWh bei 3.000 kWh, mein Rechner kommt auf +1.818 €. ChatGPT liegt eher darunter, etwa 2.365 € statt 2.899 € bei 4.500 kWh. Es beruft sich auf Daten des Unabhängigkeitsrechners der HTW Berlin. Gemini und Copilot nennen kaum Euro-Beträge. Wer nur eine KI fragt, weiß nicht, welcher Betrag stimmt.</p>

<h2>Was eine KI-Antwort nicht weiß</h2>
<ul>
<li><b>Dein Wetter.</b> Keine KI hat gesagt, mit welchen Wetterdaten für Essen sie rechnet. ChatGPT schreibt selbst, dass es nicht standortgenau rechnet. Mein Rechner nimmt Sonnendaten der Region, Speicherklar Pro das Stundenwetter deines PLZ-Gebiets aus zehn echten Jahren (2014 bis 2023).</li>
<li><b>Dein Angebot.</b> Eine KI rechnet mit den Zahlen, die du ihr gibst. Steckt im Speicherpreis ein Wechselrichter, oder fehlt ein Preis, merkt sie das nur, wenn du es sagst.</li>
<li><b>Die Größe der PV-Anlage.</b> Alle Fragen gingen von 9 kWp aus, und keine KI hat eine andere Anlagengröße vorgeschlagen. Ob mehr Module sich lohnen, bleibt offen.</li>
<li><b>Den Verlauf.</b> Dieselbe Frage kann im nächsten Chat eine andere Antwort bekommen. Den Rechenweg zeigen die KIs meist nicht.</li>
</ul>
<p>Mein Rechner hat auch Grenzen. Er bildet Notstrom, Verschattung und Alterung des Speichers nicht ab. Dynamische Stromtarife und Modul 3 rechnet Speicherklar Pro in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>. Der Strompreis bleibt 15 Jahre bei 33 ct, das Wetter ist ein echtes Jahr (2020) für die Region. Wie gut er echte Häuser trifft, habe ich an 30 gemessenen Häusern und meiner eigenen Anlage geprüft: <a href="stromspeicher-rechner-test-echte-daten.html">Stromspeicher-Rechner im Test mit echten Daten</a>.</p>

<h2>Wann die KI-Antwort eher nicht reicht</h2>
<ul>
<li><b>Dein Dach zeigt nach Osten und Westen.</b> Hier lag eine KI 2 kWh zu groß.</li>
<li><b>Ein E-Auto lädt abends.</b> Die Antworten reichten von 6 bis 9 kWh, die beste Größe laut Rechner ist 10 kWh. Wie oft du lädst, verschiebt das Ergebnis stark.</li>
<li><b>Du hast schon ein Angebot.</b> Ob eine KI richtig abrät, hängt an den Zahlen, die du eintippst. Bei Gesamtpreisen für PV-Anlage und Speicher wird es schnell unübersichtlich.</li>
</ul>
<p>Für eine erste Größe bei einem normalen Haus mit Süddach war die KI-Antwort im Test brauchbar. Teurer wird ein Fehler beim Angebot, weil es um mehrere Tausend Euro geht.</p>

<h2>Rechne nach, bevor du unterschreibst</h2>
<p>Dein Speicher soll zu deinem Haus passen, und du willst vor der Unterschrift sicher sein. Ich verdiene nichts daran, welche Größe du kaufst, und mein Rechenweg ist offen. Trag im <a href="../#rechner">Rechner</a> deinen Verbrauch, dein Dach und deinen Speicherpreis ein, dann siehst du die beste Größe und was sie nach 15 Jahren bringt. Liegt schon ein Angebot auf dem Tisch, gibt dir <a href="../pro/">Speicherklar Pro</a> kostenlos eine erste Einschätzung als Ampel, auch zum Preis. Im Bericht steht dann, welche PV-Anlage und welcher Speicher am besten zusammenpassen. Passt dein Angebot, sage ich dir das auch.</p>
""",
"faq": [
 ("Kann ChatGPT die richtige Speichergröße berechnen?", "Im Test vom 19.12.2026 hat ChatGPT bei 3.000, 4.500 und 6.000 kWh mit Süddach dieselbe Größe genannt wie mein Rechner (4, 6 und 8 kWh). Die Euro-Werte lagen darunter. Beim E-Auto hing die Antwort an der angenommenen Zahl der Ladeabende."),
 ("Welche KI liegt bei der Speichergröße am besten?", "In sieben Fragen lag keine KI immer richtig. ChatGPT und Claude trafen bei Süddach die beste Größe, Copilot lag meist 1 bis 2 kWh darunter, Gemini meist 1 kWh darüber. Der größte Abstand war Gemini bei Ost-West mit 449 € weniger nach 15 Jahren."),
 ("Erkennt eine KI ein zu großes Speicher-Angebot?", "Im Test ja: Alle vier rieten von 10 kWh für 6.000 € bei 3.000 kWh Verbrauch ab. Laut Rechner bringt das Angebot nach 15 Jahren −871 €, 4 kWh bringen +1.858 €. Die Euro-Werte der KIs lagen aber weit auseinander."),
],
},
{
"slug": "strompreis-speicher",
"kennzahl": {"v": "7 kWh", "t": "rechnen sich bei 40,3 ct Strompreis am besten, bei 33 ct sind es 6"},
"related": ["stromsteuer-stromspeicher", "stromspeicher-lohnt-sich-2027", "dynamischer-stromtarif-speicher"],
"chart": {"kind": "sweep", "title": "Gewinn nach 15 Jahren je Speichergröße bei drei Strompreisen", "caption": "9 kWp Süd, 35°, Ruhrgebiet, 4.500 kWh, Speicher 500 €/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre. 40,3 ct: Neuverträge laut BDEW, Stand 15.12.2026. 30,68 ct: 33 ct mit voll weitergegebener Stromsteuer-Senkung. Der Punkt markiert die wirtschaftlichste Größe.",
  "series": [{"label": "30,68 ct", "p": {"price": 30.68}}, {"label": "33 ct (Startwert im Rechner)", "p": {}}, {"label": "40,3 ct", "p": {"price": 40.3}}]},
"title": "Lohnt sich ein Speicher mehr, wenn der Strompreis steigt?",
"seo_title": "Strompreis steigt: Lohnt sich Speicher mehr?",
"h1": "Lohnt sich ein Speicher mehr, wenn der Strompreis steigt?",
"desc": "Ja, aber er wird kaum größer. Bei 40,3 statt 33 ct bringt der Speicher im Beispiel +5.081 € statt +3.165 €, die beste Größe steigt von 6 auf 7 kWh.",
"date": "2026-12-28",
"lead": "Ja. Je teurer der Strom aus dem Netz, desto mehr spart jede kWh aus dem Speicher. Bei 40,3 statt 33 ct bleiben im Beispiel nach 15 Jahren +5.081 € statt +3.165 € übrig. Die beste Größe wächst dabei nur von 6 auf 7 kWh.",
"body": """
<p>Gerechnet hab ich mit meinem Standard-Haus: Ruhrgebiet, 9 kWp auf einem Süddach mit 35° Neigung, 4.500 kWh Verbrauch im Jahr, Speicher 500 € je kWh inklusive Einbau, 15 Jahre Nutzung. Für die Einspeisung gilt das EEG 2027: 7 ct je kWh und höchstens 50 % der Leistung, bis Smart Meter und Steuerbox eingebaut sind. Geändert habe ich nur den Strompreis.</p>

<h2>Was Strom gerade kostet</h2>
<p>Mein Rechner startet mit 33 ct je kWh. Laut BDEW lag der Strompreis für Haushalte 2026 im Schnitt bei 37,3 ct (3.500 kWh im Jahr, vorläufiger Wert, <a href="https://www.bdew.de/media/documents/BDEW_Strompreisanalyse_102026_1.pdf" rel="noopener">BDEW-Strompreisanalyse Oktober 2026</a>). Wer jetzt einen neuen Vertrag abschließt, zahlt im Schnitt 40,3 ct, 3,1 ct mehr als zu Jahresbeginn (Stand 15.12.2026, <a href="https://www.bdew.de/media/documents/BDEW_Quick_Check_Gas_und_Strompreise_261222_1.pdf" rel="noopener">BDEW Quick-Check vom 22.12.2026</a>).</p>
<p>In die andere Richtung wirkt die Stromsteuer. Sie sinkt ab 01.01.2027 aufs EU-Minimum, befristet auf 2027 (verkündet am 21.12.2026, BGBl. 2026 I Nr. 393). Gibt dein Versorger das voll weiter, wird Strom um 2,32 ct je kWh billiger. Ob die Senkung über 2027 hinaus gilt, ist noch nicht beschlossen. Mehr dazu unter <a href="stromsteuer-stromspeicher.html">Stromsteuer sinkt 2027</a>.</p>

<h2>Die beste Größe je Strompreis</h2>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Strompreis</th><th>Beste Größe</th><th>Plus nach 15 J.</th><th>Bezahlt nach</th></tr></thead>
<tbody>
<tr><td>28 ct</td><td class="num">5 kWh</td><td class="num">+1.918 €</td><td class="num">8,5 J.</td></tr>
<tr><td>30,68 ct</td><td class="num">6 kWh</td><td class="num">+2.574 €</td><td class="num">8,1 J.</td></tr>
<tr><td>33 ct</td><td class="num">6 kWh</td><td class="num">+3.165 €</td><td class="num">7,3 J.</td></tr>
<tr><td>37,3 ct</td><td class="num">7 kWh</td><td class="num">+4.266 €</td><td class="num">6,8 J.</td></tr>
<tr class="hl"><td>40,3 ct</td><td class="num">7 kWh</td><td class="num">+5.081 €</td><td class="num">6,1 J.</td></tr>
<tr><td>45 ct</td><td class="num">8 kWh</td><td class="num">+6.365 €</td><td class="num">5,8 J.</td></tr>
</tbody></table></div>
<p>Zwischen 33 und 40,3 ct wächst das Plus um fast 2.000 €. Der Speicher hat dabei dieselbe Arbeit: Er spart in beiden Fällen gleich viele kWh aus dem Netz, nur ist jede davon mehr wert. Ein 6-kWh-Speicher spart im Jahr 411 € bei 33 ct und 535 € bei 40,3 ct.</p>
<p>Die beste Größe wandert dagegen langsam. Bei 40,3 ct liegen 6, 7 und 8 kWh nur 58 € auseinander (+5.023 €, +5.081 €, +5.024 €). Wer 6 kWh plant, liegt also auch bei teurerem Strom richtig. Ein 10-kWh-Speicher bringt bei 40,3 ct +4.569 €, also 512 € weniger als 7 kWh. Bei 33 ct sind es +2.363 €, 802 € weniger als 6 kWh.</p>

<h2>Und wenn der Strom jedes Jahr teurer wird?</h2>
<p>Der Rechner nimmt einen festen Preis für alle 15 Jahre. Weil er ohne Zinsen rechnet, kommt bei einem steigenden Preis dasselbe heraus wie mit dem Mittelwert über die 15 Jahre. Zwei Beispiele, beide mit 33 ct im ersten Jahr:</p>
<div class="tablewrap"><table class="fit">
<thead><tr><th>Preis steigt jährlich</th><th>Im 15. Jahr</th><th>Mittel</th><th>Beste Größe</th><th>Plus nach 15 J.</th></tr></thead>
<tbody>
<tr><td>gar nicht</td><td class="num">33 ct</td><td class="num">33 ct</td><td class="num">6 kWh</td><td class="num">+3.165 €</td></tr>
<tr class="hl"><td>um 2 %</td><td class="num">43,5 ct</td><td class="num">38,1 ct</td><td class="num">7 kWh</td><td class="num">+4.468 €</td></tr>
<tr><td>um 3 %</td><td class="num">49,9 ct</td><td class="num">40,9 ct</td><td class="num">7 kWh</td><td class="num">+5.249 €</td></tr>
</tbody></table></div>
<p>Wie sich der Strompreis in 15 Jahren entwickelt, weiß niemand. Die 2 und 3 % sind Annahmen zum Durchrechnen. Trag im Rechner einfach den Mittelwert ein, mit dem du rechnen willst.</p>

<h2>Was der Strompreis sonst verschiebt</h2>
<ul>
<li><b>Großer Verbrauch.</b> Bei 6.000 kWh sind es bei 33 ct 8 kWh (+4.133 €), bei 40,3 ct 9 kWh (+6.588 €). 8 und 10 kWh liegen höchstens 75 € dahinter. Mehr unter <a href="speichergroesse-6000-kwh.html">Speichergröße bei 6.000 kWh</a>.</li>
<li><b>Kleiner Verbrauch.</b> Bei 3.000 kWh sind es bei 33 ct 4 kWh (+2.045 €), bei 40,3 ct 5 kWh (+3.404 €). Ein 10-kWh-Speicher bleibt hier auch bei teurem Strom weit hinten (+1.989 €).</li>
<li><b>Anlage noch 2026 am Netz.</b> Mit 7,70 ct und ohne 50-%-Grenze sind es bei 40,3 ct ebenfalls 7 kWh, +4.799 €.</li>
</ul>

<h2>Wann ein größerer Speicher trotz teurem Strom eher nicht passt</h2>
<ul>
<li><b>Du hast einen dynamischen Stromtarif.</b> Dann zählt, wann du Strom kaufst. Das bildet der kostenlose Rechner nicht ab. Speicherklar Pro rechnet dynamische Tarife und Modul 3 in einem eigenen Abschnitt, mehr unter <a href="dynamischer-stromtarif-speicher.html">Dynamischer Stromtarif mit Speicher</a>.</li>
<li><b>Der Speicher ist teuer.</b> Der Speicherpreis wiegt schwerer als ein paar Cent beim Strom. Was üblich ist, steht unter <a href="stromspeicher-preis-pro-kwh.html">Was darf ein Stromspeicher pro kWh kosten?</a></li>
<li><b>Ein großer Teil deines Verbrauchs ist Wärmepumpe.</b> Sie braucht ihren Strom vor allem im Winter, wenn der Speicher kaum voll wird. Teurer Strom ändert daran nichts. Trag die Wärmepumpe im Rechner getrennt ein.</li>
</ul>
<p>Was der kostenlose Rechner außerdem nicht abbildet: Notstrom, Verschattung, Alterung des Speichers und Zinsen. Die Sonnendaten sind ein echtes Wetterjahr (2020) für die Region, kein Wetter für deine Adresse.</p>

<h2>Rechne mit deinem Strompreis</h2>
<p>Dein Speicher soll zu deinem Haus passen, auch wenn sich der Strompreis ändert. Ich verdiene nichts daran, ob du 6, 7 oder 10 kWh kaufst. Trag im <a href="../#rechner">Rechner</a> unter „Annahmen anpassen“ deinen eigenen Strompreis ein, dazu Verbrauch, Dach und Speicherpreis. Dann siehst du die beste Größe für dein Haus. Liegt schon ein Angebot auf dem Tisch, gibt dir <a href="../pro/">Speicherklar Pro</a> kostenlos eine erste Einschätzung als Ampel. Im Bericht steht auch, was übrig bleibt, wenn der Strom 5 ct billiger oder teurer wird. Passt dein Angebot, sage ich dir das auch.</p>
""",
"faq": [
 ("Brauche ich einen größeren Speicher, wenn der Strompreis steigt?", "Kaum. Im Beispiel mit 9 kWp Süd und 4.500 kWh steigt die beste Größe von 6 kWh bei 33 ct auf 7 kWh bei 40,3 ct. Bei 40,3 ct liegen 6, 7 und 8 kWh nur 58 € auseinander."),
 ("Wie viel bringt ein Speicher bei 40 ct Strompreis?", "Bei 40,3 ct je kWh, dem BDEW-Schnitt für Neuverträge am 15.12.2026, bringen 7 kWh im Beispiel nach 15 Jahren +5.081 € und sind nach 6,1 Jahren bezahlt. Bei 33 ct sind es mit 6 kWh +3.165 € und 7,3 Jahre."),
 ("Mit welchem Strompreis soll ich rechnen?", "Mit dem Preis aus deinem Vertrag, oder mit dem Mittelwert, den du für die nächsten 15 Jahre erwartest. Steigt der Preis von 33 ct jedes Jahr um 2 %, liegt der Mittelwert bei rund 38 ct."),
],
},
]
