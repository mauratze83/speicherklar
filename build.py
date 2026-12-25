"""Baut index.html aus src/. Aufruf: python3 build.py"""
import pathlib, sys, re
S = pathlib.Path(__file__).parent / "src"
sys.path.insert(0, str(S))
from chrome import header, footer, analytics, head_meta, video_trigger, video_live
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 26 26'%3E%3Crect x='5' y='4' width='16' height='20' rx='2.5' fill='none' stroke='%2315212B' stroke-width='2'/%3E%3Crect x='10' y='1.5' width='6' height='3' rx='1' fill='%2315212B'/%3E%3Crect x='8' y='14' width='10' height='7' rx='1' fill='%23E39A0B'/%3E%3C/svg%3E")
sim = (S / "sim.js").read_text().split('if(typeof module!=="undefined")')[0]
import json
SITE = "https://speicherklar.de/"
# Strukturierte Daten der Startseite: Website, Betreiber und der kostenlose Rechner als Web-Anwendung
_org = {"@type": "Organization", "@id": SITE + "#org", "name": "Speicherklar", "url": SITE, "logo": SITE + "img/icon-512.png",
        "email": "kontakt@speicherklar.de", "sameAs": ["https://www.instagram.com/speicherklar/", "https://www.facebook.com/profile.php?id=61596168527114"]}
HOME_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": SITE + "#website", "name": "Speicherklar", "url": SITE, "inLanguage": "de", "publisher": {"@id": SITE + "#org"}},
    _org,
    {"@type": "WebApplication", "name": "Speicherklar Stromspeicher-Rechner", "url": SITE, "applicationCategory": "UtilitiesApplication",
     "operatingSystem": "Web-Browser", "inLanguage": "de", "isAccessibleForFree": True,
     "description": "Jahressimulation in 5-Minuten-Schritten mit Sonnendaten der Region. Zeigt, welche Speichergröße sich für eine geplante PV-Anlage lohnt.",
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "publisher": {"@id": SITE + "#org"}}]}, ensure_ascii=False) + '</script>'
import subprocess, re as _re0
def prerender(body):
    """Ergebnis des Beispielhauses fest ins HTML schreiben (für Crawler ohne JavaScript und llms.txt).
    Seit 03.12.2026 startet der Rechner leer: PLZ, kWp und Haushaltsstrom des Beispielhauses stehen am Knopf
    #beispiel in body.html (Süd), alle übrigen Werte sind die Startwerte der Regler. Gerechnet wird mit src/sim.js."""
    val = lambda i: float(_re0.search(rf'id="{i}"[^>]*value="([^"]+)"', body).group(1))
    bsp = lambda k: _re0.search(rf'id="beispiel"[^>]*data-{k}="([^"]+)"', body).group(1)
    d = {k: val(k) for k in ("tilt", "ev", "hp", "bat", "bprice", "life", "price", "feed")}
    d["pv"], d["cons"] = float(bsp("pv")), float(bsp("cons"))
    assert bsp("aspect") == "0", "prerender rechnet nur Süd"
    d = {k: int(v) if v == int(v) else v for k, v in d.items()}
    d["plz"] = bsp("plz")
    # Startwert der Einspeiseregeln (seit 25.12.2026 „EEG 2027“): 50-%-Grenze wie read() in ui.js
    if _re0.search(r'data-v="reform" aria-pressed="true"', body):
        d["feedLimit"] = 0.5
        assert d["pv"] < 20, "prerender: EEG 2027 ab 20 kWp ohne Vergütung nicht abgebildet"
    d["region"] = d["plz"][0]
    r = json.loads(subprocess.run(["node", str(S.parent / "scripts/prerender.js"), json.dumps(d)], check=True, capture_output=True, text=True).stdout)
    global PRERENDER; PRERENDER = r
    rep = {'id="verdict">Rechne…<': f'id="verdict">{r["verdict"]}<',
           'id="k-save">–<': f'id="k-save">{r["save"]}<', 'id="k-pay">–<': f'id="k-pay">{r["pay"]}<',
           'id="k-cost">–<': f'id="k-cost">{r["cost"]}<', 'id="k-netd">–<': f'id="k-netd">{r["netd"]}<',
           'id="k-net">–<': f'id="k-net" style="color:var(--{"pos" if r["netPos"] else "neg"})">{r["net"]}<',
           '<!--SWEEPSUM-->': f'{r["example"]} {r["sweep"]}',
           '<!--BEISPIEL-->': f'Zum Vergleich das Beispielhaus: {r["example"].removeprefix("Beispiel: ")} {r["sweep"]}'}
    for a, b in rep.items():
        assert a in body, f"prerender: {a} fehlt in body.html"
        body = body.replace(a, b)
    return body
head = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Stromspeicher-Rechner: Welche Größe passt? | Speicherklar</title>
<meta name="description" content="Kostenloser Stromspeicher-Rechner ohne Anmeldung: Jahressimulation mit Sonnendaten deiner Region. Zeigt, welche Speichergröße zu deiner PV-Anlage passt.">
<link rel="canonical" href="https://speicherklar.de/">
{HOME_LD}
<meta property="og:title" content="Speicherklar – Passen Speicher und PV-Anlage zu deinem Haus?">
<meta property="og:description" content="Verkäufer rechnen mit Juli. Ich rechne auch mit November. Kostenloser Speicher-Rechner und Angebots-Check für PV-Anlage und Speicher.">
<meta property="og:url" content="https://speicherklar.de/">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta name="theme-color" content="#EDF0F2">
{head_meta("img/og/start.png", "Speicherklar: Lohnt sich dein Stromspeicher? Verkäufer rechnen mit Juli, ich rechne auch mit November.")}
{analytics()}
<style>
{(S / "fonts.css").read_text()}{(S / "style.css").read_text()}{(S / "felder.css").read_text()}{(S / "vergleich.css").read_text()}{(S / "rechner.css").read_text()}{(S / "bewerten.css").read_text()}</style>
</head>
<body>
"""
def vergleich():
    """Vergleich Kostenlos / Speicherklar Pro aus src/vergleich.html (Startseite und Speicherklar Pro)."""
    return "\n".join(l for l in (S / "vergleich.html").read_text().splitlines() if not l.startswith("<!--"))

def vorteile(prefix):
    """Vorteile-Kacheln aus src/vorteile.html (Startseite und Speicherklar Pro)."""
    return "\n".join(l for l in (S / "vorteile.html").read_text().splitlines() if not l.startswith("<!--")).replace("{P}", prefix)

# Bewertung für Rechner und kostenlose Ampel (src/bewerten.js), Worker-Adresse aus pro-config.js
BW_JS = "var BW_API=" + json.dumps(re.search(r'api:\s*"([^"]*)"', (S / "pro-config.js").read_text()).group(1)) + ";\n" + (S / "bewerten.js").read_text()
html = head + prerender((S / "body.html").read_text().replace("<!--VORTEILE-->", vorteile("")).replace("<!--VERGLEICH-->", vergleich())).replace("<!--RATGEBER-->", (S / "ratgeber-teaser.html").read_text()).replace("<!--VIDEO-->", video_trigger("start")).replace("<!--HEADER-->", header("./", "rechner")).replace("<!--FOOTER-->", footer("./")) + "\n<script>\n" + sim + "\n" + (S / "draw.js").read_text().split("if (typeof module")[0] + "\n" + (S / "felder.js").read_text() + "\n" + BW_JS + "\nvar SCENE0=" + json.dumps(PRERENDER["scene"]) + ";\n" + (S / "ui.js").read_text() + "</script>\n</body>\n</html>\n"
_cfg = (S / "pro-config.js").read_text()
_cv = lambda k: re.search(k + r'\s*:\s*"?([^",\n]*)"?', _cfg).group(1)
PRO_VALUES = {"{{PRO_PUBLIC}}": _cv("publicFrom"), "{{PRO_INTRO}}": _cv("introUntil"), "{{PRO_PRICE}}": _cv("price"), "{{PRO_REGULAR}}": _cv("regularPrice")}
PRO_VALUES["{{PRO_INTRO_DE}}"] = ".".join(reversed(PRO_VALUES["{{PRO_INTRO}}"].split("-")))
for _k, _v in PRO_VALUES.items(): html = html.replace(_k, _v)
assert "{{PRO_" not in html
(S.parent / "index.html").write_text(html)
print("index.html:", len(html), "Zeichen")

# Speicherklar Pro: pro/index.html (Angebots-Check)
def js(name): return (S / name).read_text().split('if(typeof module!=="undefined")')[0].split("if (typeof module")[0]
_plz2 = S / "plz2.json"
_areas = json.loads(_plz2.read_text())["gebiete"] if _plz2.exists() else {}
plz2_js = "var PLZ2=" + json.dumps({k: {"n": a["n"], "lat": a["lat"], "lon": a["lon"], "H": a["H"], "Kd": a["Kd"]} for k, a in _areas.items()}, ensure_ascii=False, separators=(",", ":")) + ";"
pro_css = ((S / "fonts.css").read_text() + (S / "style.css").read_text()).replace("url(fonts/", "url(../fonts/") + (S / "felder.css").read_text() + (S / "vergleich.css").read_text() + (S / "bewerten.css").read_text() + (S / "pro.css").read_text()
# Kundenbewertungen auf /pro/: nur freigegebene aus src/bewertungen.json (schreibt der Workflow "Bewertungen").
# Seit 09.12.2026 mit Art: "pro" (Kauf geprüft, auch nur Sterne ohne Text), "rechner", "ampel" (immer mit Text).
# Sternezahl, Kurzzeile im Kaufkasten und JSON-LD zählen nur Käufer und erscheinen ab BEWERTUNGEN_AB Käufer-Bewertungen.
# Karten (nur mit Text, Käufer zuerst) erscheinen ab BEWERTUNGEN_AB Karten. Darüber steht immer der Hinweis zur Echtheit (§ 5b Abs. 3 UWG).
import html as _html, datetime as _dt
BEWERTUNGEN_AB = 3
_bew = json.loads((S / "bewertungen.json").read_text())["bewertungen"]
for _b in _bew: _b.setdefault("art", "pro")
_pro = [b for b in _bew if b["art"] == "pro"]
_cards = sorted([b for b in _bew if b["text"]], key=lambda b: (b["art"] != "pro", b["art"] != "ampel"))
_frei = [b for b in _cards if b["art"] != "pro"]
_pro_on = len(_pro) >= BEWERTUNGEN_AB
_bew_on = _pro_on or len(_cards) >= BEWERTUNGEN_AB
def _stars(n): return f'<span class="bw-stars" role="img" aria-label="{n} von 5 Sternen">' + "★" * n + '<span class="bw-off">' + "★" * (5 - n) + "</span></span>"
_avg = round(sum(b["stars"] for b in _pro) / len(_pro), 1) if _pro else 0
_avg_de = f"{_avg:.1f}".replace(".", ",")
_date_de = lambda d: ".".join(reversed(d.split("-")))
_ART = {"pro": ('<span class="bw-art pro">Speicherklar Pro · Kauf geprüft</span>', "Käufer von Speicherklar Pro"),
        "ampel": ('<span class="bw-art">Kostenlose Ampel</span>', "Nutzer der kostenlosen Ampel"),
        "rechner": ('<span class="bw-art">Rechner</span>', "Nutzer des Rechners")}
BEW_HTML, BEW_KURZ, BEW_LD = "", "", ""
if _bew_on:
    _items = "".join(
        f'<li class="bw-item"><div class="bw-top">{_stars(b["stars"])} {_ART[b["art"]][0]}</div>'
        f'<p class="bw-who"><b>{_html.escape(b["name"]) or _ART[b["art"]][1]}</b> <span>· {_date_de(b["date"])}</span></p>'
        f'<p>{_html.escape(b["text"]).replace(chr(10), "<br>")}</p></li>' for b in _cards)
    _nfrei = f"{len(_frei)} {'Bewertung' if len(_frei) == 1 else 'Bewertungen'} zu Rechner und Ampel"
    if _pro_on:
        _sum = f'{_stars(round(_avg))} <b>{_avg_de} von 5</b> <span class="bw-n">aus {len(_pro)} Bewertungen von Käufern' + (f", dazu {_nfrei}" if _frei else "") + "</span>"
    else:
        _sum = f'<span class="bw-n">{_nfrei}' + (f", dazu {len(_pro)} von {'einem Käufer' if len(_pro) == 1 else 'Käufern'}" if _pro else "") + "</span>"
    BEW_HTML = f"""<section class="bw" id="bewertungen" aria-labelledby="bw-h">
  <div class="wrap">
    <h2 id="bw-h">Was andere sagen</h2>
    <p class="bw-sum">{_sum}</p>
    <p class="bw-echt"><b>So prüfe ich die Bewertungen:</b> Bewertungen mit „Kauf geprüft“ kommen von Käufern von Speicherklar Pro. Das Formular dafür erscheint erst nach dem Kauf und prüft den Lizenzschlüssel, je Kauf geht eine Bewertung. Nur diese Bewertungen zählen in die Sterne oben, auch wenn jemand nur Sterne ohne Text vergibt. Rechner und kostenlose Ampel kann jeder bewerten, der dort ein Ergebnis gesehen hat. Ob die Person sie für ihr eigenes Haus genutzt hat, kann ich nicht prüfen. Von dort erscheinen nur Bewertungen mit Text. Ich veröffentliche alle Bewertungen, auch kritische, und ändere keine Texte. Weg lasse ich nur Beleidigungen, Werbung, Spam und Texte mit persönlichen Daten. Für eine Bewertung gibt es kein Geld und keinen Rabatt.</p>
    {'<ul class="bw-list">' + _items + '</ul>' if _cards else ''}
  </div>
</section>"""
if _pro_on:
    BEW_KURZ = f'<p class="note bw-kurz"><a href="#bewertungen">{_stars(round(_avg))} {_avg_de} von 5 aus {len(_pro)} Bewertungen von Käufern</a></p>'
    _intro_on = _dt.date.today().isoformat() <= PRO_VALUES["{{PRO_INTRO}}"]
    _offer = {"@type": "Offer", "price": PRO_VALUES["{{PRO_PRICE}}" if _intro_on else "{{PRO_REGULAR}}"], "priceCurrency": "EUR", "url": SITE + "pro/", "availability": "https://schema.org/InStock"}
    if _intro_on: _offer["priceValidUntil"] = PRO_VALUES["{{PRO_INTRO}}"]
    _prod = {"@context": "https://schema.org", "@type": "Product", "name": "Speicherklar Pro", "url": SITE + "pro/",
             "description": "Angebots-Check für PV-Anlage und Speicher mit PDF-Bericht: beste Kombination aus PV-Größe und Speicher, Preis-Check, Fragen an den Installateur.",
             "brand": {"@type": "Brand", "name": "Speicherklar"}, "image": SITE + "img/og/pro.png", "offers": _offer,
             "aggregateRating": {"@type": "AggregateRating", "ratingValue": _avg, "ratingCount": len(_pro), "bestRating": 5, "worstRating": 1},
             "review": [{"@type": "Review", "author": {"@type": "Person", "name": b["name"]}, "datePublished": b["date"], "reviewBody": b["text"],
                         "reviewRating": {"@type": "Rating", "ratingValue": b["stars"], "bestRating": 5, "worstRating": 1}} for b in _pro if b["name"] and b["text"]][:10]}
    _ntext = len([b for b in _pro if b["text"]])
    if _ntext: _prod["aggregateRating"]["reviewCount"] = _ntext
    BEW_LD = '<script type="application/ld+json">' + json.dumps(_prod, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
pro_head = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Angebots-Check für PV-Anlage und Speicher – Speicherklar Pro</title>
<meta name="description" content="Angebot für PV-Anlage und Speicher prüfen: kostenlos die Einordnung sehen, im Bericht die beste Kombination, Preis-Check und Fragen an den Installateur.">
<link rel="canonical" href="https://speicherklar.de/pro/">
{BEW_LD}<meta property="og:title" content="Speicherklar Pro – Angebots-Check für PV-Anlage und Speicher">
<meta property="og:description" content="Ist der Speicher zu groß, die Anlage zu klein? Rechne dein Angebot nach, bevor du unterschreibst.">
<meta property="og:url" content="https://speicherklar.de/pro/">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta name="theme-color" content="#EDF0F2">
{head_meta("img/og/pro.png", "Speicherklar Pro: Die zweite Rechnung zu deinem Angebot. Bevor du unterschreibst.")}
{analytics()}
<style>
{pro_css}</style>
</head>
<body>
"""
pro_html = pro_head + (S / "pro-body.html").read_text().replace("<!--VORTEILE-->", vorteile("../")).replace("<!--VERGLEICH-->", vergleich().replace("{{PRO_PRICE}}", _cv("price"))).replace("<!--VIDEO-->", video_trigger("pro")).replace("<!--BEWERTUNGEN-->", BEW_HTML).replace("<!--BEW-KURZ-->", BEW_KURZ).replace("<!--HEADER-->", header("../", "pro")).replace("<!--FOOTER-->", footer("../")) + \
    "\n<script>\n" + "\n".join([js("sim.js"), plz2_js, js("draw.js"), js("markt.js"), (S / "pro-config.js").read_text(), js("pro.js"), (S / "felder.js").read_text(), BW_JS, (S / "pro-ui.js").read_text()]) + "</script>\n</body>\n</html>\n"
(S.parent / "pro").mkdir(exist_ok=True)
(S.parent / "pro" / "index.html").write_text(pro_html)
print("pro/index.html:", len(pro_html), "Zeichen,", len(_areas), "PLZ-Gebiete,", len(_bew), "Bewertungen" + ("" if _bew_on else f" (sichtbar ab {BEWERTUNGEN_AB})"))

# Freigabeseite für Bewertungen: nur für Manuel, nirgends verlinkt, noindex, ohne Umami
_fg = (S / "freigabe.html").read_text().replace("{{API}}", _cv("api")).replace("{{FONTS}}", (S / "fonts.css").read_text().replace("url(fonts/", "url(../fonts/"))
(S.parent / "freigabe").mkdir(exist_ok=True)
(S.parent / "freigabe" / "index.html").write_text(_fg)

# Sitemap: alle indexierbaren Seiten. lastmod = Tag, an dem sich die gebaute Seite zuletzt geändert hat
# (Prüfsumme in src/sitemap-dates.json). Läuft hier, weil build.py immer als Letztes gebaut wird.
import hashlib, datetime, re as _re
ROOT = S.parent
pages = ["index.html", "ratgeber/index.html"] + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "ratgeber").glob("*.html") if p.name != "index.html") \
    + ["methodik.html", "ueber-mich.html", "kontakt.html", "so-gehts/index.html", "pro/index.html"]
_df = S / "sitemap-dates.json"
dates = json.loads(_df.read_text()) if _df.exists() else {}
today = datetime.date.today().isoformat()
rows = []
for rel in pages:
    txt = (ROOT / rel).read_text()
    if 'name="robots" content="noindex"' in txt: continue
    url = SITE + _re.sub(r"(^|/)index\.html$", r"\1", rel)
    h = hashlib.sha1(txt.encode()).hexdigest()[:12]
    if dates.get(url, {}).get("hash") != h: dates[url] = {"date": today, "hash": h}
    rows.append(f"  <url><loc>{url}</loc><lastmod>{dates[url]['date']}</lastmod></url>\n")
dates = {u: v for u, v in dates.items() if any(f"<loc>{u}</loc>" in r for r in rows)}
_df.write_text(json.dumps(dates, indent=1, sort_keys=True) + "\n")
# llms.txt: kurze Übersicht der Seite für KI-Suchdienste (Format llmstxt.org). Wird aus den Artikeln und
# dem vorgerechneten Standard-Beispiel erzeugt, damit die Zahlen immer zu sim.js passen.
import sys as _sys
_sys.path.insert(0, str(S))
from articles import ARTICLES as _ARTS
_b = PRERENDER["best"]
_nf = lambda v: f"{v:,.0f}".replace(",", ".")
llms = f"""# Speicherklar

> Kostenloser Stromspeicher-Rechner für Leute, die eine PV-Anlage planen: Welche Speichergröße lohnt sich? Ohne Anmeldung, ohne Provision, ohne Werbung. Jahressimulation in 5-Minuten-Schritten mit Sonnendaten aus PVGIS 2014–2023, Rechenweg offen auf GitHub.

Betrieben von Manuel Maurer, Krefeld. Speicherklar verdient nichts an verkauften Speichern und hat keine Partner-Installateure. Die Seite finanziert sich nur über Speicherklar Pro.

Ergebnis des Rechners für das Beispielhaus (der Rechner selbst startet leer und rechnet mit den eigenen Werten). {PRERENDER["example"]} Am meisten bleibt bei {_b["cap"]} kWh nutzbarer Speicherkapazität: +{_nf(_b["net"])} € {PRERENDER["netd"]}, bezahlt nach {str(_b["payback"]).replace(".", ",")} Jahren. Größere Speicher sparen pro Jahr etwas mehr, kosten aber mehr, als sie zusätzlich sparen.

Nicht im Modell: Wärmepumpen-Lastprofil (nur in Speicherklar Pro), Notstrom, Verschattung, Alterung des Speichers, dynamische Stromtarife.

## Rechner und Methodik

- [Stromspeicher-Rechner]({SITE}): PLZ, Dachausrichtung, Neigung, kWp, Jahresverbrauch und E-Auto eingeben; zeigt Ersparnis, Amortisation, Bilanz und die wirtschaftlichste Speichergröße von 1 bis 15 kWh.
- [Methodik]({SITE}methodik.html): Rechenweg, Annahmen, Quellen, Grenzen und Vergleich mit dem Unabhängigkeitsrechner der HTW Berlin.
""" + (f"- [So funktioniert Speicherklar]({SITE}so-gehts/): Erklärvideo und Überblick über Rechner und Speicherklar Pro.\n" if video_live() else "") + f"""- [Speicherklar Pro]({SITE}pro/): Angebots-Check für ein konkretes Installateur-Angebot. Erste Einschätzung kostenlos als Ampel (Speichergröße, PV-Größe, Preis je kWh und je kWp), danach ein PDF-Bericht mit der besten Kombination aus PV-Anlage und Speicher.

## Ratgeber

""" + "".join(f"- [{a['title']}]({SITE}ratgeber/{a['slug']}.html): {a['desc']}\n" for a in _ARTS) + f"""
## Optional

- [Über mich]({SITE}ueber-mich.html)
- [Kontakt]({SITE}kontakt.html)
- [Quellcode auf GitHub](https://github.com/mauratze83/speicherklar): öffentlich zum Nachlesen, alle Rechte vorbehalten.
"""
(ROOT / "llms.txt").write_text(llms)
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(rows) + "</urlset>\n")
print("sitemap.xml:", len(rows), "Seiten")

# Klara (KI-Hilfe): Wissen aus den Quellen der Website für den Worker in worker-klara/ erzeugen
sys.path.insert(0, str(ROOT / "scripts"))
import klara_wissen
klara_wissen.build()
