// Übergabe Rechner → Pro: Dachneigung aus dem Hash (fromHash() in src/pro-ui.js), ohne Browser
var fs = require("fs"), path = require("path"), assert = require("assert");
var src = fs.readFileSync(path.join(__dirname, "../src/pro-ui.js"), "utf8");
var a = src.indexOf("function fromHash()"), b = src.indexOf("// ---------- Kostenlose Einordnung");
assert(a > 0 && b > a, "fromHash() nicht gefunden");
function fromHash(hash) {
  var location = { hash: hash, pathname: "/pro/", search: "" }, history = { replaceState: function () {} };
  return new Function("location", "history", src.slice(a, b) + "\nreturn fromHash();")(location, history);
}
[["tilt=0", 0], ["aspect=ow&tilt=0", 0], ["tilt=0.0", 0], ["tilt=15", 15], ["tilt=12.5", 12.5], ["tilt=35", 35], ["tilt=60", 60], ["tilt=90", 90],
 ["", 35], ["tilt=", 35], ["tilt=%20", 35], ["tilt=abc", 35], ["tilt=-5", 35], ["tilt=120", 35], ["tilt=1e3", 35], ["tilt=0x10", 35]
].forEach(function (c) {
  var o = fromHash("#plz=47807&kwp=9" + (c[0] ? "&" + c[0] : ""));
  o.roofs.forEach(function (r) { assert.strictEqual(r.tilt, c[1], c[0] || "ohne tilt"); });
});
assert.strictEqual(fromHash("#plz=47807&aspect=ow&tilt=0").roofs.length, 2);
console.log("fromHash: Dachneigung ok");
