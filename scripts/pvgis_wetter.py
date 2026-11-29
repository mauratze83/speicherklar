"""Stündliches Wetter je zweistelligem PLZ-Gebiet für Speicherklar Pro.

Fragt für den Mittelpunkt jedes PLZ-Gebiets aus src/plz2.json bei PVGIS die Stundenwerte 2014–2023 ab
(PVGIS-SARAH3 Strahlung, ERA5 Temperatur und Wind, waagerechte Fläche) und schreibt je Gebiet eine Datei
wetter/<PLZ2>.bin.gz. Der Browser lädt in Pro nur die Datei des eigenen Gebiets.

Aufbau (gzip, darin 262.800 + 288 Bytes):
  je Jahr 2014 … 2023 nacheinander:
    8760 Bytes Globalstrahlung waagerecht in Wh/m² durch 4 (höchstens 255)
    8760 Bytes Diffusanteil mal 250 (ohne Sonne 250)
    8760 Bytes Lufttemperatur 2 m: (°C + 40) mal 3
  danach 12 × 24 Bytes mittlerer Wind 10 m in m/s mal 10 (Monat × Stunde, alle zehn Jahre)
Stunden in Ortszeit wie WY in src/sim.js (Sommerzeit Tag 87–299), ohne 29.2.

Aufruf: python3 scripts/pvgis_wetter.py [PLZ2 …]   (ohne Angabe alle Gebiete; läuft im Workflow „Sonnendaten“)
"""
import datetime, gzip, json, pathlib, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "wetter"
YEARS = range(2014, 2024)
MDAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
PVGIS = ("https://re.jrc.ec.europa.eu/api/v5_3/seriescalc?lat={lat:.3f}&lon={lon:.3f}&raddatabase=PVGIS-SARAH3"
         "&startyear=2014&endyear=2023&angle=0&aspect=0&components=1&outputformat=csv")


def get(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "speicherklar.de Wetter-Skript"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read().decode("utf-8")
        except Exception as e:  # PVGIS antwortet bei Last gelegentlich mit 429/5xx
            print(f"  Versuch {i + 1} fehlgeschlagen: {e}", file=sys.stderr)
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"Abruf fehlgeschlagen: {url}")


def parse(csv):
    rows = {}
    for line in csv.splitlines():
        f = line.split(",")
        if len(f) < 7 or not f[0][:8].isdigit():
            continue
        g = float(f[1]) + float(f[2])
        rows[f[0][:11]] = (g, float(f[2]) / g if g > 0 else 1.0, float(f[5]), float(f[6]))
    return rows


def encode(rows):
    out = bytearray()
    wind = [[0.0, 0] for _ in range(288)]
    for y in YEARS:
        G, K, T = bytearray(8760), bytearray(8760), bytearray(8760)
        idx, n, last_t = 0, 0, None
        for m in range(12):
            for d in range(1, MDAYS[m] + 1):
                n += 1
                off = 2 if 87 <= n < 300 else 1
                for h in range(24):
                    t = datetime.datetime(y, m + 1, d, 0) + datetime.timedelta(hours=h - off)
                    r = rows.get(t.strftime("%Y%m%d:%H"))
                    if r is None:  # 1.1.2014 vor 1 Uhr: nachts, Temperatur der nächsten Stunde
                        nxt = rows.get((t + datetime.timedelta(hours=1)).strftime("%Y%m%d:%H")) or rows.get((t + datetime.timedelta(hours=2)).strftime("%Y%m%d:%H"))
                        r = (0.0, 1.0, nxt[2] if nxt else (last_t or 0.0), nxt[3] if nxt else 3.0)
                    G[idx] = min(255, round(r[0] / 4))
                    K[idx] = min(250, max(0, round(r[1] * 250)))
                    T[idx] = min(255, max(0, round((r[2] + 40) * 3)))
                    w = wind[m * 24 + h]; w[0] += r[3]; w[1] += 1
                    last_t = r[2]; idx += 1
        out += G + K + T
    out += bytes(min(255, round(s / c * 10)) for s, c in wind)
    return bytes(out)


def main():
    gebiete = json.loads((ROOT / "src/plz2.json").read_text())["gebiete"]
    keys = sys.argv[1:] or sorted(gebiete)
    OUT.mkdir(exist_ok=True)
    for i, k in enumerate(keys):
        a = gebiete[k]
        data = encode(parse(get(PVGIS.format(lat=a["lat"], lon=a["lon"]))))
        # mtime=0: gleiche Daten ergeben dieselbe Datei, kein Diff ohne Änderung
        (OUT / f"{k}.bin.gz").write_bytes(gzip.compress(data, compresslevel=9, mtime=0))
        print(f"{i + 1}/{len(keys)} {k} {a['n']}: {len(data)} Bytes")
        time.sleep(1)


if __name__ == "__main__":
    main()
