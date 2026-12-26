/* Eingabefelder, die der kostenlose Rechner und Speicherklar Pro teilen (seit 03.12.2026):
   Regler mit Zahl zum Eintippen, Kurzfassung der Annahmen, Hinweis zu den Einspeiseregeln.
   Markup je Feld: <input type="range" id="X"> plus <input class="in nr-in" data-for="X" data-min data-max data-dec>.
   Der Regler hat einen bequemen Bereich, die Zahl darf darüber hinausgehen (data-min/data-max).
   Gelesen wird immer über FELDER.val("X"): die getippte Zahl, sonst der Regler. */
var FELDER = (function () {
  var NF = {};
  function nf(d) { return NF[d] || (NF[d] = new Intl.NumberFormat("de-DE", { maximumFractionDigits: d })); }
  function box(id) { return document.querySelector('.nr-in[data-for="' + id + '"]'); }
  function dec(b) { return +(b.getAttribute("data-dec") || 0); }
  function fmt(b, v) { return nf(dec(b)).format(v); }
  // Deutsch eintippen: „4.500“, „33,5“, „7.7“ (Punkt als Komma, wenn das Feld Nachkommastellen hat)
  function parse(b, s) {
    s = String(s).trim().replace(/\s/g, "");
    if (s === "") return NaN;
    if (s.indexOf(",") >= 0) s = s.replace(/\./g, "").replace(",", ".");
    else if (!dec(b) || /^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "");
    return /^-?\d*\.?\d+$/.test(s) ? +s : NaN;
  }
  function bounds(b) { return [+b.getAttribute("data-min"), +b.getAttribute("data-max")]; }
  function syncRange(r, v) { r.value = Math.min(+r.max, Math.max(+r.min, v)); }
  function show(b, v) { b.setAttribute("data-v", v); if (document.activeElement !== b) b.value = fmt(b, v); }

  function val(id) {
    var r = document.getElementById(id), b = box(id);
    if (b && b.hasAttribute("data-v")) return +b.getAttribute("data-v");
    return r ? +r.value : NaN;
  }
  function set(id, v) {
    var r = document.getElementById(id), b = box(id);
    v = +v; if (!isFinite(v)) return;
    if (r) syncRange(r, v);
    if (b) { b.setAttribute("data-v", v); b.value = fmt(b, v); }
  }
  // Alle Paare einmal mit dem Wert des Reglers füllen (auch später erzeugte, z. B. Dachflächen)
  function init(root) {
    Array.prototype.forEach.call((root || document).querySelectorAll(".nr-in"), function (b) {
      var r = document.getElementById(b.getAttribute("data-for"));
      // data-leer: Feld bleibt leer, bis jemand etwas eingibt (Pflichtfelder im Rechner)
      if (r && !b.hasAttribute("data-v") && !b.hasAttribute("data-leer")) show(b, +r.value);
    });
  }
  document.addEventListener("input", function (e) {
    var t = e.target;
    if (t.type === "range") { var b = box(t.id); if (b) { b.setAttribute("data-v", +t.value); b.value = fmt(b, +t.value); } return; }
    if (!t.classList || !t.classList.contains("nr-in")) return;
    // Pflichtfeld wieder geleert: gilt wieder als nicht ausgefüllt
    if (t.hasAttribute("data-leer") && t.value.trim() === "") { t.removeAttribute("data-v"); t.classList.remove("bad"); return; }
    var v = parse(t, t.value), lim = bounds(t), r = document.getElementById(t.getAttribute("data-for"));
    t.classList.toggle("bad", t.value.trim() !== "" && !(v >= lim[0] && v <= lim[1]));
    if (v >= lim[0] && v <= lim[1]) { t.setAttribute("data-v", v); if (r) syncRange(r, v); }
  }, true);
  // Beim Verlassen: auf die Grenzen setzen, deutsch formatieren; Ungültiges zurück auf den letzten Wert
  document.addEventListener("change", function (e) {
    var t = e.target; if (!t.classList || !t.classList.contains("nr-in")) return;
    if (t.hasAttribute("data-leer") && !t.hasAttribute("data-v") && t.value.trim() === "") { t.classList.remove("bad"); return; }
    var v = parse(t, t.value), lim = bounds(t), r = document.getElementById(t.getAttribute("data-for"));
    if (isNaN(v)) v = t.hasAttribute("data-v") ? +t.getAttribute("data-v") : r ? +r.value : lim[0];
    v = Math.min(lim[1], Math.max(lim[0], v));
    var changed = +t.getAttribute("data-v") !== v;
    t.classList.remove("bad"); t.setAttribute("data-v", v); t.value = fmt(t, v); if (r) syncRange(r, v);
    if (changed) t.dispatchEvent(new Event("input", { bubbles: true }));
  }, true);
  // Enter in der Zahl übernimmt den Wert, statt das Formular abzuschicken
  document.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && e.target.classList && e.target.classList.contains("nr-in")) { e.preventDefault(); e.target.blur(); }
  }, true);
  document.addEventListener("focusout", function (e) {
    var t = e.target; if (t.classList && t.classList.contains("nr-in") && t.hasAttribute("data-v")) t.value = fmt(t, +t.getAttribute("data-v"));
  }, true);

  // „(33 ct Strom, 7 ct Einspeisung, 15 Jahre)“ hinter „Annahmen anpassen“
  function assumeText(price, feed, life) {
    var f = nf(2);
    return "(" + f.format(price) + " ct Strom, " + f.format(feed) + " ct Einspeisung, " + life + " Jahre)";
  }
  var EEG_HINT = {
    reform: "EEG 2027: 7 ct für neue Dachanlagen unter 20 kW bei Inbetriebnahme 2027 oder 2028, Einspeisung höchstens 50 % der Anlagenleistung, bis ein Smart Meter mit Steuerbox eingebaut ist. Ab 20 kWp ohne Vergütung gerechnet. Vom Bundestag am 10.12.2026 beschlossen, Bundesrat am 18.12.2026 passiert, am 23.12.2026 verkündet, EU-Genehmigung steht aus.",
    now: "7,70 ct gelten 20 Jahre ab Inbetriebnahme, für Anlagen bis 10 kWp, die noch bis 31.12.2026 ans Netz gehen. Für Anlagen ab 2027 gilt „EEG 2027“."
  };
  return { val: val, set: set, init: init, assumeText: assumeText, EEG_HINT: EEG_HINT };
})();
