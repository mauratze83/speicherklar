#!/usr/bin/env python3
"""Börsenstrompreise (Day-Ahead, Gebotszone DE-LU) eines Jahres von SMARD (Bundesnetzagentur) für Speicherklar Pro.

Schreibt preise/<Jahr>.bin: 8.760 Stundenwerte in €/MWh als Int16 (little-endian), Ortszeit Europe/Berlin,
ohne 29. Februar, gleiche Reihenfolge wie das Wetterjahr in src/sim.js (Monat, Tag, Stunde 0–23).
Stunden mit mehreren Werten (Viertelstunden ab Oktober 2025, doppelte Stunde im Oktober) werden gemittelt,
die fehlende Stunde bei der Umstellung im März übernimmt den Wert davor.

Aufruf: python3 scripts/smard_preise.py 2025   (läuft im Workflow „Börsenpreise“)
Quelle: https://www.smard.de, Großhandelspreise, Filter 4169 (Marktpreis Deutschland/Luxemburg), Lizenz CC BY 4.0.
"""
import json, struct, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = "https://www.smard.de/app/chart_data/4169/DE/"
BERLIN = ZoneInfo("Europe/Berlin")
MDAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "speicherklar-preise"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main(year):
    stamps = get(BASE + "index_hour.json")["timestamps"]
    lo = datetime(year - 1, 12, 20, tzinfo=timezone.utc).timestamp() * 1000
    hi = datetime(year + 1, 1, 2, tzinfo=timezone.utc).timestamp() * 1000
    acc = {}
    for t in [t for t in stamps if lo <= t <= hi]:
        for ts, v in get(f"{BASE}4169_DE_hour_{t}.json")["series"]:
            if v is None:
                continue
            d = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).astimezone(BERLIN)
            if d.year != year or (d.month == 2 and d.day == 29):
                continue
            acc.setdefault((d.month, d.day, d.hour), []).append(v)
    out, last, missing = [], 0.0, 0
    for m in range(1, 13):
        for day in range(1, MDAYS[m - 1] + 1):
            for h in range(24):
                a = acc.get((m, day, h))
                if a:
                    last = sum(a) / len(a)
                else:
                    missing += 1
                out.append(int(round(last)))
    if missing > 3:
        sys.exit(f"{missing} Stunden fehlen – Jahr {year} unvollständig, nichts geschrieben")
    path = Path(__file__).resolve().parent.parent / "preise" / f"{year}.bin"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(struct.pack("<8760h", *[max(-32768, min(32767, v)) for v in out]))
    print(f"{path.name}: Mittel {sum(out) / len(out):.1f} €/MWh, {sum(v < 0 for v in out)} Stunden negativ, {missing} ergänzt")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else datetime.now().year - 1)
