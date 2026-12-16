// Verbrauch nach Monaten in Speicherklar Pro (src/pro-ui.js), ohne Browser:
// Monatswerte zählen erst mit allen zwölf Feldern, eine 0 zählt, ein leeres Feld nicht, der Jahreswert kommt zurück.
var fs = require("fs"), path = require("path"), assert = require("assert");
var src = fs.readFileSync(path.join(__dirname, "../src/pro-ui.js"), "utf8");
var a = src.indexOf("// ---------- Monatswerte"), b = src.indexOf("// Sonnendaten: zweistelliges");
assert(a > 0 && b > a, "Abschnitt Monatswerte nicht gefunden");

function setup(cons) {
  var els = {}, felder = { "f-cons": cons };
  function el(id) {
    return els[id] || (els[id] = { id: id, hidden: true, innerHTML: "", textContent: "", h: {},
      setAttribute: function () {}, addEventListener: function (t, f) { this.h[t] = f; } });
  }
  var FELDER = { val: function (id) { return felder[id]; }, set: function (id, v) { felder[id] = v; } };
  var state = { monthly: null };
  var api = new Function("$", "FELDER", "state", "MONTHS", src.slice(a, b) + "\nreturn { monthsOf: monthsOf };")(
    el, FELDER, state, ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]);
  return {
    api: api, state: state, cons: function () { return felder["f-cons"]; }, setCons: function (v) { felder["f-cons"] = v; },
    toggle: function () { var t = el("tog-month"); t.h.click.call(t); },
    type: function (i, v) {
      var tgt = { value: v, getAttribute: function (k) { return k === "data-m" ? String(i) : null; } };
      el("months").h.input({ target: tgt });
    }
  };
}

// monthsOf
var t = setup(4500), mo = t.api.monthsOf;
assert.strictEqual(mo(null), null);
assert.strictEqual(mo(["600", "600", "600", "", "", "", "", "", "", "", "", ""]), null, "3 Monate zählen nicht");
assert.deepStrictEqual(mo(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], "0 zählt");
assert.strictEqual(mo(new Array(12).fill("0")), null, "nur Nullen: kein Verbrauch");
assert.strictEqual(mo(new Array(12).fill(" ")), null);
assert.strictEqual(mo(["-5"].concat(new Array(11).fill("300"))), null, "negativ zählt nicht");
assert.deepStrictEqual(mo(["300,5"].concat(new Array(11).fill(300))), [300.5].concat(new Array(11).fill(300)));

// Fall aus dem Audit: Januar bis März je 600 kWh lassen 4.500 kWh stehen
t = setup(4500); t.toggle();
[0, 1, 2].forEach(function (i) { t.type(i, "600"); });
assert.strictEqual(t.cons(), 4500, "3 Monate ändern den Jahreswert nicht");
t.toggle();
assert.strictEqual(t.cons(), 4500, "Nur Jahreswert verwenden: 4.500 kWh");
assert.strictEqual(t.state.monthly, null);

// Alle zwölf ausgefüllt (mit einer 0): Summe ersetzt den Jahreswert, Zurück holt ihn wieder
t = setup(4500); t.toggle();
for (var i = 0; i < 12; i++) t.type(i, i === 6 ? "0" : "400");
assert.strictEqual(t.cons(), 4400, "Summe mit 0 im Juli");
t.type(3, "");
assert.strictEqual(t.cons(), 4500, "ein Feld geleert: wieder Jahreswert");
t.type(3, "500");
assert.strictEqual(t.cons(), 4500, "wieder vollständig");
t.toggle();
assert.strictEqual(t.cons(), 4500, "Nur Jahreswert verwenden nach vollständigen Monaten");

// Jahreswert, der während unvollständiger Monate geändert wurde, bleibt der neue
t = setup(4500); t.toggle(); t.type(0, "600"); t.setCons(5200);
for (i = 1; i < 12; i++) t.type(i, "300");
assert.strictEqual(t.cons(), 3900);
t.toggle();
assert.strictEqual(t.cons(), 5200);
console.log("Monatswerte: ok");
