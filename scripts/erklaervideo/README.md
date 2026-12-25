# Erklärvideo – Quellen

Baut `video/erklaer-16x9.mp4` und `video/erklaer-9x16.mp4` (Stand 25.12.2026, 1:15 Min., EEG 2027).

- `stage.html`: alle Szenen als eine Seite, `render(T)` zeichnet den Zeitpunkt T (Sekunden). Zeiten der Einblendungen stehen in `data-in` auf der Zeitachse der ersten Sprachaufnahme (`words.json`) und werden über `setWarp` auf die aktuelle Aufnahme umgerechnet.
- `vo-b.mp3`: Voice-over (ElevenLabs v4, Manuels Stimme, 25.12.2026), `words-b.json` die Wortzeiten dazu (Scribe v1). `vo-a.mp3`/`words-a.json` sind die Fassung vom 15.11.2026 (7,70 ct, 670 €). `words.json` ist die erste Aufnahme mit nachgetragenem „auch“, nur für die Zeitachse.
- `prep.py b` erzeugt `time-b.json` (Untertitel und Zeitumrechnung), `render.py h b` bzw. `render.py v b` rendert die Szenen nach `sc-h-b/`, `sc-v-b/` (Pfad zu `stage.html` und Chromium in `render.py` anpassen) (Playwright + ffmpeg).
- Danach: Szenen mit dem concat-Demuxer zusammenfügen (`-c:v copy`), Ton mit 0,4 s Versatz anlegen: `-af adelay=400,aresample=44100,apad -ac 1 -c:a aac -b:a 160k -shortest -movflags +faststart`. Vorschaubild `erklaer.jpg` = Bild bei 3,2 s der Querfassung.
- Bilder (`a-*.png`, `c-*.png`) sind Bildschirmfotos der Seite (`assets.py`) und Seiten aus `pro/musterbericht.pdf`.
- `fonts.css` und `fonts/` erwartet `stage.html` im selben Ordner: vorher `ln -s ../../fonts fonts` und `cp ../../src/fonts.css .`.

Muss neu gebaut werden, wenn sich der Preis-Hinweis am Ende (49 € bis 31.01.2027, danach 89 €) oder die Beispielzahlen (6 statt 10 kWh, rund 620 € mit EEG 2027, `pro.js` Region 4) ändern.
