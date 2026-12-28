"""Erzeugt Profilbild und Karussell-Slides für @speicherklar als PNG (Playwright)."""
import pathlib, json, os, sys, base64
from playwright.sync_api import sync_playwright

# Aufruf: SPEICHERKLAR_SITE=<Checkout von main> python3 make.py [Name-Präfix ...]
# Ohne Präfix werden alle Posts gebaut, sonst nur die, deren Name mit einem Präfix beginnt (z. B. post4).
HERE = pathlib.Path(__file__).parent
SITE = pathlib.Path(os.environ.get("SPEICHERKLAR_SITE", HERE.parent / "speicherklar-site"))
ONLY = sys.argv[1:]
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
_FD = SITE / "fonts"
def _f(name): return "data:font/woff2;base64," + base64.b64encode((_FD / name).read_bytes()).decode()

BASE_CSS = f"""
@font-face{{font-family:"Archivo";src:url({_f('archivo-var.woff2')}) format("woff2");font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:"Source Sans 3";src:url({_f('source-sans-3-latin-400-normal.woff2')});font-weight:400}}
@font-face{{font-family:"Source Sans 3";src:url({_f('source-sans-3-latin-600-normal.woff2')});font-weight:600}}
@font-face{{font-family:"Source Sans 3";src:url({_f('source-sans-3-latin-700-normal.woff2')});font-weight:700}}
@font-face{{font-family:"JetBrains Mono";src:url({_f('jetbrains-mono-latin-500-normal.woff2')});font-weight:500}}
@font-face{{font-family:"JetBrains Mono";src:url({_f('jetbrains-mono-latin-700-normal.woff2')});font-weight:700}}
:root{{--bg:#EDF0F2;--surface:#fff;--ink:#15212B;--muted:#56666F;--line:#CBD3DA;--sun:#E39A0B;--sun-ink:#8A5A00;--pos:#2E7D5B;--neg:#B4412F;--meter:#1B1F23;--red:#C9302C}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:var(--bg);color:var(--ink);font-family:"Source Sans 3",sans-serif;overflow:hidden}}
.slide{{width:1080px;height:1350px;padding:120px 130px 100px;display:flex;flex-direction:column;position:relative}}
.slide.dark{{background:var(--ink);color:#E6ECF1}}
.top{{display:flex;justify-content:space-between;align-items:center;font-family:"JetBrains Mono";font-size:26px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}}
.dark .top{{color:#97A7B3}}
.brand{{display:flex;gap:14px;align-items:center;font-family:"Archivo";font-stretch:118%;font-weight:800;font-size:34px;letter-spacing:.01em;text-transform:none;color:var(--ink)}}
.dark .brand{{color:#E6ECF1}}
.main{{flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px}}
h1{{font-family:"Archivo";font-weight:800;font-stretch:108%;font-size:112px;line-height:1.0;text-wrap:balance;letter-spacing:-.01em}}
h1 em{{font-style:normal;font-stretch:72%;color:var(--sun-ink)}}
.dark h1 em{{color:#F2B33D}}
h2{{font-family:"Archivo";font-weight:800;font-stretch:105%;font-size:74px;line-height:1.05;text-wrap:balance}}
p{{font-size:44px;line-height:1.35;max-width:900px}}
.muted{{color:var(--muted)}} .dark .muted{{color:#97A7B3}}
.foot{{display:flex;justify-content:space-between;align-items:center;font-family:"JetBrains Mono";font-size:26px;color:var(--muted)}}
.dark .foot{{color:#97A7B3}}
.swipe{{font-family:"Archivo";font-stretch:100%;font-weight:700;font-size:30px;color:var(--sun-ink)}}
.dark .swipe{{color:#F2B33D}}
.big{{font-family:"Archivo";font-weight:800;font-stretch:88%;font-size:220px;line-height:.9;font-variant-numeric:tabular-nums}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}
.card{{background:var(--surface);border:2px solid var(--line);border-radius:20px;padding:36px}}
.card .k{{font-size:30px;color:var(--muted)}}
.card .v{{font-family:"Archivo";font-weight:800;font-stretch:90%;font-size:96px;line-height:1.05;font-variant-numeric:tabular-nums}}
.card .d{{font-size:28px;color:var(--muted)}}
.wheels{{display:flex;gap:10px}}
.wheel{{font-family:"JetBrains Mono";font-weight:700;font-size:120px;width:96px;text-align:center;background:linear-gradient(#000 0,#2a2f35 12%,#15191d 50%,#2a2f35 88%,#000 100%);color:#F3F1EA;border-radius:8px;line-height:1.25}}
.main svg{{max-width:100%;height:auto}}
.src{{font-size:24px;color:var(--muted);line-height:1.35}}
.dark .src{{color:#97A7B3}}
.sum{{list-style:none;padding:0;display:grid;gap:22px}}
.sum li{{font-size:44px;line-height:1.25;display:grid;grid-template-columns:56px 1fr;gap:18px;align-items:baseline}}
.sum li b{{font-family:"Archivo";font-weight:800;font-size:44px;color:var(--sun-ink)}}
.promise{{font-size:46px;line-height:1.3;color:var(--muted);max-width:820px}}
.slide.amber{{background:#E39A0B;color:#15212B}}
.amber .top,.amber .foot,.amber .brand,.amber .swipe,.amber .promise{{color:#15212B}}
.amber h1 em{{color:#15212B}}
.cta{{display:inline-block;background:var(--sun);color:var(--ink);font-family:"Archivo";font-weight:800;font-stretch:105%;font-size:48px;padding:22px 36px;border-radius:16px}}
"""

LOGO = """<svg width="{s}" height="{s}" viewBox="0 0 26 26"><rect x="5" y="4" width="16" height="20" rx="2.5" fill="none" stroke="{c}" stroke-width="2"/><rect x="10" y="1.5" width="6" height="3" rx="1" fill="{c}"/><rect x="8" y="14" width="10" height="7" rx="1" fill="#E39A0B"/></svg>"""

def frame(body, n, total, topic, dark=False, swipe=True, amber=False):
    c = "#E6ECF1" if dark else "#15212B"
    return f"""<div class="slide{' dark' if dark else ''}{' amber' if amber else ''}">
<div class="top"><div class="brand">{LOGO.format(s=40,c=c)}Speicherklar</div><div>{topic}</div></div>
<div class="main">{body}</div>
<div class="foot"><div>@speicherklar</div><div>{'<span class="swipe">weiter →</span>&nbsp;&nbsp;' if swipe and n < total else ''}{n}/{total}</div></div>
</div>"""

def monthly_chart(w0, w8):
    W, H, pl, pb, pt = 912, 560, 70, 56, 20
    iw, ih = W - pl, H - pb - pt
    bw = iw / 12
    months = "JFMAMJJASOND"
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="JetBrains Mono" font-size="24">'
    for t in (0, 25, 50, 75, 100):
        y = pt + ih * (1 - t / 100)
        s += f'<line x1="{pl}" x2="{W}" y1="{y}" y2="{y}" stroke="#CBD3DA" stroke-dasharray="{"" if t==0 else "4 6"}"/><text x="{pl-12}" y="{y+8}" text-anchor="end" fill="#56666F">{t}</text>'
    for i in range(12):
        x = pl + i * bw
        for j, (val, col) in enumerate(((w0[i], "#B9C3CB"), (w8[i], "#E39A0B"))):
            h = ih * val / 100
            s += f'<rect x="{x + bw*0.14 + j*bw*0.37}" y="{pt+ih-h}" width="{bw*0.33}" height="{h}" rx="4" fill="{col}"/>'
        hl = i in (5, 11)
        s += f'<text x="{x+bw/2}" y="{H-16}" text-anchor="middle" fill="{"#15212B" if hl else "#56666F"}" font-weight="{700 if hl else 500}">{months[i]}</text>'
    return s + "</svg>"

def sweep_chart(sued, ow):
    W, H, pl, pb, pt = 912, 560, 100, 56, 30
    vals = [v for _, v in sued + ow]
    top, bot = 3000, -2000
    iw, ih = W - pl, H - pb - pt
    y = lambda v: pt + ih * (top - v) / (top - bot)
    bw = iw / 12
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="JetBrains Mono" font-size="24">'
    for t in range(bot, top + 1, 1000):
        s += f'<line x1="{pl}" x2="{W}" y1="{y(t)}" y2="{y(t)}" stroke="#CBD3DA" stroke-dasharray="{"" if t==0 else "4 6"}"/><text x="{pl-12}" y="{y(t)+8}" text-anchor="end" fill="#56666F">{"−" if t<0 else ""}{abs(t):,}</text>'.replace(",", ".")
    for i in range(12):
        x = pl + i * bw
        for j, (series, col) in enumerate(((sued, "#15212B"), (ow, "#E39A0B"))):
            v = series[i][1]
            s += f'<rect x="{x + bw*0.14 + j*bw*0.37}" y="{min(y(0), y(v))}" width="{bw*0.33}" height="{max(2, abs(y(v)-y(0)))}" rx="3" fill="{col}"/>'
        s += f'<text x="{x+bw/2}" y="{H-16}" text-anchor="middle" fill="#56666F">{i+1}</text>'
    return s + "</svg>"

def legend(items):
    return '<div style="display:flex;gap:40px;font-size:30px">' + "".join(
        f'<span style="display:flex;align-items:center;gap:12px"><i style="width:26px;height:26px;border-radius:5px;background:{c};display:inline-block"></i>{t}</span>' for c, t in items) + "</div>"

def wheels(n):
    s = str(n)
    return '<div class="wheels">' + "".join(f'<span class="wheel">{d}</span>' for d in s) + "</div>"

D = json.loads((pathlib.Path(__file__).parent / "numbers.json").read_text())
fmt = lambda v: f"{v:,}".replace(",", ".")
de = lambda v: str(v).replace(".", ",")

posts = {}

# ---------- Post 1: Speicher im Winter (7 Slides) ----------
m0 = [r[2] for r in D["monat0"]]; m8 = [r[2] for r in D["monat8"]]
g = [r[0] for r in D["monat8"]]; l = [r[1] for r in D["monat8"]]
S_ = D["sued_heute"]; s15 = S_["sweep"][14]
def summary(items):
    return '<ul class="sum">' + "".join(f"<li><b>{i}</b><span>{t}</span></li>" for i, t in enumerate(items, 1)) + "</ul>"
T = 7; tp = "Speicher im Winter"
posts["post1-juni-dezember"] = [
  frame(f'<h1>Juni <em>{m8[5]} %</em>. Dezember <em>{m8[11]} %</em>.</h1><p class="promise">Was ein Stromspeicher im Winter wirklich schafft.</p>', 1, T, tp),
  frame('<h2>Viele kaufen den Speicher für den Winter.</h2><p>Genau da hilft er am wenigsten. Gerechnet für ein typisches Haus mit 9 kWp und 8 kWh Speicher.</p>', 2, T, tp),
  frame(f'<h2>Sommer fast autark, Winter nicht</h2><p class="muted" style="font-size:32px">Anteil Strom vom eigenen Dach je Monat, in Prozent</p>{monthly_chart(m0, m8)}{legend([("#B9C3CB","ohne Speicher"),("#E39A0B","mit 8 kWh")])}', 3, T, tp),
  frame(f'<h2>Im Dezember fehlt die Sonne</h2><div class="pair"><div class="card"><div class="k">Erzeugung</div><div class="v">{g[11]}</div><div class="d">kWh im Dezember</div></div><div class="card"><div class="k">Verbrauch</div><div class="v">{l[11]}</div><div class="d">kWh im Dezember</div></div></div><p>Was nicht erzeugt wird, kann kein Speicher speichern.</p>', 4, T, tp),
  frame(f'<h2>Größer rettet den Winter nicht</h2><p>Mit 15 statt 8 kWh steigt die Autarkie übers Jahr nur von {S_["s8"]["aut"]} auf {s15[4]} %. Der Speicher kostet aber fast doppelt so viel.</p>', 5, T, tp),
  frame(f'<h2>Kurz gesagt</h2>' + summary(["Im Sommer ist das Haus fast autark.", f"Im Dezember deckt es nur {m8[11]} %.", "Ein größerer Speicher ändert daran kaum etwas.", f"Beste Größe für dieses Haus: {S_['best']} kWh."]), 6, T, tp),
  frame('<h1>Wie sieht das <em>bei deinem Dach</em> aus?</h1><p>Kostenloser Rechner mit Sonnendaten für deine Region. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd 35°, 4.500 kWh/Jahr, 8 kWh Speicher. Sonnendaten PVGIS 2014–2023 (EU-Kommission), eigene Simulation.</p>', 7, T, tp, dark=True),
]

# ---------- Post 2: Süd gegen Ost-West (8 Slides) ----------
O_ = D["ow_heute"]
T = 8; tp = "Süd oder Ost-West"
sw_s = [(r[0], r[3]) for r in S_["sweep"]][:12]; sw_o = [(r[0], r[3]) for r in O_["sweep"]][:12]
posts["post2-sued-ost-west"] = [
  frame('<h1>Ost-West braucht <em>weniger Speicher.</em></h1><p class="promise">Warum oft 4 kWh reichen, wo 8 angeboten werden.</p>', 1, T, tp),
  frame('<h2>Ein zu großer Speicher kostet schnell 2.000 € mehr.</h2><p>Und bringt dir fast nichts zurück. Gerechnet für zwei gleiche Häuser, eins mit Süd-, eins mit Ost-West-Dach.</p>', 2, T, tp),
  frame(f'<h2>Ost-West erzeugt weniger</h2><div class="pair"><div class="card"><div class="k">Süd, 9 kWp</div><div class="v">{fmt(round(S_["gen"],-1))}</div><div class="d">kWh im Jahr</div></div><div class="card"><div class="k">Ost-West, 9 kWp</div><div class="v">{fmt(round(O_["gen"],-1))}</div><div class="d">kWh im Jahr</div></div></div><p>Rund ein Fünftel weniger bei gleicher Leistung.</p>', 3, T, tp),
  frame(f'<h2>Aber zur richtigen Zeit</h2><p>Ost-West liefert morgens und abends, wenn das Haus Strom braucht. Ohne Speicher bleiben {O_["ev0"]} statt {S_["ev0"]} % des Solarstroms im Haus.</p><p class="muted">Mittags bleibt weniger übrig, was in den Speicher könnte.</p>', 4, T, tp),
  frame(f'<h2>Gewinn nach 15 Jahren</h2><p class="muted" style="font-size:32px">in Euro, je Speichergröße von 1 bis 12 kWh</p>{sweep_chart(sw_s, sw_o)}{legend([("#15212B","Süd"),("#E39A0B","Ost-West")])}', 5, T, tp),
  frame(f'<h2>Der teure Fehler: 8 kWh</h2><div class="pair"><div class="card"><div class="k">{O_["best"]} kWh Speicher</div><div class="v">{de(O_["bestPay"])} J.</div><div class="d">bis er sich bezahlt hat</div></div><div class="card"><div class="k">8 kWh Speicher</div><div class="v">{de(O_["s8"]["pay"])} J.</div><div class="d">bis er sich bezahlt hat</div></div></div><p>2.000 € mehr für {O_["s8"]["save"]-O_["bestSave"]} € Ersparnis im Jahr.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary([f"Bei Süd rechnen sich {S_['best']} kWh am besten.", f"Bei Ost-West reichen {O_['best']} kWh.", "Ost-West nutzt mehr Strom direkt.", "Lieber mehr Module als mehr Speicher."]), 7, T, tp),
  frame(f'<h1>Welche Größe passt <em>zu deinem Dach?</em></h1><p>Ausrichtung, Neigung und Verbrauch eingeben. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp, 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {D["price"]} ct, Einspeisung 7,70 ct, 15 Jahre. Sonnendaten PVGIS (EU-Kommission).</p>', 8, T, tp, dark=True),
]

# ---------- Post 3: EEG-Reform (7 Slides) ----------
H_, R_ = D["sued_heute"], D["sued_reform"]
T = 7; tp = "EEG-Reform 2027"
posts["post3-eeg-reform"] = [
  frame('<h1>EEG-Reform: <em>Speicher rechnet sich schneller.</em></h1><p class="promise">Was der Kabinettsentwurf für neue PV-Anlagen heißt.</p>', 1, T, tp),
  frame('<h2>Wer 2027 eine PV-Anlage plant, rechnet mit neuen Regeln.</h2><p>Und dann sieht die Speicherfrage ganz anders aus.</p>', 2, T, tp),
  frame('<h2>Was geplant ist</h2>' + summary(["Keine feste Vergütung mehr nach einer Übergangszeit.", "Ins Netz darf höchstens die Hälfte der Anlagenleistung."]) + '<p class="muted">Kabinettsentwurf vom 29.07.2026. Noch nicht beschlossen.</p>', 3, T, tp),
  frame(f'<h2>Die 50-%-Grenze kostet Strom</h2>{wheels(round(R_["curt0"],-1))}<p>So viele kWh im Jahr gingen bei 9 kWp ohne Speicher verloren. Rund {round(R_["curt0"]/R_["gen"]*100)} % des Solarstroms.</p>', 4, T, tp),
  frame(f'<h2>Der Speicher bezahlt sich schneller</h2><div class="pair"><div class="card"><div class="k">EEG heute</div><div class="v">{de(H_["bestPay"])} J.</div><div class="d">bester Speicher {H_["best"]} kWh</div></div><div class="card"><div class="k">Reform</div><div class="v" style="color:var(--pos)">{de(R_["bestPay"])} J.</div><div class="d">bester Speicher {R_["best"]} kWh</div></div></div><p>Jede selbst genutzte kWh spart {D["price"]} ct. Eingespeist bringt sie nichts mehr.</p>', 5, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Einspeisen lohnt sich kaum noch.", f"Ohne Speicher verpuffen rund {fmt(round(R_['curt0'],-1))} kWh im Jahr.", f"Amortisation: {de(R_['bestPay'])} statt {de(H_['bestPay'])} Jahre.", "Der Speicher darf etwas größer sein."]), 6, T, tp),
  frame(f'<h1>Beide Szenarien <em>für dein Haus.</em></h1><p>Im Rechner zwischen EEG heute und Reform umschalten. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {D["price"]} ct. Reform laut Kabinettsentwurf vom 29.07.2026, Stand November 2026.</p>', 7, T, tp, dark=True),
]

# ---------- Post 5: Faustformel Speichergröße (9 Slides), Ableger zum Artikel stromspeicher-groesse-berechnen ----------
import subprocess
_js = r"""
const S=require(process.argv[1]);
const b={region:"4",tilt:35,ev:0,evTime:"eve",bat:6,bprice:500,life:15,price:%s,feed:7.7,feedLimit:0};
const e=(cons,kwp)=>S.evaluate({...b,cons,roofs:[{kwp,tilt:35,aspect:0}]});
const at=(r,c)=>r.sweep[c-1];
const out={};
for(const kwp of [6,9,12]){const r=e(4500,kwp);out["k"+kwp]={best:r.best.cap,bestNet:Math.round(r.best.net),rule:kwp,ruleNet:Math.round(at(r,kwp).net)};}
const r=e(4500,9);
out.std={best:[r.best.cap,Math.round(r.best.net)],v1:[5,Math.round(at(r,5).net)],v15:[7,Math.round(at(r,7).net)],kwp:[9,Math.round(at(r,9).net)]};
out.big={aut6:Math.round(at(r,6).r.autarky*100),aut10:Math.round(at(r,10).r.autarky*100),save:Math.round(at(r,10).save-at(r,6).save),cost:at(r,10).cost-at(r,6).cost,net:Math.round(at(r,6).net-at(r,10).net)};
console.log(JSON.stringify(out));
"""
_price = float(__import__("re").search(r'id="price"[^>]*value="([^"]+)"', (SITE / "src/body.html").read_text()).group(1))
F = json.loads(subprocess.run(["node", "-e", _js % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
def hbars(rows, lo=0, hi=3000):
    """Waagerechte Balken: rows = [(Beschriftung, Wert, Farbe, fett)]."""
    W, rh, lw = 820, 92, 0
    s = f'<svg width="{W}" height="{len(rows)*rh}" viewBox="0 0 {W} {len(rows)*rh}" font-family="Source Sans 3">'
    for i, (lab, v, col, bold) in enumerate(rows):
        y = i * rh
        w = (W - 190) * (v - lo) / (hi - lo)
        s += (f'<text x="0" y="{y+30}" font-size="30" fill="#15212B" font-weight="{700 if bold else 400}">{lab}</text>'
              f'<rect x="0" y="{y+44}" width="{max(4,w)}" height="34" rx="4" fill="{col}"/>'
              f'<text x="{w+16}" y="{y+72}" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#15212B">+{fmt(v)} €</text>')
    return s + "</svg>"
T = 9; tp = "Speichergröße"
k6, k9, k12, st, bg = F["k6"], F["k9"], F["k12"], F["std"], F["big"]
loss12 = k12["bestNet"] - k12["ruleNet"]
posts["post5-faustformel"] = [
  frame('<h1>1 kWh je kWp? <em>Lieber nicht.</em></h1><p class="promise">Welche Faustformel für die Speichergröße wirklich passt. Hab’s durchgerechnet.</p>', 1, T, tp),
  frame(f'<h2>Diese Faustregel kostet hier</h2>{wheels(loss12)}<p>Euro in 15 Jahren. 4.500 kWh Verbrauch, 12&nbsp;kWp auf dem Dach. Die Regel sagt {k12["rule"]}&nbsp;kWh Speicher, am meisten bleibt bei {k12["best"]} kWh.</p>', 2, T, tp),
  frame('<h2>Drei Faustformeln kursieren</h2>' + summary(["1 kWh je 1.000 kWh Verbrauch", "1,5 kWh je 1.000 kWh Verbrauch", "1 kWh je kWp Anlagenleistung"]) + '<p class="muted">Ich hab alle drei gegen eine Jahressimulation in 5-Minuten-Schritten gerechnet.</p>', 3, T, tp),
  frame(f'<h2>Im Normalfall liegen alle nah dran</h2><p class="muted" style="font-size:32px">4.500 kWh, 9 kWp Süd. Bilanz nach 15 Jahren</p>'
        + hbars([(f"Beste Größe: {st['best'][0]} kWh", st["best"][1], "#E39A0B", True), (f"1 kWh je 1.000 kWh: {st['v1'][0]} kWh", st["v1"][1], "#B9C3CB", False),
                 (f"1,5 kWh je 1.000 kWh: {st['v15'][0]} kWh", st["v15"][1], "#B9C3CB", False), (f"1 kWh je kWp: {st['kwp'][0]} kWh", st["kwp"][1], "#B9C3CB", False)]), 4, T, tp),
  frame('<h2>Je größer das Dach, desto teurer</h2><p class="muted" style="font-size:32px">4.500 kWh Verbrauch. Bilanz nach 15 Jahren</p>'
        + hbars([(f"6 kWp: beste Größe {k6['best']} kWh", k6["bestNet"], "#E39A0B", True), (f"6 kWp: Regel {k6['rule']} kWh", k6["ruleNet"], "#B9C3CB", False),
                 (f"9 kWp: beste Größe {k9['best']} kWh", k9["bestNet"], "#E39A0B", True), (f"9 kWp: Regel {k9['rule']} kWh", k9["ruleNet"], "#B9C3CB", False),
                 (f"12 kWp: beste Größe {k12['best']} kWh", k12["bestNet"], "#E39A0B", True), (f"12 kWp: Regel {k12['rule']} kWh", k12["ruleNet"], "#B9C3CB", False)]), 5, T, tp),
  frame(f'<h2>Der Abend zählt, nicht das Dach</h2><p>Der Speicher spart nur mit Strom, den du abends und nachts brauchst. Bei 4.500&nbsp;kWh bleibt die beste Größe {k9["best"]}&nbsp;kWh, mit 9 und mit 12&nbsp;kWp.</p>', 6, T, tp),
  frame(f'<h2>Größer sieht nur besser aus</h2><div class="pair"><div class="card"><div class="k">Autarkie, 10 statt 6 kWh</div><div class="v" style="font-size:72px;white-space:nowrap">{bg["aut6"]}&nbsp;→ {bg["aut10"]}&nbsp;%</div><div class="d">klingt nach viel</div></div><div class="card"><div class="k">Bilanz nach 15 Jahren</div><div class="v" style="color:var(--neg)">−{fmt(bg["net"])} €</div><div class="d">gegenüber 6 kWh</div></div></div><p>{bg["save"]} € mehr Ersparnis im Jahr, aber {fmt(bg["cost"])} € mehr Kaufpreis.</p>', 7, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Rechne mit deinem Verbrauch, nicht mit kWp.", "Rund 1 kWh je 1.000 kWh passt meist.", "E-Auto lädt abends? Eher größer.", "Ost-West-Dach? Eher kleiner."]), 8, T, tp),
  frame(f'<h1>Wie viel kWh <em>für deinen Verbrauch?</em></h1><p>Der Rechner probiert 1 bis 15 kWh durch. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, Süd 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {de(_price).rstrip("0").rstrip(",")} ct, Einspeisung 7,70 ct, 15 Jahre. Sonnendaten PVGIS (EU-Kommission), eigene Simulation.</p>', 9, T, tp, dark=True),
]

# ---------- Post 6: Stromsteuer bleibt (9 Slides), Stand 13.11.2026 ----------
_js6 = r"""
const S=require(process.argv[1]);const P=%s;const cut=(2.05-0.1)*1.19;
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,evTime:"eve",bat:6,bprice:500,life:15,feed:7.7,feedLimit:0};
const a=S.evaluate({...b,price:P}),c=S.evaluate({...b,price:P-cut});
const s=r=>r.sweep[a.best.cap-1];
console.log(JSON.stringify({cut:cut,pc:P-cut,best:a.best.cap,bestCut:c.best.cap,
 bill0:4500*cut/100,billPV:a.base.grid*cut/100,billBat:s(a).r.grid*cut/100,
 pay:s(a).payback,payCut:s(c).payback,net:s(a).net,netCut:s(c).net,save:s(a).save,saveCut:s(c).save}));
"""
G = json.loads(subprocess.run(["node", "-e", _js6 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
d1 = lambda v: f"{v:.1f}".replace(".", ",")
d2 = lambda v: f"{v:.2f}".replace(".", ",")
def ebars(rows, hi):
    W, rh = 820, 92
    s = f'<svg width="{W}" height="{len(rows)*rh}" viewBox="0 0 {W} {len(rows)*rh}" font-family="Source Sans 3">'
    for i, (lab, v, col, bold) in enumerate(rows):
        y = i * rh; w = (W - 190) * v / hi
        s += (f'<text x="0" y="{y+30}" font-size="30" fill="#15212B" font-weight="{700 if bold else 400}">{lab}</text>'
              f'<rect x="0" y="{y+44}" width="{max(4,w)}" height="34" rx="4" fill="{col}"/>'
              f'<text x="{w+16}" y="{y+72}" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#15212B">{round(v)} €</text>')
    return s + "</svg>"
T = 9; tp = "Stromsteuer"
pr = de(_price).rstrip("0").rstrip(",")
posts["post6-stromsteuer"] = [
  frame('<h1>Stromsteuer bleibt. <em>Was heißt das für den Speicher?</em></h1><p class="promise">Was eine Senkung gebracht hätte. Hab’s durchgerechnet.</p>', 1, T, tp),
  frame(f'<h2>So viel hätte die Senkung gespart</h2>{wheels(round(G["bill0"]))}<p>Euro im Jahr, bei 4.500&nbsp;kWh Verbrauch ohne PV-Anlage. Für Haushalte bleibt die Steuer aber vorerst, wie sie ist.</p>', 2, T, tp),
  frame('<h2>Was entschieden ist</h2>' + summary(["Für Haushalte bleibt es bei 2,05&nbsp;ct je kWh.", "Die Senkung aufs EU-Minimum von 0,1&nbsp;ct fehlt im Haushalt 2027."]) + '<p class="muted" style="font-size:34px">Stand 13.11.2026. Noch nicht endgültig: Koalitionsausschuss am 17.11., Bundestag 24. bis 27.11.</p>', 3, T, tp),
  frame(f'<h2>Strom wäre {d2(G["cut"])} ct billiger</h2><div class="pair"><div class="card"><div class="k">Steuer bleibt</div><div class="v">{pr} ct</div><div class="d">je kWh, Beispielpreis</div></div><div class="card"><div class="k">mit Senkung</div><div class="v">{d1(G["pc"])} ct</div><div class="d">je kWh</div></div></div><p>1,95 ct weniger Steuer, dazu fällt die Umsatzsteuer darauf weg.</p>', 4, T, tp),
  frame(f'<h2>Mit PV merkst du’s weniger</h2><p class="muted" style="font-size:32px">Ersparnis durch die Senkung, Euro im Jahr</p>'
        + ebars([("ohne PV-Anlage", G["bill0"], "#B9C3CB", False), ("9 kWp, ohne Speicher", G["billPV"], "#B9C3CB", False), (f"9 kWp, {G['best']} kWh Speicher", G["billBat"], "#E39A0B", True)], G["bill0"])
        + '<p>Wer weniger Netzstrom kauft, zahlt auch weniger Stromsteuer.</p>', 5, T, tp),
  frame(f'<h2>Der Speicher rechnet sich schneller</h2><div class="pair"><div class="card"><div class="k">Steuer bleibt</div><div class="v" style="color:var(--pos)">{d1(G["pay"])} J.</div><div class="d">bis {G["best"]} kWh bezahlt sind</div></div><div class="card"><div class="k">mit Senkung</div><div class="v">{d1(G["payCut"])} J.</div><div class="d">bis {G["best"]} kWh bezahlt sind</div></div></div><p>Jede kWh aus dem Speicher ersetzt Netzstrom. Je teurer der, desto mehr spart sie.</p>', 6, T, tp),
  frame(f'<h2>Die beste Größe bleibt gleich</h2><p>{G["best"]}&nbsp;kWh sind in beiden Fällen die beste Größe. Nach 15 Jahren bleiben {fmt(round(G["net"]))} € statt {fmt(round(G["netCut"]))} € übrig.</p><p class="muted">Für deine Planung ändert die Entscheidung also wenig. Wär die Steuer gesunken, hätte sich der Speicher etwas später bezahlt.</p>', 7, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Die Stromsteuer bleibt vorerst bei 2,05&nbsp;ct.", f"Eine Senkung hätte Strom um {d2(G['cut'])}&nbsp;ct billiger gemacht.", f"Der Speicher bezahlt sich so in {d1(G['pay'])} statt {d1(G['payCut'])}&nbsp;Jahren.", "An der passenden Größe ändert das&nbsp;nichts."]), 8, T, tp),
  frame(f'<h1>Rechne mit <em>deinem Strompreis.</em></h1><p>Im Rechner den Strompreis verschieben und sehen, was sich ändert. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre. Stromsteuer: § 3 StromStG, EU-Minimum 0,1 ct (Richtlinie 2003/96/EG). Stand 13.11.2026.</p>', 9, T, tp, dark=True),
]

# ---------- Post 7: Rechner an echten Häusern geprüft (10 Slides), Ableger zum Artikel stromspeicher-rechner-test-echte-daten ----------
# Messwerte (eigene Anlage, SENEC-Export, Prüfjahr 26.10.2025–25.10.2026) und WPuQ-Ergebnisse stehen im Projekt unter
# claude/sim-pruefung-eigene-anlage.md; Ost-West und Standard-Beispiel rechnet sim.js hier live.
_js7 = r"""
const S=require(process.argv[1]);const P=%s;
const b={region:"4",cons:4500,ev:0,evTime:"eve",bat:6,bprice:500,life:15,price:P,feed:7.7,feedLimit:0};
const s=S.evaluate({...b,roofs:[{kwp:9,tilt:35,aspect:0}]}),o=S.evaluate({...b,roofs:[{kwp:4.5,tilt:35,aspect:-90},{kwp:4.5,tilt:35,aspect:90}]});
console.log(JSON.stringify({sBest:s.best.cap,sNet:Math.round(s.best.net),oBest:o.best.cap}));
"""
K = json.loads(subprocess.run(["node", "-e", _js7 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
M = {"gemessen": 1860, "vorher": 2819, "heute": 1735, "netzMess": 9493, "netzSim": 9716, "julAlt": 11, "julMess": 41, "haus10": 76, "sim10": 77}
def kbars(rows, hi):
    W, rh = 820, 92
    s = f'<svg width="{W}" height="{len(rows)*rh}" viewBox="0 0 {W} {len(rows)*rh}" font-family="Source Sans 3">'
    for i, (lab, v, col, bold) in enumerate(rows):
        y = i * rh; w = (W - 230) * v / hi
        s += (f'<text x="0" y="{y+30}" font-size="30" fill="#15212B" font-weight="{700 if bold else 400}">{lab}</text>'
              f'<rect x="0" y="{y+44}" width="{max(4,w)}" height="34" rx="4" fill="{col}"/>'
              f'<text x="{w+16}" y="{y+72}" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#15212B">{fmt(v)} kWh</text>')
    return s + "</svg>"
T = 10; tp = "Rechner geprüft"
posts["post7-rechner-geprueft"] = [
  frame('<h1>Ich hab meinen Rechner <em>nachgeprüft.</em></h1><p class="promise">An meiner eigenen Anlage und 30 echten Häusern. Zwei Fehler gefunden.</p>', 1, T, tp),
  frame(f'<h2>So viel Netzstrom ersetzt mein Speicher</h2>{wheels(M["gemessen"])}<p>kWh im Jahr, gemessen. Mein Rechner hatte für dasselbe Haus {fmt(M["vorher"])} kWh ausgegeben. Das war mir zu viel.</p>', 2, T, tp),
  frame('<h2>Das Setup</h2>' + summary(["12,92 kWp Ost-West, 45° Neigung", "10 kWh Speicher", "Wärmepumpe, Pool und E-Auto an einem Zähler", "Messwerte alle 5 Minuten, seit 2021"]), 3, T, tp),
  frame(f'<h2>Der Speicher selbst rechnet richtig</h2><div class="pair"><div class="card"><div class="k">Netzbezug gemessen</div><div class="v">{fmt(M["netzMess"])}</div><div class="d">kWh an 336 Tagen</div></div><div class="card"><div class="k">Rechner, mit meinen Daten</div><div class="v">{fmt(M["netzSim"])}</div><div class="d">kWh, 2,3 % daneben</div></div></div><p>Gibt man dem Rechner echte Erzeugung und echten Verbrauch, passt es.</p>', 4, T, tp),
  frame(f'<h2>Fehler 1: die Wärmepumpe</h2><p class="muted" style="font-size:32px">Netzstrom, den der Speicher im Jahr ersetzt</p>'
        + kbars([("Gemessen", M["gemessen"], "#15212B", True), ("Rechner vorher", M["vorher"], "#B9C3CB", False), ("Rechner heute", M["heute"], "#E39A0B", True)], M["vorher"])
        + '<p>Der Rechner kannte nur kurze Haushaltsspitzen. Wärmepumpe und Pool laufen aber gleichmäßig. Jetzt trägst du sie getrennt ein.</p>', 5, T, tp),
  frame(f'<h2>Fehler 2: das Wetter</h2><div class="pair"><div class="card"><div class="k">Trübste Julitage, Rechner vorher</div><div class="v">{M["julAlt"]} %</div><div class="d">eines normalen Tages</div></div><div class="card"><div class="k">Gemessen (PVGIS, 10 Jahre)</div><div class="v" style="color:var(--pos)">{M["julMess"]} %</div><div class="d">eines normalen Tages</div></div></div><p>Der Sommer war im Rechner viel zu wechselhaft. Jetzt nimmt er Sonne und Wolken aus einem echten Jahr, Stunde für Stunde.</p>', 6, T, tp),
  frame(f'<h2>Gegenprobe: 30 fremde Häuser</h2><div class="pair"><div class="card"><div class="k">Gemessen</div><div class="v">{M["haus10"]} %</div><div class="d">Autarkie mit 10 kWh</div></div><div class="card"><div class="k">Rechner</div><div class="v" style="color:var(--sun-ink)">{M["sim10"]} %</div><div class="d">Autarkie mit 10 kWh</div></div></div><p>Minutenwerte vom Institut für Solarenergieforschung Hameln. Mit Speicher liegt der Rechner jetzt auf 1–2 Punkte genau.</p>', 7, T, tp),
  frame(f'<h2>Eine Korrektur an euch</h2><p>Am 09.11. hab ich geschrieben: Bei Ost-West reichen 4&nbsp;kWh. Mit dem geprüften Rechner sind es {K["oBest"]}&nbsp;kWh.</p><p class="muted">Beim Süddach bleibt es bei {K["sBest"]}&nbsp;kWh, nach 15 Jahren bleiben {fmt(K["sNet"])}&nbsp;€ übrig.</p>', 8, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Der Speicher-Teil stimmte schon.", "Wärmepumpe und Wetter waren falsch, jetzt behoben.", "30 echte Häuser: 1–2 Punkte genau.", f"Ost-West: {K['oBest']} statt 4 kWh."]), 9, T, tp),
  frame(f'<h1>Der ganze Test <em>mit allen Zahlen.</em></h1><p>Setup, Messwerte, beide Fehler und die 30 Häuser. Im Artikel auf speicherklar.de. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Eigene Messwerte: SENEC-Export, 26.10.2025–25.10.2026. Vergleichshäuser: WPuQ, ISFH 2019, CC BY 4.0. Wetter: PVGIS-SARAH3 (EU-Kommission). Beispiel: Ruhrgebiet, 9 kWp, 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre.</p>', 10, T, tp, dark=True),
]

# ---------- Post 8: Was darf ein Speicher pro kWh kosten? (8 Slides), Ableger zum Artikel stromspeicher-preis-pro-kwh ----------
_js8 = r"""
const S=require(process.argv[1]);const P=%s;
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,evTime:"eve",bat:6,bprice:500,life:15,price:P,feed:7.7,feedLimit:0};
const r=S.evaluate(b);const cap={};
for(const c of [4,6,8,10,12]){const s=r.sweep[c-1];cap[c]={save:s.save,max:s.save*15/c,cyc:s.extraSelf/c};}
const pr={};for(const bp of [300,500,700,1000]){const q=S.evaluate({...b,bprice:bp});pr[bp]={best:q.best.cap,net:q.best.net,net10:q.sweep[9].net};}
console.log(JSON.stringify({cap,pr}));
"""
Q = json.loads(subprocess.run(["node", "-e", _js8 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
QC, QP = Q["cap"], Q["pr"]
def pbars(rows, hi, unit):
    W, rh = 820, 92
    s = f'<svg width="{W}" height="{len(rows)*rh}" viewBox="0 0 {W} {len(rows)*rh}" font-family="Source Sans 3">'
    for i, (lab, v, col, bold) in enumerate(rows):
        y = i * rh; w = (W - 230) * v / hi
        s += (f'<text x="0" y="{y+30}" font-size="30" fill="#15212B" font-weight="{700 if bold else 400}">{lab}</text>'
              f'<rect x="0" y="{y+44}" width="{max(4,w)}" height="34" rx="4" fill="{col}"/>'
              f'<text x="{w+16}" y="{y+72}" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#15212B">{unit(v)}</text>')
    return s + "</svg>"
T = 8; tp = "Speicherpreis"
m10 = round(QC["10"]["max"]); m6 = round(QC["6"]["max"])
posts["post8-preis-pro-kwh"] = [
  frame('<h1>Was darf Speicher <em>pro kWh kosten?</em></h1><p class="promise">Jede Größe hat einen Höchstpreis. Hab’s für ein Beispielhaus durchgerechnet.</p>', 1, T, tp),
  frame(f'<h2>Ab hier bringen 10&nbsp;kWh nichts mehr</h2>{wheels(m10)}<p>Euro je kWh. Kostet ein 10-kWh-Speicher mehr, holt er seine Kosten in 15 Jahren nicht wieder rein.</p>', 2, T, tp),
  frame('<h2>Jede Größe hat einen Höchstpreis</h2><p class="muted" style="font-size:32px">Preis je kWh, bei dem nach 15 Jahren genau null bleibt</p>'
        + pbars([(f"{c} kWh Speicher", QC[str(c)]["max"], "#E39A0B" if c == 6 else "#B9C3CB", c == 6) for c in (4, 6, 8, 10, 12)], QC["4"]["max"], lambda v: f"{fmt(round(v))} €")
        + '<p>Je größer der Speicher, desto weniger darf jede kWh kosten.</p>', 3, T, tp),
  frame('<h2>Teurer heißt: kleiner kaufen</h2><p class="muted" style="font-size:32px">Beste Größe und Bilanz nach 15 Jahren</p>'
        + pbars([(f"{fmt(bp)} €/kWh: beste Größe {QP[str(bp)]['best']} kWh", QP[str(bp)]["net"], "#E39A0B" if bp == 500 else "#B9C3CB", bp == 500) for bp in (300, 500, 700, 1000)], QP["300"]["net"], lambda v: f"+{fmt(round(v))} €")
        + '<p>Ein teurer Speicher ist kein Fehlkauf. Er sollte nur kleiner sein.</p>', 4, T, tp),
  frame(f'<h2>Warum große Speicher kippen</h2><div class="pair"><div class="card"><div class="k">6 kWh Speicher</div><div class="v">{round(QC["6"]["cyc"])}</div><div class="d">volle Zyklen im Jahr</div></div><div class="card"><div class="k">10 kWh Speicher</div><div class="v" style="color:var(--sun-ink)">{round(QC["10"]["cyc"])}</div><div class="d">volle Zyklen im Jahr</div></div></div><p>Jede zusätzliche kWh wird seltener voll. Sie kostet gleich viel, spart aber weniger.</p>', 5, T, tp),
  frame('<h2>So rechnest du dein Angebot</h2><p>Aufpreis für den Speicher geteilt durch die <b>nutzbare</b> Kapazität.</p><div class="pair"><div class="card"><div class="k">Aufpreis Speicher</div><div class="v" style="font-size:80px">6.500 €</div><div class="d">10 kWh nutzbar</div></div><div class="card"><div class="k">je kWh</div><div class="v" style="font-size:80px;color:var(--sun-ink)">650 €</div><div class="d">knapp unter der Grenze</div></div></div><p class="muted">Kein eigener Posten im Angebot? Frag nach dem Preis ohne Speicher.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary([f"6 kWh dürfen bis {fmt(m6)}&nbsp;€ je kWh kosten.", f"10 kWh nur bis {m10}&nbsp;€ je kWh.", "Teurer Speicher? Dann kleiner kaufen.", "Immer mit nutzbarer Kapazität rechnen."]), 7, T, tp),
  frame(f'<h1>Ist dein Angebot <em>zu teuer?</em></h1><p>Der Angebots-Check ordnet den Preis je kWh kostenlos ein, als Ampel. Speicherklar Pro findet dazu die passende Größe für PV-Anlage und Speicher. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd 35°, 4.500 kWh/Jahr, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre, ohne Zinsen und Alterung. Sonnendaten PVGIS (EU-Kommission), eigene Simulation.</p>', 8, T, tp, dark=True),
]

# ---------- Post 9: Ein Haus, drei Orte (10 Slides): Standard-Haus Ruhrgebiet nur umgezogen, NICHT die Profil-Häuser Oberbayern/Schleswig-Holstein, Auftakt der Beispielhäuser Oberbayern / Schleswig-Holstein (Faktenblatt 16.11.2026) ----------
_js9 = r"""
const S=require(process.argv[1]);const P=%s;
const b={roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,hp:0,evTime:"eve",bat:6,bprice:500,life:15,price:P,feed:7.7,feedLimit:0};
const o={};
for(const r of ["8","4","2"]){const e=S.evaluate({...b,region:r}),d=S.dayProfile({...b,region:r},6);
 const g=m=>d[m].gen.reduce((a,x)=>a+x,0);
 o[r]={kwh:e.base.gen/9,best:e.best.cap,net:e.best.net,pb:e.best.payback,jun:g(5),dez:g(11),socJun:Math.max(...d[5].soc),socDez:Math.max(...d[11].soc),
   c3:S.evaluate({...b,region:r,cons:3000}).best.cap,c6:S.evaluate({...b,region:r,cons:6000}).best.cap};}
console.log(JSON.stringify(o));
"""
R = json.loads(subprocess.run(["node", "-e", _js9 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
ORTE = [("8", "Oberbayern"), ("4", "Ruhrgebiet"), ("2", "Schleswig-Holstein")]
assert len({R[k]["best"] for k, _ in ORTE}) == 1, "beste Größe nicht mehr überall gleich, Post umschreiben"
BEST = R["4"]["best"]; DIFF = round(R["8"]["net"]) - round(R["2"]["net"])
d1 = lambda v: de(round(v, 1))
def table3(k1, k2, h1, h2, f):
    th = 'style="text-align:right;font-family:JetBrains Mono;font-size:26px;color:var(--muted);font-weight:500;padding:0 0 10px"'
    rows = "".join(f'<tr style="border-top:1px solid var(--line)"><td style="padding:14px 0">{n}</td><td style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%">{f(R[k][k1])}</td><td style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%">{f(R[k][k2])}</td></tr>' for k, n in ORTE)
    return f'<div class="card" style="padding:28px 36px"><table style="width:100%;border-collapse:collapse;font-size:38px"><tr><td></td><td {th}>{h1}</td><td {th}>{h2}</td></tr>{rows}</table></div>'
T = 10; tp = "Drei Orte"
posts["post9-drei-orte"] = [
  frame('<h1>Ein Haus. <em>Drei Orte.</em></h1><p class="promise">Ich hab mein Beispielhaus aus dem Ruhrgebiet nach Oberbayern und Schleswig-Holstein verschoben.</p>', 1, T, tp),
  frame(f'<h2>So groß ist der beste Speicher</h2>{wheels(BEST)}<p>kWh. In Oberbayern, im Ruhrgebiet und in Schleswig-Holstein. Überall gleich.</p>', 2, T, tp),
  frame('<h2>Mein Standard-Haus, dreimal umgezogen</h2>' + summary(["9 kWp, Süddach, 35° Neigung", "4.500 kWh Verbrauch im Jahr", "Speicher 500 € je kWh inkl. Einbau"]) + '<p>Dach, Verbrauch, Preise: alles gleich. Nur der Ort wechselt.</p>', 3, T, tp),
  frame('<h2>Im Süden gibt’s mehr Sonne</h2><p class="muted" style="font-size:32px">Ertrag je kWp im Jahr</p>'
        + pbars([(n, R[k]["kwh"], "#E39A0B" if k == "4" else "#B9C3CB", k == "4") for k, n in ORTE], R["8"]["kwh"], lambda v: f"{fmt(round(v))} kWh")
        + f'<p>Oberbayern holt rund {round((R["8"]["kwh"]/R["2"]["kwh"]-1)*100)} % mehr raus als Schleswig-Holstein.</p>', 4, T, tp),
  frame(f'<h2>Aber fast nur im Winter</h2><p class="muted" style="font-size:32px">Erzeugung an einem Durchschnittstag, kWh</p>{table3("jun", "dez", "JUNI", "DEZEMBER", d1)}<p>Im Sommer liegen alle drei gleichauf. Im Dezember erzeugt Oberbayern doppelt so viel wie der Norden.</p>', 5, T, tp),
  frame(f'<h2>Und der Speicher?</h2><p class="muted" style="font-size:32px">So voll ist der {BEST}-kWh-Speicher am Nachmittag, Durchschnittstag</p>{table3("socJun", "socDez", "JUNI", "DEZEMBER", lambda v: f"{round(v*100)} %")}<p>Im Sommer wird er überall voll, im Winter nirgends. Mehr Sonne im Süden ändert daran nichts.</p>', 6, T, tp),
  frame('<h2>Der Ort ändert das Plus</h2><p class="muted" style="font-size:32px">Bilanz mit ' + str(BEST) + ' kWh nach 15 Jahren</p>'
        + pbars([(f'{n}, bezahlt nach {d1(R[k]["pb"])} J.', R[k]["net"], "#E39A0B" if k == "4" else "#B9C3CB", k == "4") for k, n in ORTE], R["8"]["net"], lambda v: f"+{fmt(round(v))} €")
        + f'<p>{fmt(DIFF)} € Unterschied. Vom gleichen Speicher.</p>', 7, T, tp),
  frame(f'<h2>Die Größe ändert dein Verbrauch</h2><p class="muted" style="font-size:32px">Beste Größe im Ruhrgebiet, sonst gleiches Haus</p>' + summary([f"3.000 kWh im Jahr: {R['4']['c3']} kWh", f"4.500 kWh im Jahr: {BEST} kWh", f"6.000 kWh im Jahr: {R['4']['c6']} kWh"]) + '<p>Der Speicher deckt deinen Abend. Wie viel du abends brauchst, hängt nicht am Wohnort.</p>', 8, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary([f"Gleiches Haus, drei Orte: überall {BEST} kWh.", "Süden: mehr Sonne, vor allem im Winter.", f"Der Ort macht {fmt(DIFF)} € Unterschied.", "Die Größe hängt am Verbrauch."]), 9, T, tp),
  frame(f'<h1>Rechne dein Haus <em>an deinem Ort.</em></h1><p>Im kostenlosen Rechner auf speicherklar.de wählst du deine Region. Ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: 9 kWp Süd, 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre, ohne Zinsen und Alterung. Regionen im Rechner: München/Oberbayern, Ruhrgebiet/Westfalen, Schleswig-Holstein/Niedersachsen-Nord. Sonnendaten PVGIS (EU-Kommission), eigene Simulation.</p>', 10, T, tp, dark=True),
]

# ---------- Post 10: Stromsteuer sinkt doch (9 Slides), Stand 18.11.2026, ersetzt post6, Titel: Bernstein ----------
_js10 = r"""
const S=require(process.argv[1]);const P=%s;const cut=(2.05-0.1)*1.19;
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,evTime:"eve",bat:6,bprice:500,life:15,feed:7.7,feedLimit:0};
const a=S.evaluate({...b,price:P}),c=S.evaluate({...b,price:P-cut});
const best=a.best.cap, x=a.sweep[best-1], y=c.sweep[best-1];
// Senkung nur 2027: ein Jahr mit gesenktem Preis, danach 14 Jahre mit heutigem Preis (sim.js rechnet ohne Preissteigerung)
const net27=y.save+(b.life-1)*x.save-x.cost, pay27=1+(x.cost-y.save)/x.save;
console.log(JSON.stringify({cut:cut,pc:P-cut,best:best,bestCut:c.best.cap,
 bill0:4500*cut/100,billPV:a.base.grid*cut/100,billBat:x.r.grid*cut/100,
 pay:x.payback,pay27:pay27,payCut:y.payback,net:x.net,net27:net27,netCut:y.net}));
"""
H = json.loads(subprocess.run(["node", "-e", _js10 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
assert H["best"] == H["bestCut"]
T = 9; tp = "Stromsteuer"
posts["post10-stromsteuer-sinkt"] = [
  frame(f'<h1>Stromsteuer sinkt doch. <em>Dein Speicher bleibt bei {H["best"]} kWh.</em></h1><p class="promise">Am 13.11. stand hier noch was anderes. Ich hab neu gerechnet.</p>', 1, T, tp, amber=True),
  frame(f'<h2>So groß bleibt der beste Speicher</h2>{wheels(H["best"])}<p>kWh. Mit und ohne Senkung. Die Steuer ändert, wann sich der Speicher bezahlt. Nicht, wie groß er sein sollte.</p>', 2, T, tp),
  frame('<h2>Was jetzt beschlossen ist</h2>' + summary(["Koalition einig: Stromsteuer für alle runter auf 0,1&nbsp;ct je kWh.", "Bezahlt ist das bisher nur für 2027.", "Dauerhaft ist geplant, aber nicht gesichert."]) + '<p class="muted" style="font-size:34px">Stand 18.11.2026. Noch kein Gesetz: Der Bundestag stimmt am 27.11. über den Haushalt ab.</p>', 3, T, tp),
  frame(f'<h2>Strom wird {d2(H["cut"])} ct billiger</h2><div class="pair"><div class="card"><div class="k">heute</div><div class="v" style="white-space:nowrap">{pr} ct</div><div class="d">je kWh, Beispielpreis</div></div><div class="card"><div class="k">mit Senkung</div><div class="v" style="white-space:nowrap;font-size:80px">{d2(H["pc"])} ct</div><div class="d">je kWh</div></div></div><p>1,95 ct weniger Steuer, dazu fällt die Umsatzsteuer darauf weg. Wenn dein Versorger das voll weitergibt.</p>', 4, T, tp),
  frame(f'<h2>Mit PV merkst du’s weniger</h2><p class="muted" style="font-size:32px">Ersparnis durch die Senkung, Euro im Jahr</p>'
        + ebars([("ohne PV-Anlage", H["bill0"], "#B9C3CB", False), ("9 kWp, ohne Speicher", H["billPV"], "#B9C3CB", False), (f"9 kWp, {H['best']} kWh Speicher", H["billBat"], "#E39A0B", True)], H["bill0"])
        + '<p>Wer kaum noch Netzstrom kauft, zahlt auch kaum noch Stromsteuer.</p>', 5, T, tp),
  frame(f'<h2>Der Speicher braucht etwas länger</h2><p class="muted" style="font-size:32px">Bis {H["best"]} kWh Speicher bezahlt sind, Jahre</p>'
        + pbars([("ohne Senkung", H["pay"], "#B9C3CB", False), ("Senkung nur 2027", H["pay27"], "#E39A0B", True), ("Senkung dauerhaft", H["payCut"], "#B9C3CB", False)], H["payCut"], lambda v: f"{d1(v)} J.")
        + '<p>Billigerer Netzstrom heißt: Jede kWh aus dem Speicher spart ein bisschen weniger.</p>', 6, T, tp),
  frame(f'<h2>Lohnt sich trotzdem</h2><p class="muted" style="font-size:32px">Bilanz mit {H["best"]} kWh nach 15 Jahren</p>'
        + pbars([("ohne Senkung", H["net"], "#B9C3CB", False), ("Senkung nur 2027", H["net27"], "#E39A0B", True), ("Senkung dauerhaft", H["netCut"], "#B9C3CB", False)], H["net"], lambda v: f"+{fmt(round(v))} €")
        + f'<p>Gilt die Senkung nur 2027, merkst du sie beim Speicher kaum. Bleibt sie, sind es {fmt(round(H["net"]-H["netCut"]))} € weniger in 15 Jahren.</p>', 7, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Die Stromsteuer soll 2027 auf 0,1&nbsp;ct sinken.", f"Strom wird dann {d2(H['cut'])}&nbsp;ct billiger.", f"Der Speicher bezahlt sich in {d1(H['pay27'])} statt {d1(H['pay'])}&nbsp;Jahren, dauerhaft gesenkt in&nbsp;{d1(H['payCut'])}.", f"Die beste Größe bleibt {H['best']}&nbsp;kWh."]), 8, T, tp),
  frame(f'<h1>Rechne mit <em>deinem neuen Strompreis.</em></h1><p>Im Rechner den Strompreis ändern und sehen, was sich tut. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd 35°, 4.500 kWh/Jahr, Speicher 500 €/kWh, Strom {pr} ct, mit Senkung {d2(H["pc"])} ct, Einspeisung 7,70 ct, 15 Jahre, ohne weitere Preisänderungen. „Nur 2027“: ein Jahr gesenkt, danach {pr} ct. Stromsteuer: § 3 StromStG, EU-Minimum 0,1 ct. Beschluss Koalitionsausschuss laut t-online/ZDFheute, Stand 18.11.2026.</p>', 9, T, tp, dark=True),
]

# ---------- Post 11: Lohnt sich ein Speicher im Norden? Haus Schleswig-Holstein (Profil-Haus aus dem Faktenblatt, NICHT das umgezogene Standard-Haus aus post9), Titel: Bernstein ----------
_js11 = r"""
const S=require(process.argv[1]);const P=%s;
const b={region:"2",roofs:[{kwp:4,tilt:35,aspect:-90},{kwp:4,tilt:35,aspect:90}],cons:3000,ev:0,hp:0,evTime:"eve",bat:3,bprice:500,life:15,price:P,feed:7.7,feedLimit:0};
const e=S.evaluate(b), r4=S.evaluate({...b,region:"4"});
const sw={};for(const x of e.sweep)sw[x.cap]={net:x.net,pb:x.payback,aut:x.r.autarky,cost:x.cost};
console.log(JSON.stringify({kwh:e.base.gen/8,best:e.best.cap,net:e.best.net,pb:e.best.payback,aut0:e.base.autarky,sw:sw,
 r4best:r4.best.cap,r4net:r4.best.net,r4kwh:r4.base.gen/8}));
"""
N = json.loads(subprocess.run(["node", "-e", _js11 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
assert N["best"] == 3 and N["r4best"] == N["best"], "Zahlen haben sich verschoben, Post 11 umschreiben"
NB = N["best"]; NS = N["sw"]
pct = lambda v: f"{round(v*100)}&nbsp;%"
eur = lambda v: ("+" if v >= 0 else "−") + fmt(abs(round(v))) + "&nbsp;€"
def nbars(rows, lo, hi):
    W, rh, m = 820, 92, 170
    x = lambda v: m + (W - 2*m) * (v - lo) / (hi - lo)
    x0 = x(0)
    s = f'<svg width="{W}" height="{len(rows)*rh+10}" viewBox="0 0 {W} {len(rows)*rh+10}" font-family="Source Sans 3">'
    s += f'<line x1="{x0}" x2="{x0}" y1="0" y2="{len(rows)*rh+10}" stroke="#56666F" stroke-width="2"/>'
    for i, (lab, v, col, bold) in enumerate(rows):
        y = i * rh; xv = x(v); t = eur(v).replace("&nbsp;", " ")
        s += f'<text x="{x0+14 if v < 0 else x0-14}" y="{y+30}" text-anchor="{"start" if v < 0 else "end"}" font-size="30" fill="#15212B" font-weight="{700 if bold else 400}">{lab}</text>'
        s += f'<rect x="{min(x0, xv)}" y="{y+44}" width="{max(4, abs(xv-x0))}" height="34" rx="4" fill="{col}"/>'
        s += (f'<text x="{xv+14}" y="{y+72}" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#15212B">{t}</text>' if v >= 0 else
              f'<text x="{xv-14}" y="{y+72}" text-anchor="end" font-family="JetBrains Mono" font-size="28" font-weight="700" fill="#B4412F">{t}</text>')
    return s + "</svg>"
SIZES = (2, 3, 4, 6, 8, 10)
T = 8; tp = "Speicher im Norden"
posts["post11-norden"] = [
  frame('<h1>Speicher im Norden? <em>Lohnt sich. Aber klein.</em></h1><p class="promise">Ein Haus in Schleswig-Holstein, Ost-West-Dach, 3.000 kWh. Ich hab’s durchgerechnet.</p>', 1, T, tp, amber=True),
  frame(f'<h2>So groß ist hier der beste Speicher</h2>{wheels(NB)}<p>kWh. Mit 10 kWh stünde dasselbe Haus nach 15 Jahren bei {eur(NS["10"]["net"])}.</p>', 2, T, tp),
  frame('<h2>Haus Schleswig-Holstein</h2>' + summary(["Ein Paar, 3.000 kWh Strom im Jahr", "8 kWp: je 4 kWp nach Osten und Westen, 35°", "Speicher 500 € je kWh inkl. Einbau"]) + f'<p>Ertrag: {fmt(round(N["kwh"]))} kWh je kWp im Jahr. Weniger als im Süden, aber genug.</p>', 3, T, tp),
  frame(f'<h2>Größer heißt nicht besser</h2><p class="muted" style="font-size:32px">Bilanz nach 15 Jahren je Speichergröße</p>'
        + nbars([(f"{c} kWh", NS[str(c)]["net"], "#E39A0B" if c == NB else ("#B4412F" if NS[str(c)]["net"] < 0 else "#B9C3CB"), c == NB) for c in SIZES], NS["10"]["net"], NS[str(NB)]["net"])
        + '<p>Ab 8 kWh kostet der Speicher mehr, als er in 15 Jahren spart.</p>', 4, T, tp),
  frame(f'<h2>Die letzten Prozent sind teuer</h2><div class="pair"><div class="card"><div class="k">{NB} kWh Speicher</div><div class="v" style="color:var(--sun-ink)">{pct(NS[str(NB)]["aut"])}</div><div class="d">Autarkie, ohne Speicher {pct(N["aut0"])}</div></div><div class="card"><div class="k">10 kWh Speicher</div><div class="v">{pct(NS["10"]["aut"])}</div><div class="d">Autarkie</div></div></div><p>Für {round((NS["10"]["aut"]-NS[str(NB)]["aut"])*100)} Punkte mehr zahlst du {fmt(round(NS["10"]["cost"]-NS[str(NB)]["cost"]))} € mehr. Die holt der Speicher nicht wieder rein.</p>', 5, T, tp),
  frame(f'<h2>Der Norden ist nicht das Problem</h2><p class="muted" style="font-size:32px">Gleiches Haus, nur die Region getauscht</p><div class="pair"><div class="card"><div class="k">Schleswig-Holstein</div><div class="v">{NB} kWh</div><div class="d">beste Größe, {eur(N["net"])}</div></div><div class="card"><div class="k">Ruhrgebiet</div><div class="v">{N["r4best"]} kWh</div><div class="d">beste Größe, {eur(N["r4net"])}</div></div></div><p>Der Ort ändert das Plus ein wenig. Die Größe kommt vom Verbrauch: Ein Paar braucht abends einfach weniger Strom.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Auch im Norden rechnet sich ein Speicher.", f"Bei 3.000 kWh reichen {NB}&nbsp;kWh: {eur(N['net'])}, bezahlt nach {d1(N['pb'])} Jahren.", "Ab 8&nbsp;kWh rutscht die Rechnung ins Minus.", "Die Größe hängt am Verbrauch, nicht am Ort."]), 7, T, tp),
  frame(f'<h1>Rechne dein Haus <em>mit deinem Verbrauch.</em></h1><p>Region, Dach und Verbrauch eingeben, Ergebnis sofort. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel Haus Schleswig-Holstein: Region Schleswig-Holstein/Bremen/Niedersachsen-Nord, 8 kWp Ost-West (je 4 kWp, 35°), 3.000 kWh/Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre, ohne Zinsen und Alterung. Sonnendaten PVGIS (EU-Kommission), eigene Simulation.</p>', 8, T, tp, dark=True),
]

# ---------- Post 12: So sieht der Bericht aus (Musterangebot, PRO.check mit Stundenwetter PLZ 47), Stand 30.11.2026, Titel: Hell ----------
_js12 = r"""
const R=process.argv[1],S=require(R+"/src/sim.js"),P=require(R+"/src/pro.js"),fs=require("fs"),zlib=require("zlib");
const A=require(R+"/src/plz2.json").gebiete["47"];
const WX=S.weatherData(new Uint8Array(zlib.gunzipSync(fs.readFileSync(R+"/wetter/47.bin.gz"))));
const o={region:Object.assign({},A,{weather:WX}),roofs:[{kwp:9,tilt:35,aspect:0,max:15}],cons:4500,ev:0,evTime:"eve",hp:0,price:%s,feed:7.7,feedLimit:0,eeg:"now",life:15,
 cap:10,capKind:"nutzbar",pow:5,total:19000,store:6500,model:"Musterangebot"};
const r=P.check(o),t=P.teaser(r);
console.log(JSON.stringify({t:t,rec:r.rec.cap,offerNet:r.offer.net,recNet:r.rec.net,offerCost:r.offer.cost,recCost:r.rec.cost,perKwh:r.storePerKwh,pvPerKwp:r.pvPerKwp,
 pvRec:r.pvSize.rec.K,pvRecCap:r.pvSize.rec.bestCap,pvPlus:r.pvSize.rec.total-r.pvSize.offer.total,altK:r.pvAlt.best.K,nq:r.questions.length}));
"""
B = json.loads(subprocess.run(["node", "-e", _js12 % _price, str(SITE)], capture_output=True, text=True, check=True).stdout)
# Seit Dezember 2026 (neue Marktspannen) ist der Speicherpreis des Musterangebots „eher hoch“; post12 ist veröffentlicht, daher nur Hinweis statt Abbruch.
if {k: B["t"][k] for k in ("verdict", "pvSize", "storeRate", "pvRate", "storeEst")} != {"verdict": "gross", "pvSize": "mehr", "storeRate": "ueblich", "pvRate": "ueblich", "storeEst": False}: print("Hinweis post12: Ampel hat sich verschoben", B["t"])
assert B["rec"] == 5 and B["pvRec"] == 14.5 and B["pvRecCap"] == 7, "Zahlen haben sich verschoben, Post 12 umschreiben"
BW = round(B["offerCost"] - B["recCost"]); BP = round(B["recNet"]) - round(B["offerNet"])
def ampel(rows):
    col = {"gelb": "#E3A008", "gruen": "#2E7D5B", "rot": "#B4412F"}
    li = "".join(f'<div style="display:grid;grid-template-columns:54px 1fr auto;gap:22px;align-items:center;padding:20px 0;{"border-top:1px solid var(--line)" if i else ""}"><i style="width:46px;height:46px;border-radius:50%;background:{col[c]};display:inline-block"></i><span style="font-size:38px;font-weight:600">{k}</span><span style="font-size:32px;color:var(--muted);text-align:right">{v}</span></div>' for i, (c, k, v) in enumerate(rows))
    return f'<div class="card" style="padding:16px 36px">{li}</div>'
T = 8; tp = "Speicherklar Pro"
posts["post12-bericht"] = [
  frame('<h1>Ampel gelb. <em>Bericht: 5 statt 10&nbsp;kWh.</em></h1><p class="promise">So sieht Speicherklar Pro an einem Musterangebot aus. Von der kostenlosen Einschätzung bis zum Bericht.</p>', 1, T, tp),
  frame(f'<h2>So viel weniger kostet der Speicher</h2>{wheels(BW)}<p>Euro, im Musterangebot. Und nach 15 Jahren steht der kleinere Speicher {fmt(BP)}&nbsp;€ besser da. Die Prüfung kostet 49&nbsp;€ bis 31.01.2027, danach 89&nbsp;€.</p>', 2, T, tp),
  frame('<h2>Kostenlos: die erste Einschätzung</h2><p class="muted" style="font-size:32px">Musterangebot: 9 kWp Süd, 10 kWh Speicher, 19.000 €, davon 6.500 € Speicher, PLZ 47051</p>'
        + ampel([("gelb", "Speichergröße", "eher zu groß"), ("gelb", "Größe der PV-Anlage", "größer lohnt sich"), ("gruen", "Speicherpreis", f"{fmt(round(B['perKwh']))} €/kWh, üblich"), ("gruen", "PV-Preis", f"{fmt(round(B['pvPerKwp']))} €/kWp, üblich")])
        + '<p>Grün, gelb oder rot, für vier Punkte. Sie zeigt, wo du hinschauen solltest. Nicht, was stattdessen passt.</p>', 3, T, tp),
  frame(f'<h2>Im Bericht: die passende Speichergröße</h2><div class="pair"><div class="card"><div class="k">Angebot: 10 kWh</div><div class="v" style="white-space:nowrap;font-size:84px">{eur(B["offerNet"])}</div><div class="d">nach 15 Jahren, Speicher {fmt(round(B["offerCost"]))} €</div></div><div class="card"><div class="k">Bericht: {B["rec"]} kWh</div><div class="v" style="white-space:nowrap;font-size:84px;color:var(--sun-ink)">{eur(B["recNet"])}</div><div class="d">nach 15 Jahren, Speicher rund {fmt(round(B["recCost"]))} €</div></div></div><p>Gerechnet wird jede Größe von 0 bis 20 kWh. Dazu die Frage an den Installateur: Gibt es dasselbe System mit {B["rec"]} kWh?</p>', 4, T, tp),
  frame(f'<h2>Und passt die PV&#8209;Anlage dazu?</h2><p class="muted" style="font-size:32px">Wenn 15 kWp aufs Dach passen</p><div class="pair"><div class="card"><div class="k">Angebot</div><div class="v" style="white-space:nowrap;font-size:84px">9 kWp</div><div class="d">mit 10 kWh Speicher</div></div><div class="card"><div class="k">beste Kombination</div><div class="v" style="white-space:nowrap;font-size:84px;color:var(--sun-ink)">{de(B["pvRec"])} kWp</div><div class="d">mit {B["pvRecCap"]} kWh Speicher</div></div></div><p>Das bringt rund {fmt(int(round(B["pvPlus"], -2)))} € mehr. Mit der geplanten EEG-Reform wären es {de(B["altK"])} kWp. Die ist noch nicht beschlossen.</p>', 5, T, tp),
  frame('<h2>Das brauchst du aus deinem Angebot</h2>' + summary(["Größe der PV-Anlage in kWp", "Größe des Speichers in kWh", "Gesamtpreis und Preis des Speichers", "deine PLZ und deinen Stromverbrauch"]) + '<p><b>Und wenn dein Angebot passt, sage ich dir das auch.</b></p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Die erste Einschätzung ist kostenlos: vier Punkte, grün, gelb oder&nbsp;rot.", "Der Bericht sagt, welche PV-Anlage und welcher Speicher zusammenpassen.", f"Im Beispiel: {B['rec']} statt 10&nbsp;kWh, {fmt(BW)}&nbsp;€ weniger.", f"Dazu {B['nq']} Fragen an deinen Installateur."]), 7, T, tp),
  frame(f'<h1>Prüf dein Angebot, <em>bevor du unterschreibst.</em></h1><p>Erste Einschätzung kostenlos. Der Bericht mit Speicherklar Pro: 49 € bis 31.01.2027, danach 89 €, einmalig. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Musterangebot (erfunden): PLZ 47051, 9 kWp Süd 35°, Platz für 15 kWp, 4.500 kWh/Jahr, 10 kWh Speicher für 6.500 € (19.000 € gesamt), Strom {pr} ct, Einspeisung 7,70 ct, Speicher 15 Jahre, PV-Anlage 20 Jahre. Preis anderer Speichergrößen geschätzt (30 % Fixkosten). Stundenwetter PVGIS/ERA5, Rechnung Speicherklar Pro, Stand 30.11.2026.</p>', 8, T, tp, dark=True),
]

# ---------- Post 13: 1 kWh je kWp? Lieber nicht. (8 Slides), 10-kWp-Tabelle, frisch mit sim.js 07.12.2026, Titel: Bernstein ----------
_js13 = r"""
const S=require(process.argv[1]);
const b={region:"4",ev:0,hp:0,evTime:"eve",bat:6,bprice:500,life:15,price:%s,feed:7.7,feedLimit:0};
const out={};
for(const cons of [3000,4500,6000]){const r=S.evaluate({...b,cons,roofs:[{kwp:10,tilt:35,aspect:0}]});
 const at=c=>r.sweep[c-1];const f=Math.round(cons/1000);
 out[cons]={best:r.best.cap,bestNet:Math.round(r.best.net),pb:r.best.payback,rule:Math.round(at(10).net),f:f,fNet:Math.round(at(f).net)};}
console.log(JSON.stringify(out));
"""
K = json.loads(subprocess.run(["node", "-e", _js13 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
assert [K[k]["best"] for k in ("3000", "4500", "6000")] == [4, 6, 8], "Zahlen haben sich verschoben, Post 13 umschreiben"
K3, K45, K6 = K["3000"], K["4500"], K["6000"]
LOSS = K3["bestNet"] - K3["rule"]
FMAX = max(K[k]["bestNet"] - K[k]["fNet"] for k in K)
def table13():
    th = 'style="text-align:right;font-family:JetBrains Mono;font-size:26px;color:var(--muted);font-weight:500;padding:0 0 10px"'
    td = 'style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%"'
    rows = "".join(f'<tr style="border-top:1px solid var(--line)"><td style="padding:16px 0">{fmt(int(k))} kWh</td><td {td}>{K[k]["best"]} kWh</td><td {td}>+{fmt(K[k]["bestNet"])} €</td></tr>' for k in ("3000", "4500", "6000"))
    return f'<div class="card" style="padding:28px 36px"><table style="width:100%;border-collapse:collapse;font-size:40px"><tr><td style="font-family:JetBrains Mono;font-size:26px;color:var(--muted);padding:0 0 10px">VERBRAUCH</td><td {th}>SPEICHER</td><td {th}>PLUS 15 J.</td></tr>{rows}</table></div>'
T = 8; tp = "Speichergröße"
posts["post13-kwp-regel"] = [
  frame(f'<h1>1 kWh je kWp? <em>Lieber nicht.</em></h1><div class="card" style="padding:28px 36px"><div class="k">10 kWp, 3.000 kWh Verbrauch, nach 15 Jahren</div><div class="v" style="font-size:88px">−{fmt(LOSS)} €</div><div class="d">mit 10 statt {K3["best"]} kWh Speicher</div></div><p class="promise">Welche Faustformel für deinen Speicher besser passt. Hab’s durchgerechnet.</p>', 1, T, tp, amber=True),
  frame(f'<h2>Dein Speicher soll zu deinem Haus passen</h2>{wheels(LOSS)}<p>Euro weniger in 15 Jahren, wenn ein Paar mit 3.000&nbsp;kWh nach der kWp-Regel kauft: 10&nbsp;kWh statt {K3["best"]}&nbsp;kWh.</p>', 2, T, tp),
  frame('<h2>So rechne ich</h2>' + summary(["Ein ganzes Jahr in 5-Minuten-Schritten, auch der November.", "Jede Größe von 1 bis 15 kWh durchgerechnet.", "An 30 gemessenen Häusern geprüft. Keine Provision."]), 3, T, tp),
  frame('<h2>Der Abend zählt, nicht das Dach</h2><p>Der Speicher spart nur mit Strom, den du abends und nachts brauchst. Die kWp-Regel sagt bei 10&nbsp;kWp immer 10&nbsp;kWh. Egal, ob ihr 3.000 oder 6.000&nbsp;kWh verbraucht.</p>', 4, T, tp),
  frame('<h2>Regel gegen beste Größe</h2><p class="muted" style="font-size:32px">10 kWp Süd. Bilanz nach 15 Jahren</p>'
        + hbars([(f"3.000 kWh: beste Größe {K3['best']} kWh", K3["bestNet"], "#E39A0B", True), ("3.000 kWh: Regel 10 kWh", K3["rule"], "#B9C3CB", False),
                 (f"4.500 kWh: beste Größe {K45['best']} kWh", K45["bestNet"], "#E39A0B", True), ("4.500 kWh: Regel 10 kWh", K45["rule"], "#B9C3CB", False),
                 (f"6.000 kWh: beste Größe {K6['best']} kWh", K6["bestNet"], "#E39A0B", True), ("6.000 kWh: Regel 10 kWh", K6["rule"], "#B9C3CB", False)], 0, 4000)
        + '<p>Je kleiner der Verbrauch, desto teurer die Regel.</p>', 5, T, tp),
  frame(f'<h2>Zum Speichern: 10&nbsp;kWp Süd</h2>{table13()}<p>Faustformel: rund 1&nbsp;kWh je 1.000&nbsp;kWh Verbrauch. Liegt hier höchstens {FMAX}&nbsp;€ neben der besten Größe.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Rechne mit deinem Verbrauch, nicht mit kWp.", "Rund 1&nbsp;kWh je 1.000&nbsp;kWh passt meist.", f"Bei 3.000&nbsp;kWh und 10&nbsp;kWp kostet die kWp-Regel {fmt(LOSS)}&nbsp;€.", "E-Auto lädt abends? Eher größer. Ost-West? Eher kleiner."]), 7, T, tp),
  frame(f'<h1>Wie viel kWh <em>für deinen Verbrauch?</em></h1><p>Der Rechner probiert 1 bis 15 kWh durch. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 10 kWp Süd, 35°, 3.000 / 4.500 / 6.000 kWh im Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre, ohne Zinsen und Alterung. Faustformel gerundet (3 / 5 / 6 kWh). Sonnendaten PVGIS (EU-Kommission), eigene Simulation, 07.12.2026.</p>', 8, T, tp, dark=True),
]

# ---------- Post 14: Großer Haushalt, 6.000 kWh (8 Slides), zum Artikel speichergroesse-6000-kwh, frisch mit sim.js 14.12.2026, Titel: Dunkel ----------
_js14 = r"""
const S=require(process.argv[1]);
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],ev:0,hp:0,evTime:"eve",bat:6,bprice:500,life:15,price:%s,feed:7.7,feedLimit:0};
const run=p=>{const r=S.evaluate({...b,...p});const sw={};for(const x of r.sweep)sw[x.cap]=Math.round(x.net);
 return {best:r.best.cap,net:Math.round(r.best.net),pb:r.best.payback,aut0:r.base.autarky,aut:r.best.r.autarky,sw:sw};};
console.log(JSON.stringify({c3:run({cons:3000}),c45:run({cons:4500}),c6:run({cons:6000}),evEve:run({cons:4500,ev:1500,evTime:"eve"}),
 evDay:run({cons:4500,ev:1500,evTime:"day"}),hp:run({cons:3500,hp:2500})}));
"""
G = json.loads(subprocess.run(["node", "-e", _js14 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
assert [G[k]["best"] for k in ("c3", "c45", "c6", "evEve", "evDay", "hp")] == [4, 6, 8, 9, 6, 6], "Zahlen haben sich verschoben, Post 14 umschreiben"
G6 = G["c6"]; L12 = G6["net"] - G6["sw"]["12"]
def table14():
    th = 'style="text-align:right;font-family:JetBrains Mono;font-size:26px;color:var(--muted);font-weight:500;padding:0 0 10px"'
    td = 'style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%"'
    rows = "".join(f'<tr style="border-top:1px solid var(--line)"><td style="padding:16px 0">{fmt(int(n))} kWh</td><td {td}>{G[k]["best"]} kWh</td><td {td}>+{fmt(G[k]["net"])} €</td></tr>' for k, n in (("c3", 3000), ("c45", 4500), ("c6", 6000)))
    return f'<div class="card" style="padding:28px 36px"><table style="width:100%;border-collapse:collapse;font-size:40px"><tr><td style="font-family:JetBrains Mono;font-size:26px;color:var(--muted);padding:0 0 10px">VERBRAUCH</td><td {th}>SPEICHER</td><td {th}>PLUS 15 J.</td></tr>{rows}</table></div>'
T = 8; tp = "Speichergröße"
posts["post14-6000-kwh"] = [
  frame(f'<h1>6.000 kWh im Jahr? <em>{G6["best"]}&nbsp;kWh Speicher passen.</em></h1><div class="card" style="padding:28px 36px"><div class="k" style="color:var(--muted)">Großer Haushalt, 9 kWp Süd, nach 15 Jahren</div><div class="v" style="font-size:88px;color:var(--ink)">+{fmt(G6["net"])} €</div><div class="d">mit {G6["best"]} kWh Speicher</div></div><p class="promise" style="color:#CBD3DA">Welcher Stromspeicher zu einem großen Haushalt passt. Hab’s durchgerechnet.</p>', 1, T, tp, dark=True),
  frame(f'<h2>Dein Speicher soll zu deinem Haus passen</h2>{wheels(L12)}<p>Euro weniger in 15 Jahren, wenn derselbe Haushalt 12 statt {G6["best"]}&nbsp;kWh kauft. Der große Speicher kostet 2.000&nbsp;€ mehr und holt das nicht rein.</p>', 2, T, tp),
  frame('<h2>So rechne ich</h2>' + summary(["Ein ganzes Jahr in 5-Minuten-Schritten, auch der November.", "Jede Größe von 1 bis 15 kWh durchgerechnet.", "An 30 gemessenen Häusern geprüft. Keine Provision."]), 3, T, tp),
  frame('<h2>8 kWh knapp vorn</h2><p class="muted" style="font-size:32px">6.000 kWh, 9 kWp Süd. Bilanz nach 15 Jahren</p>'
        + hbars([(f"{c} kWh" + (" (beste Größe)" if c == G6["best"] else ""), G6["sw"][str(c)], "#E39A0B" if c == G6["best"] else "#B9C3CB", c == G6["best"]) for c in (4, 6, 7, 8, 10, 12)], 0, 4000)
        + f'<p>7 kWh liegt nur 3 € dahinter, darüber wird es schlechter. Autarkie mit {G6["best"]}&nbsp;kWh: {round(G6["aut"]*100)}&nbsp;%.</p>', 4, T, tp),
  frame('<h2>Was steckt in deinen 6.000&nbsp;kWh?</h2><p class="muted" style="font-size:32px">Beste Größe, jeweils 6.000 kWh im Jahr, 9 kWp Süd</p>'
        + summary([f"Nur Haushalt: {G6['best']}&nbsp;kWh", f"E-Auto lädt abends: {G['evEve']['best']}&nbsp;kWh", f"E-Auto lädt tagsüber: {G['evDay']['best']}&nbsp;kWh", f"Mit Wärmepumpe: {G['hp']['best']}&nbsp;kWh"])
        + '<p class="muted" style="font-size:34px">E-Auto: 4.500 + 1.500 kWh. Wärmepumpe: 3.500 + 2.500 kWh. Sie braucht ihren Strom im Winter, wenn wenig Sonne da ist.</p>', 5, T, tp),
  frame(f'<h2>Zum Speichern: 9&nbsp;kWp Süd</h2>{table14()}<p>Faustformel: rund 1 bis 1,5&nbsp;kWh je 1.000&nbsp;kWh Verbrauch. Mit Wärmepumpe eher weniger.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary([f"Bei 6.000&nbsp;kWh passen {G6['best']}&nbsp;kWh: +{fmt(G6['net'])}&nbsp;€ nach 15 Jahren.", f"12&nbsp;kWh lassen {fmt(L12)}&nbsp;€ weniger übrig.", "E-Auto lädt abends? Eher größer.", "Wärmepumpe? Eher kleiner."]), 7, T, tp),
  frame(f'<h1>Wie viel kWh <em>für deinen Verbrauch?</em></h1><p>Haushalt, E-Auto und Wärmepumpe getrennt eintragen. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd, 35°, 3.000 / 4.500 / 6.000 kWh im Jahr, Speicher 500 €/kWh, Strom {pr} ct, Einspeisung 7,70 ct, 15 Jahre, ohne Zinsen und Alterung. E-Auto 1.500 kWh, abends 18–23 Uhr bzw. tagsüber. Sonnendaten PVGIS (EU-Kommission), eigene Simulation, 14.12.2026.</p>', 8, T, tp, dark=True),
]

# ---------- Post 15: 4 KIs, 6 Häuser (8 Slides), zum Artikel speichergroesse-ki-chatgpt, sim.js 21.12.2026, Titel: Hell ----------
# KI-Empfehlungen aus den gespeicherten Antworten vom 19.12.2026 (Projekt: ki-vergleich/auswertung.md), nicht gerechnet.
_js15 = r"""
const S=require(process.argv[1]);
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],ev:0,hp:0,evTime:"eve",bat:6,bprice:500,life:15,price:%s,feed:7.7,feedLimit:0};
const H={c3:{cons:3000},c45:{cons:4500},c6:{cons:6000},ow:{cons:4500,roofs:[{kwp:4.5,tilt:35,aspect:-90},{kwp:4.5,tilt:35,aspect:90}]},ev:{cons:4500,ev:2500,evTime:"eve"},hp:{cons:4500,hp:3500}};
const o={};for(const k in H){const r=S.evaluate({...b,...H[k]});const sw={};for(const x of r.sweep)sw[x.cap]=Math.round(x.net);o[k]={best:r.best.cap,sw:sw};}
const a=S.evaluate({...b,cons:3000,bprice:600});o.offer=Math.round(a.sweep[9].net);
console.log(JSON.stringify(o));
"""
KI = json.loads(subprocess.run(["node", "-e", _js15 % _price, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
KIS = ("ChatGPT", "Claude", "Gemini", "Copilot")
KIR = {"c3": (4, 5, 5, 3), "c45": (6, 6, 7, 5), "c6": (8, 8, 9, 6), "ow": (5, 4, 7, 4), "ev": (6, 9, 8, 8), "hp": (6, 7, 6, 6)}
KIN = {"c3": "3.000 kWh", "c45": "4.500 kWh", "c6": "6.000 kWh", "ow": "Ost-West", "ev": "E-Auto", "hp": "Wärmepumpe"}
assert [KI[k]["best"] for k in KIR] == [4, 6, 8, 5, 10, 7] and KI["offer"] == -871, "Zahlen haben sich verschoben, Post 15 umschreiben"
kloss = lambda k, c: KI[k]["sw"][str(c)] - KI[k]["sw"][str(KI[k]["best"])]
SUED_MAX = -min(kloss(k, c) for k in ("c3", "c45", "c6") for c in KIR[k])
OW_G = -kloss("ow", 7)
def table15():
    th = 'style="text-align:center;font-family:JetBrains Mono;font-size:22px;color:var(--muted);font-weight:500;padding:0 0 10px"'
    def td(v, best):
        hit = v == best
        return f'<td style="text-align:center;font-family:Archivo;font-weight:800;font-stretch:90%;{"color:var(--pos)" if hit else ""}">{v}</td>'
    rows = "".join(f'<tr style="border-top:1px solid var(--line)"><td style="padding:14px 0;font-size:30px">{KIN[k]}</td><td style="text-align:center;font-family:Archivo;font-weight:800;font-stretch:90%;color:var(--sun-ink)">{KI[k]["best"]}</td>' + "".join(td(v, KI[k]["best"]) for v in KIR[k]) + "</tr>" for k in KIR)
    head = "".join(f'<td {th}>{n.upper()}</td>' for n in ("Rechner",) + KIS)
    return f'<div class="card" style="padding:24px 28px"><table style="width:100%;border-collapse:collapse;font-size:38px"><tr><td style="font-family:JetBrains Mono;font-size:22px;color:var(--muted);padding:0 0 10px">HAUS</td>{head}</tr>{rows}</table></div>'
T = 8; tp = "KI-Test"
posts["post15-ki-test"] = [
  frame(f'<h1>4 KIs, 6 Häuser. <em>Wer trifft die Speichergröße?</em></h1><div class="card" style="padding:28px 36px"><div class="k">Angebot: 10 kWh für 6.000 €, 3.000 kWh Verbrauch</div><div class="v" style="font-size:80px">alle 4 raten ab</div><div class="d">zu Recht: {eur(KI["offer"]).replace("&nbsp;", " ")} nach 15 Jahren</div></div><p class="promise">ChatGPT, Claude, Gemini und Copilot gefragt. Und jede Antwort nachgerechnet.</p>', 1, T, tp),
  frame(f'<h2>Dein Speicher soll zu deinem Haus passen</h2>{wheels(OW_G)}<p>Euro weniger in 15 Jahren, wenn du bei einem Ost-West-Dach der falschen KI-Antwort folgst: 7 statt {KI["ow"]["best"]}&nbsp;kWh.</p>', 2, T, tp),
  frame('<h2>So hab ich geprüft</h2>' + summary(["Dieselbe Frage an 4 KIs, jeweils neuer Chat, 19.12.2026.", "Jede Empfehlung mit meinem Rechner nachgerechnet.", "Ganzes Jahr in 5-Minuten-Schritten, an 30 gemessenen Häusern geprüft."]), 3, T, tp),
  frame(f'<h2>Süddach: alle nah dran</h2><p>Bei 3.000, 4.500 und 6.000&nbsp;kWh liegt keine KI mehr als {SUED_MAX}&nbsp;€ neben der besten Größe. Kein Wunder: Bei 4.500&nbsp;kWh trennen 5, 6 und 7&nbsp;kWh nach 15 Jahren weniger als 90&nbsp;€.</p><p class="muted" style="font-size:36px">Copilot liegt meist 1 bis 2&nbsp;kWh darunter, Gemini meist 1&nbsp;kWh darüber.</p>', 4, T, tp),
  frame(f'<h2>Zum Speichern: Empfehlung in&nbsp;kWh</h2>{table15()}<p class="muted" style="font-size:30px">Grün = beste Größe laut Rechner getroffen. 9 kWp, 35°, 500 €/kWh.</p>', 5, T, tp),
  frame(f'<h2>Wo es auseinandergeht</h2>' + summary([f"Ost-West: Gemini sagt 7&nbsp;kWh, besser sind {KI['ow']['best']}. Minus {OW_G}&nbsp;€.", f"E-Auto lädt abends: KIs sagen 6 bis 9&nbsp;kWh, Rechner {KI['ev']['best']}.", "Euro-Beträge: weit auseinander."]) + '<p class="muted" style="font-size:32px">ChatGPT nahm beim E-Auto 3 Ladeabende pro Woche an, der Rechner jeden Abend.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Beim Süddach war die KI-Antwort brauchbar.", "Ost-West und E-Auto: lieber nachrechnen.", "Das zu große Angebot haben alle erkannt.", "Die Euro-Beträge der KIs streuen stark."]), 7, T, tp),
  frame(f'<h1>Rechne nach, <em>bevor du unterschreibst.</em></h1><p>Verbrauch, Dach und Speicherpreis eingeben. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Fragen am 19.12.2026 an ChatGPT, Claude, Gemini und Microsoft Copilot (Web-Versionen): Essen, 9 kWp, 35°, Speicher 500 €/kWh, Strom 33 ct, Einspeisung 7,70 ct, 15 Jahre. Gerechnet mit meinem Rechner (sim.js), Ruhrgebiet, gleiche Werte. E-Auto 2.500 kWh, lädt abends; Wärmepumpe 3.500 kWh; Angebot 600 €/kWh. 21.12.2026.</p>', 8, T, tp, dark=True),
]

# ---------- Post 16: Strompreis und Speichergröße (8 Slides), zum Artikel strompreis-speicher, sim.js 28.12.2026, EEG 2027, Titel: Hell ----------
_js16 = r"""
const S=require(process.argv[1]);
const b={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,hp:0,evTime:"eve",bat:6,bprice:500,life:15,feed:7,feedLimit:0.5};
const o={};for(const p of [28,30.68,33,37.3,40.3,45]){const r=S.evaluate({...b,price:p});const sw={};for(const x of r.sweep)sw[x.cap]=Math.round(x.net);
 o[p]={best:r.best.cap,net:Math.round(r.best.net),pb:Math.round(r.best.payback*10)/10,sw:sw};}
console.log(JSON.stringify(o));
"""
SP = json.loads(subprocess.run(["node", "-e", _js16, str(SITE / "src/sim.js")], capture_output=True, text=True, check=True).stdout)
SPK = ("28", "30.68", "33", "37.3", "40.3", "45")
assert [SP[k]["best"] for k in SPK] == [5, 6, 6, 7, 7, 8] and SP["33"]["net"] == 3165 and SP["40.3"]["net"] == 5081, "Zahlen haben sich verschoben, Post 16 umschreiben"
S33, S40 = SP["33"], SP["40.3"]
L10 = S40["net"] - S40["sw"]["10"]
def table16():
    th = 'style="text-align:right;font-family:JetBrains Mono;font-size:24px;color:var(--muted);font-weight:500;padding:0 0 10px"'
    td = 'style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%"'
    rows = "".join(f'<tr style="border-top:1px solid var(--line){";background:#FDF3E1" if k in ("33", "40.3") else ""}"><td style="padding:14px 0 14px 8px">{de(k)} ct</td><td {td}>{SP[k]["best"]} kWh</td><td {td}>+{fmt(SP[k]["net"])} €</td><td {td} style="padding-right:8px">{de(SP[k]["pb"])} J.</td></tr>'.replace(f'<td {td} style="padding-right:8px">', '<td style="text-align:right;font-family:Archivo;font-weight:800;font-stretch:90%;padding-right:8px">') for k in SPK)
    return f'<div class="card" style="padding:24px 28px"><table style="width:100%;border-collapse:collapse;font-size:38px"><tr><td style="font-family:JetBrains Mono;font-size:24px;color:var(--muted);padding:0 0 10px 8px">STROM</td><td {th}>SPEICHER</td><td {th}>PLUS 15 J.</td><td {th}>BEZAHLT</td></tr>{rows}</table></div>'
T = 8; tp = "Strompreis"
posts["post16-strompreis"] = [
  frame(f'<h1>Strom wird teurer. <em>Der Speicher kaum größer.</em></h1><div class="pair"><div class="card"><div class="k">Strom 33 ct</div><div class="v">{S33["best"]} kWh</div><div class="d">+{fmt(S33["net"])} € nach 15 J.</div></div><div class="card"><div class="k">Strom 40,3 ct</div><div class="v" style="color:var(--sun-ink)">{S40["best"]} kWh</div><div class="d">+{fmt(S40["net"])} € nach 15 J.</div></div></div><p class="promise">Was der Strompreis mit deiner Speichergröße macht. Hab’s durchgerechnet.</p>', 1, T, tp),
  frame(f'<h2>Dein Speicher soll zu deinem Haus passen</h2>{wheels(L10)}<p>Euro weniger in 15 Jahren, wenn du wegen teurem Strom gleich 10 statt {S40["best"]}&nbsp;kWh kaufst. Gerechnet mit 40,3&nbsp;ct.</p>', 2, T, tp),
  frame('<h2>So rechne ich</h2>' + summary(["Ein ganzes Jahr in 5-Minuten-Schritten, auch der November.", "Jede Größe von 1 bis 15 kWh, bei jedem Strompreis.", "An 30 gemessenen Häusern geprüft. Keine Provision."]), 3, T, tp),
  frame('<h2>Teurer Strom, mehr Plus</h2><p class="muted" style="font-size:32px">4.500 kWh, 9 kWp Süd. Beste Größe, Bilanz nach 15 Jahren</p>'
        + hbars([(f"{de(k)} ct: {SP[k]['best']} kWh", SP[k]["net"], "#E39A0B" if k in ("33", "40.3") else "#B9C3CB", k in ("33", "40.3")) for k in ("28", "33", "37.3", "40.3", "45")], 0, 7000)
        + '<p>Jede kWh aus dem Speicher ersetzt teureren Netzstrom. Die Größe wächst nur langsam mit.</p>', 4, T, tp),
  frame(f'<h2>Zum Speichern: dein Strompreis</h2>{table16()}<p class="muted" style="font-size:30px">4.500 kWh, 9 kWp Süd, 500 €/kWh. 30,68 ct = 33 ct mit voll weitergegebener Stromsteuer-Senkung 2027.</p>', 5, T, tp),
  frame('<h2>Oben ist es flach</h2><p class="muted" style="font-size:32px">40,3 ct, 4.500 kWh, 9 kWp Süd. Bilanz nach 15 Jahren</p>'
        + hbars([(f"{c} kWh" + (" (beste Größe)" if c == S40["best"] else ""), S40["sw"][str(c)], "#E39A0B" if c == S40["best"] else "#B9C3CB", c == S40["best"]) for c in (5, 6, 7, 8, 10, 12)], 0, 6000)
        + f'<p>6, 7 und 8&nbsp;kWh trennen nur {S40["net"] - min(S40["sw"]["6"], S40["sw"]["8"])}&nbsp;€. Teuer wird erst der große Sprung.</p>', 6, T, tp),
  frame('<h2>Kurz gesagt</h2>' + summary(["Teurer Strom macht den Speicher wertvoller.", f"33 → 40,3&nbsp;ct: beste Größe {S33['best']} → {S40['best']}&nbsp;kWh.", f"10&nbsp;kWh lassen auch bei 40,3&nbsp;ct {fmt(L10)}&nbsp;€ liegen.", "Rechne mit deinem Verbrauch und deinem Tarif."]), 7, T, tp),
  frame(f'<h1>Welcher Speicher <em>bei deinem Strompreis?</em></h1><p>Strompreis unter „Annahmen anpassen“ eintragen. Kostenlos, ohne Anmeldung. Link in der Bio.</p><div><span class="cta">speicherklar.de</span></div><p class="src">Beispiel: Ruhrgebiet, 9 kWp Süd, 35°, 4.500 kWh im Jahr, Speicher 500 €/kWh, Einspeisung 7 ct mit höchstens 50 % (EEG 2027), 15 Jahre, ohne Zinsen und Alterung. 37,3 ct: BDEW-Durchschnitt 2026; 40,3 ct: BDEW, Neuverträge, Stand 15.12.2026. Eigene Simulation (sim.js), 28.12.2026.</p>', 8, T, tp, dark=True),
]

PROFILE = f"""<div style="width:1080px;height:1080px;background:#15212B;display:flex;align-items:center;justify-content:center">
<svg width="620" height="620" viewBox="0 0 26 26"><rect x="5.6" y="4.4" width="14.8" height="19" rx="2.6" fill="none" stroke="#E6ECF1" stroke-width="1.7"/><rect x="10" y="1.7" width="6" height="2.6" rx="0.9" fill="#E6ECF1"/><rect x="8.2" y="13.6" width="9.6" height="7.4" rx="1" fill="#E39A0B"/><rect x="8.2" y="9.4" width="9.6" height="2.8" rx="1" fill="#E39A0B" opacity=".45"/></svg></div>"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    def shot(html, path, h=1350):
        pg.set_viewport_size({"width": 1080, "height": h})
        pg.set_content(f"<html><head><style>{BASE_CSS}</style></head><body style='height:{h}px'>{html}</body></html>")
        pg.evaluate("document.fonts.ready.then(()=>document.fonts.size)")
        pg.wait_for_timeout(150)
        pg.screenshot(path=str(path))
    if not ONLY: shot(PROFILE, OUT / "profilbild.png", 1080)
    for name, slides in posts.items():
        if ONLY and not any(name.startswith(o) for o in ONLY): continue
        for i, html in enumerate(slides, 1):
            shot(html, OUT / f"{name}-{i}.png")
    b.close()
print(sorted(p.name for p in OUT.iterdir()))
