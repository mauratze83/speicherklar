"""Schriften für die Website vorbereiten (seit 30.11.2026, PageSpeed-Optimierung).

1. Archivo: Aus der vollen variablen Schrift (scripts/schriften/archivo-var-voll.woff2, wght 100–900, wdth 62–125)
   wird fonts/archivo-var.woff2 mit nur den genutzten Bereichen: wght 700–800, wdth 72–118 (gemessen über alle
   Seiten hell/dunkel, Handy und Desktop, plus src/images.py). Spart rund 32 KB je Seitenaufruf.
   Braucht die Website später andere Stärken oder Breiten, hier WGHT/WDTH ändern, Skript laufen lassen und
   den @font-face in src/fonts.css (font-weight, font-stretch) anpassen.
2. Ersatzschriften: misst size-adjust/ascent-/descent-override für "SS3 Ersatz" und "Archivo Ersatz" in
   src/fonts.css (Arial/Liberation Sans und Roboto). Nur nötig, wenn sich eine Schrift ändert.

Aufruf: python3 scripts/schriften.py   (braucht pip install fonttools brotli; Liberation Sans und Roboto
für die Messung, z. B. Pakete fonts-liberation und fonts-roboto)
"""
import os, glob
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
WGHT, WDTH = (700, 800), (72, 118)

src = ROOT / "scripts/schriften/archivo-var-voll.woff2"
out = ROOT / "fonts/archivo-var.woff2"
f = instantiateVariableFont(TTFont(src), {"wght": WGHT, "wdth": WDTH}, updateFontNames=False)
f.flavor = "woff2"; f.save(out)
print(f"{out.relative_to(ROOT)}: {os.path.getsize(src)//1024} KB → {os.path.getsize(out)//1024} KB (wght {WGHT}, wdth {WDTH})")

TXT = ("Verkäufer rechnen mit Juli. Ich rechne mit November. Mit 8 kWh rechnet sich der Speicher nach etwa 9,0 Jahren. "
       "Am meisten bleibt bei 6 kWh übrig. Oft ja. In meinem Beispielhaushalt mit 4.500 kWh Verbrauch steht ein Speicher")

def load(path, loc=None):
    t = TTFont(path)
    return instantiateVariableFont(t, loc) if loc and "fvar" in t else t

def width(t):
    cmap, hm = t.getBestCmap(), t["hmtx"]
    return sum(hm[cmap[ord(c)]][0] for c in TXT if ord(c) in cmap) / t["head"].unitsPerEm

def metrics(t):
    upm, h, o = t["head"].unitsPerEm, t["hhea"], t["OS/2"]
    a, d = (o.sTypoAscender, o.sTypoDescender) if o.fsSelection & (1 << 7) else (h.ascent, h.descent)
    return a / upm, -d / upm

def find(pattern):
    hits = glob.glob(pattern, recursive=True)
    return hits[0] if hits else None

def report(name, web, fallbacks):
    w = width(web); a, d = metrics(web)
    for fbn, path, loc in fallbacks:
        if not path:
            print(f"  {name} gegen {fbn}: Schriftdatei nicht gefunden"); continue
        sa = w / width(load(path, loc))
        print(f"  {name} gegen {fbn}: size-adjust:{sa*100:.1f}%;ascent-override:{a/sa*100:.1f}%;descent-override:{d/sa*100:.1f}%")

lib = find("/usr/share/fonts/**/LiberationSans-Regular.ttf"); libb = find("/usr/share/fonts/**/LiberationSans-Bold.ttf")
rob = find("/usr/share/fonts/**/Roboto*wght*.ttf")
print("Ersatzschriften (Werte für src/fonts.css):")
report("Source Sans 3", load(ROOT / "fonts/source-sans-3-latin-400-normal.woff2"),
       [("Arial", lib, None), ("Roboto", rob, {"wght": 400, "wdth": 100})])
report("Archivo 800", load(src, {"wght": 800, "wdth": 100}),
       [("Arial Bold", libb, None), ("Roboto 800", rob, {"wght": 800, "wdth": 100})])
