var assert=require("assert"),S=require("../src/sim.js"),P=require("../src/pro.js");
var base={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,evTime:"eve",hp:0,price:33,feed:7.7,feedLimit:0,eeg:"now",life:15,
  cap:10,capKind:"nutzbar",pow:5,total:19000,store:6500,model:"Test"};
function run(name,over){var o=Object.assign({},base,over||{});var t=Date.now(),r=P.check(o);
  console.log(name.padEnd(28),"verdict",r.verdict.padEnd(7),"best",String(r.best.cap).padStart(2),"rec",String(r.rec.cap).padStart(2),
   "offerNet",Math.round(r.offer.net),"bestNet",Math.round(r.best.net),"€/kWh",Math.round(r.storePerKwh),r.storeRate,"pv €/kWp",Math.round(r.pvPerKwp),r.pvRate,"robust",r.robust,(Date.now()-t)+"ms");
  return r;}
var r=run("10 kWh, 650 €/kWh");
run("15 kWh teuer",{cap:15,store:11000});
run("5 kWh günstig",{cap:5,store:2200});
run("brutto 10.24, ohne Preis",{cap:10.24,capKind:"brutto",store:0,pow:0});
run("EEG 2027",{eeg:"reform",feed:7,feedLimit:0.5});
run("E-Auto + WP",{ev:3000,hp:4000,cap:12,store:7000});
run("Mehrere Dächer",{roofs:[{kwp:6,tilt:30,aspect:-90},{kwp:6,tilt:30,aspect:90},{kwp:2,tilt:10,aspect:0}],total:24000});
run("billig 3 kWh",{cap:3,store:1500});
r.scen.forEach(function(s){console.log("  ",s.name.padEnd(48),s.verdict,s.best,Math.round(s.offerNet));});
r.questions.forEach(function(q){console.log("  ?",q[0]);});
// Regression: kostenloser Rechner liefert dieselben Werte wie vorher
var p={region:"4",roofs:[{kwp:9,tilt:35,aspect:0}],cons:4500,ev:0,evTime:"eve",bat:8,bprice:500,life:15,price:33,feed:7.7,feedLimit:0};
var e=S.evaluate(p);console.log("free calc save",e.chosen.save.toFixed(4),"best",e.best.cap);
// Pro-Zeile für 8 kWh ohne Wärmepumpe muss mit dem kostenlosen Rechner übereinstimmen, wenn Leistung gleich
var r8=P.check(Object.assign({},base,{cap:8,pow:4,store:4000}));
var row=r8.rows.filter(function(x){return x.cap===8;})[0];
assert(Math.abs(row.save-e.chosen.save)<1e-6,"Abweichung zum kostenlosen Rechner "+row.save+" vs "+e.chosen.save);
console.log("OK");
// PV-Größe
var A=require("../src/plz2.json").gebiete["47"];
function pvrun(name,over){var o=Object.assign({},base,{region:A},over||{});var t=Date.now(),r=P.check(o),v=r.pvSize;
  console.log(name.padEnd(30),"PV",v.verdict.padEnd(7),"Angebot",v.Ko,"kWp",Math.round(v.offer.total),"| beste",v.best.K,"kWp +",v.best.bestCap,"kWh",Math.round(v.best.total),"| Empf.",v.rec.K,"| alt beste",r.pvAlt.best.K,"+",r.pvAlt.best.bestCap,"|",Date.now()-t,"ms");return r;}
pvrun("Dach max 15, EEG heute",{roofs:[{kwp:9,tilt:35,aspect:0,max:15}]});
pvrun("Dach max 15, EEG 2027",{roofs:[{kwp:9,tilt:35,aspect:0,max:15}],eeg:"reform",feed:7,feedLimit:0.5});
pvrun("Dach max 25, EEG 2027",{roofs:[{kwp:9,tilt:35,aspect:0,max:25}],eeg:"reform",feed:7,feedLimit:0.5});
pvrun("ohne Max, EEG heute");
pvrun("Ost-West max 8+8",{roofs:[{kwp:5,tilt:30,aspect:-90,max:8},{kwp:5,tilt:30,aspect:90,max:8}],total:21000});
assert(Math.abs(P.tariff({feed:7.7},12)-7.527)<0.01,"Mischsatz 12 kWp");
var rr=P.check(Object.assign({},base,{region:A}));assert(rr.pvSize.offer.bestCap===rr.best.cap||rr.best.cap>15,"Speicher im Raster = Speicher-Optimum");
console.log("PV OK");
// Eigenes Stundenwetter je PLZ-Gebiet mit Temperatur und zehn Wetterjahren (wetter/<PLZ2>.bin.gz, seit 29.11.2026)
var fs=require("fs"),zlib=require("zlib");
var WX=S.weatherData(new Uint8Array(zlib.gunzipSync(fs.readFileSync(__dirname+"/../wetter/47.bin.gz"))));
assert(Math.abs(S.tempFactor(0,25,0)*0.9906-1)<1e-9,"Temperaturfaktor bei 25 °C ohne Sonne");
assert(S.tempFactor(800,30,1)<S.tempFactor(300,5,1),"warme Module verlieren Leistung");
var t1=Date.now(),rw=P.check(Object.assign({},base,{region:Object.assign({},A,{weather:WX})}));
assert(rw.weather&&rw.years&&rw.years.length===10,"zehn Wetterjahre");
assert(rw.years.every(function(y){return y.gen>7500&&y.gen<11500;}),"Erzeugung je Jahr plausibel");
assert(Math.abs(rw.gen/9-1031)<15,"Jahresertrag PLZ 47 nahe am Mittel "+(rw.gen/9));
console.log("Wetter PLZ 47: verdict",rw.verdict,"best",rw.best.cap,"Jahre",rw.years.map(function(y){return y.year+":"+y.best;}).join(" "),(Date.now()-t1)+"ms");
// ohne Wetterdatei bleibt alles wie vorher (kostenloser Rechner und Fallback in Pro)
var r0=P.check(Object.assign({},base,{region:A}));assert(r0.years===null&&!r0.weather,"Fallback ohne Wetter");
console.log("Wetter OK");
// Wechselrichter im Speicherpreis (seit 06.12.2026): Preise nicht einordnen, Rechnung unverändert, Frage an den Installateur
// Wechselrichter mit 1.500 € (markt.js) abgezogen: Speicher wie ein Angebot mit 1.500 € weniger, PV-Preis um 1.500 € höher
var ri=P.check(Object.assign({},base,{inv:"ja"})),rn=P.check(Object.assign({},base,{inv:"nein"})),rd=P.check(Object.assign({},base,{store:base.store-1500}));
assert(ri.storeInv&&ri.invDed===1500&&ri.store===base.store-1500&&ri.storeRate&&ri.pvRate,"WR abgezogen, Preise eingeordnet");
assert(Math.abs(ri.offer.net-rd.offer.net)<1e-9&&ri.rec.cap===rd.rec.cap&&ri.pv===rn.pv+1500,"WR abgezogen: Rechnung wie ohne WR, PV mit WR");
var rk=P.check(Object.assign({},base,{inv:"ja",store:2000}));assert(rk.storeInv&&!rk.invDed&&rk.storeRate===null&&rk.pvRate===null,"zu kleiner Speicherpreis: nichts abziehen, Preise offen");
console.log("Eltern-Angebot:",(function(){var x=P.check(Object.assign({},base,{region:A,cap:9.7,total:26905,store:6820,inv:"ja",roofs:[{kwp:13.92,tilt:35,aspect:0}],pow:5}));return Math.round(x.storePerKwh)+" €/kWh "+x.storeRate+", PV "+Math.round(x.pvPerKwp)+" €/kWp "+x.pvRate;})());
assert(ri.questions.some(function(q){return /normalen Wechselrichter/.test(q[0]);}),"WR-Frage fehlt");
assert(!rn.storeInv&&rn.storeRate,"ohne WR: Preis eingeordnet");
var ru=P.check(Object.assign({},base,{inv:"unklar"}));assert(ru.storeRate&&ru.questions.some(function(q){return /Steckt im Speicherpreis/.test(q[0]);}),"unklar: Frage fehlt");
var re=P.check(Object.assign({},base,{inv:"ja",store:0}));assert(!re.storeInv&&re.storeEst,"ohne Speicherpreis zählt die WR-Angabe nicht");
console.log("WR OK");
// Dynamischer Tarif und Modul 3 (seit 08.12.2026): mit festem Preis = Hauptrechnung, Steuerungen der Größe nach geordnet
(function(){
  var b=fs.readFileSync(__dirname+"/../preise/2025.bin"),spot=new Float64Array(8760);for(var i=0;i<8760;i++)spot[i]=b.readInt16LE(2*i);
  var mean=spot.reduce(function(a,c){return a+c;},0)/8760;assert(Math.abs(mean-89.3)<0.1,"Börsenpreise 2025 Mittel "+mean);
  var flat=new Float64Array(8760).fill(50),o=Object.assign({},base,{region:A,hp:3500}),r=P.check(o),t=Date.now();
  var f=P.dynamic(o,r,flat,null);
  f.rows.forEach(function(x){if(x.cap)assert(Math.abs(x.regel-x.fest)<0.5&&Math.abs(x.klug-x.fest)<1&&Math.abs(x.netz-x.fest)<1,"fester Börsenpreis = Hauptrechnung bei "+x.cap+" kWh: "+x.regel+"/"+x.klug+"/"+x.netz+" vs "+x.fest);});
  f.rows.forEach(function(x){var m=r.rows.filter(function(y){return Math.abs(y.cap-x.cap)<1e-9;})[0];if(x.cap&&m)assert(Math.abs(m.save-x.fest)<0.5,"fest ohne negative Stunden = Hauptrechnung bei "+x.cap+": "+x.fest+" vs "+m.save);});
  var d=P.dynamic(o,r,spot,"westnetz");
  assert(d.rows.every(function(x){return x.cap===0||x.regel>=0;}),"Regel");
  d.rows.forEach(function(x){assert(x.klug>=x.regel-1&&x.netz>=x.klug-1,"klug ≥ Regel, Netzladung ≥ klug bei "+x.cap);});
  assert(d.steuVE&&d.neg>300,"Modul 3 mit Wärmepumpe, negative Stunden");
  var x8=d.rows.filter(function(x){return x.cap===8;})[0];
  console.log("Dyn 8 kWh (Region 4, WP 3.500, Westnetz): fest",Math.round(x8.fest),"Regel",Math.round(x8.regel),"klug",Math.round(x8.klug),"Netz",Math.round(x8.netz),"€/J, Netzladung",Math.round(x8.gc),"kWh,",(Date.now()-t)+"ms");
  console.log("Dyn OK");
})();
// Spanne (seit 12/2026): drei Fälle, Basis = Hauptrechnung, Strompreis/Lebensdauer verschoben
var rc=P.check(base);assert(rc.cases.length===3&&Math.abs(rc.cases[1].offerNet-rc.offer.net)<1e-9,"Basisfall = Hauptrechnung");
assert(rc.cases[0].offerNet<rc.cases[1].offerNet&&rc.cases[1].offerNet<rc.cases[2].offerNet,"Spanne geordnet");
console.log("Spanne OK",rc.cases.map(function(c){return c.key+" "+Math.round(c.offerNet)+" best "+c.best;}).join(" | "));
