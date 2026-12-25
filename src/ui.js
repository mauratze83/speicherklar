(function(){
  var nf0=new Intl.NumberFormat("de-DE",{maximumFractionDigits:0});
  var nf1=new Intl.NumberFormat("de-DE",{minimumFractionDigits:1,maximumFractionDigits:1});
  var nf2=new Intl.NumberFormat("de-DE",{minimumFractionDigits:2,maximumFractionDigits:2});
  var $=function(id){return document.getElementById(id);};
  var state={aspect:null,evTime:"eve",eeg:"reform",region:"4"};
  // Start ohne Beispielwerte (seit 03.12.2026): gerechnet wird erst, wenn PLZ, Ausrichtung, PV-Leistung und
  // Haushaltsstrom da sind. Die Speichergröße folgt der besten Größe, bis jemand sie selbst verschiebt.
  var batAuto=true,example=false,saved="",quiet=false;
  // Letzte eigene Eingaben bleiben im Browser (Local Storage, nur auf diesem Gerät), wie bei Speicherklar Pro
  var STORE_KEY="speicherklar-rechner";
  function storeGet(){try{return localStorage.getItem(STORE_KEY)||"";}catch(e){return "";}}
  function storeSet(v){try{if(v)localStorage.setItem(STORE_KEY,v);else localStorage.removeItem(STORE_KEY);}catch(e){}}
  var NEED={plz:"Postleitzahl",aspect:"Ausrichtung",pv:"PV-Leistung",cons:"Haushaltsstrom"};
  var ASPECT_NAME={"0":"Süd","-45":"Südost","45":"Südwest","ow":"Ost-West","-90":"Ost","90":"West"};

  function seg(id,key,after){
    var btns=document.querySelectorAll("#"+id+" button");
    Array.prototype.forEach.call(btns,function(btn){
      btn.addEventListener("click",function(){
        state[key]=btn.getAttribute("data-v");
        Array.prototype.forEach.call(btns,function(b){b.setAttribute("aria-pressed",String(b===btn));});
        if(after)after();
        render();
      });
    });
  }

  function regionFromPlz(){
    var v=$("plz").value.replace(/\D/g,"");
    if(v.length===5&&REGIONS[v[0]]){state.region=v[0];return true;}
    return false;
  }

  function roofs(){
    var kwp=V("pv"),tilt=V("tilt");
    if(state.aspect==="ow")return [{kwp:kwp/2,tilt:tilt,aspect:-90},{kwp:kwp/2,tilt:tilt,aspect:90}];
    return [{kwp:kwp,tilt:tilt,aspect:+(state.aspect||0)}];
  }

  // Werte über FELDER (src/felder.js): getippte Zahl, sonst der Regler
  var V=function(id){return FELDER.val(id);};
  function read(){
    return {region:state.region,roofs:roofs(),cons:V("cons"),ev:V("ev"),hp:V("hp"),evTime:state.evTime,
      bat:V("bat"),bprice:V("bprice"),life:V("life"),price:V("price"),
      feed:state.eeg==="reform"&&roofs().reduce(function(s,r){return s+r.kwp;},0)>=20?0:V("feed"),feedLimit:state.eeg==="reform"?0.5:0};
  }

  function outputs(p,plzOk){
    var plzIn=$("plz").value.replace(/\D/g,"");
    $("o-plz").textContent=plzOk?REGIONS[p.region].n:plzIn?"5-stellige PLZ eingeben":"";
    $("o-plz").className=plzOk||!plzIn?"":"warn";
    $("assume-sum").textContent=FELDER.assumeText(p.price,p.feed,p.life);
    $("h-eeg").textContent=FELDER.EEG_HINT[state.eeg];
  }

  // Zählerrollen: einmal aufbauen, danach nur die Ziffernstreifen verschieben
  var WHEELS=5,strips=[];
  (function buildWheels(){
    var el=$("wheels"),html="";
    for(var i=0;i<WHEELS;i++){
      html+='<span class="wheel" aria-hidden="true"><span class="strip">';
      for(var d=0;d<10;d++)html+="<span>"+d+"</span>";
      html+="</span></span>";
    }
    el.innerHTML=html+'<span class="unit">kWh / Jahr</span>';
    strips=el.querySelectorAll(".strip");
  })();
  // Die Rollen drehen erst, wenn der Zähler zu sehen ist (auf dem Handy liegt er weit unten)
  var wheelsSeen=!("IntersectionObserver" in window),wheelsVal=null;
  if(!wheelsSeen){
    try{
      var wio=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;wio.disconnect();wheelsSeen=true;
        var w=$("wheels");w.classList.add("roll");if(wheelsVal!==null)wheels(wheelsVal);setTimeout(function(){w.classList.remove("roll");},1400);},{threshold:0.6});
      wio.observe($("wheels"));
    }catch(e){wheelsSeen=true;}
  }
  function wheels(n){
    if(!wheelsSeen){wheelsVal=n;$("wheels").setAttribute("aria-label",nf0.format(n)+" Kilowattstunden pro Jahr");return;}
    var s=String(Math.min(99999,Math.max(0,Math.round(n)))).padStart(WHEELS,"0");
    for(var i=0;i<WHEELS;i++)strips[i].style.transform="translateY("+(-(+s[i])*10)+"%)";
    $("wheels").setAttribute("aria-label",nf0.format(n)+" Kilowattstunden pro Jahr");
  }

  function euro(v){return (v<0?"−":"")+nf0.format(Math.abs(v))+" €";}

  function chart(res,p){
    var W=560,H=210,pl=50,pr=8,pt=20,pb=28,iw=W-pl-pr,ih=H-pt-pb;
    var vals=res.sweep.map(function(s){return s.net;});
    var max=Math.max(0,Math.max.apply(null,vals)),min=Math.min(0,Math.min.apply(null,vals));
    var span=max-min||1;
    var step=Math.pow(10,Math.floor(Math.log10(span/4)));[1,2,2.5,5,10].some(function(m){if(span/(step*m)<=5){step*=m;return true;}return false;});
    var top=Math.ceil(max/step)*step,bot=Math.floor(min/step)*step;if(top===bot)top=bot+step;
    var y=function(v){return pt+(top-v)/(top-bot)*ih;};
    var bw=iw/15,svg="";
    for(var t=bot;t<=top+1e-9;t+=step){
      svg+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+y(t)+'" y2="'+y(t)+'" stroke="var(--line)" stroke-width="1"'+(Math.abs(t)<1e-9?'':' stroke-dasharray="2 3"')+'/>';
      svg+='<text x="'+(pl-6)+'" y="'+(y(t)+4)+'" text-anchor="end">'+(t<0?"−":"")+nf0.format(Math.abs(t))+'</text>';
    }
    res.sweep.forEach(function(s,i){
      var x=pl+i*bw+bw*0.18,w=bw*0.64,y0=y(0),y1=y(s.net);
      var isBest=s.cap===res.best.cap&&res.best.net>0;
      var col=s.net<0?"var(--neg)":isBest?"var(--sun)":"var(--c-imp)",hgt=Math.max(1,Math.abs(y1-y0));
      svg+='<rect x="'+x+'" y="'+Math.min(y0,y1)+'" width="'+w+'" height="'+hgt+'" fill="'+col+'" rx="2"'+(s.net<0?' opacity="0.75"':'')+'/>';
      if(isBest)svg+='<text class="best" x="'+Math.min(W-pr-30,Math.max(pl+30,x+w/2))+'" y="'+Math.max(10,y1-(s.cap===p.bat?8:5))+'" text-anchor="middle">+'+nf0.format(s.net)+' €</text>';
      if(s.cap===p.bat)svg+='<rect x="'+(x-3)+'" y="'+(Math.min(y0,y1)-3)+'" width="'+(w+6)+'" height="'+(hgt+6)+'" fill="none" stroke="var(--ink)" stroke-width="1.5" rx="3"/>';
      svg+='<text x="'+(x+w/2)+'" y="'+(H-10)+'" text-anchor="middle">'+s.cap+'</text>';
    });
    svg+='<text x="'+(W-pr)+'" y="'+(H-0.5)+'" text-anchor="end">kWh</text>';
    svg+='<text x="4" y="'+(pt-2)+'">€</text>';
    $("chart").innerHTML=svg;
  }


  // ---------- Tageskurve ----------
  // Kubische Bézierkurve wie --ease-out in CSS: cubic-bezier(0.23, 1, 0.32, 1)
  function bezier(x1,y1,x2,y2){return function(t){var lo=0,hi=1,m=t;for(var i=0;i<24;i++){m=(lo+hi)/2;var x=3*(1-m)*(1-m)*m*x1+3*(1-m)*m*m*x2+m*m*m;if(x<t)lo=m;else hi=m;}return 3*(1-m)*(1-m)*m*y1+3*(1-m)*m*m*y2+m*m*m;};}
  var EASE=bezier(0.23,1,0.32,1);
  var REDUCE=false;try{REDUCE=window.matchMedia("(prefers-reduced-motion: reduce)").matches;}catch(e){}
  var MONTH_NAME=["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"];
  var DAYBOX={l:40,t:22,w:500,h:190},DAYH=250,dayState={month:5,days:null,shown:null,anim:0,built:"",paths:null,line:null};
  $("daylegend").innerHTML=DRAW.legend();
  var rz=0;window.addEventListener("resize",function(){cancelAnimationFrame(rz);rz=requestAnimationFrame(function(){if(dayState.shown)dayFrame(dayState.shown);});});

  function dayTarget(){
    var d=dayState.days,st=DRAW.stack(d[dayState.month]);
    var ym=Math.max(DRAW.stack(d[5]).max,DRAW.stack(d[11]).max),step=DRAW.niceStep(ym,4);
    st.ymax=Math.ceil(ym/step)*step;return st;
  }
  function dayFrame(st){
    var svg=$("daychart"),W=Math.max(280,Math.round(svg.getBoundingClientRect().width||560));
    DAYBOX.w=W-DAYBOX.l-14;DAYBOX.h=W<480?170:190;svg.setAttribute("viewBox","0 0 "+W+" "+(DAYBOX.h+DAYBOX.t+30));
    var g=DRAW.dayGeometry(st,DAYBOX,st.ymax),key=W+"|"+st.ymax;
    if(dayState.built!==key){
      var s=DRAW.dayAxes(DAYBOX,st.ymax,g.x,g.y);
      g.areas.forEach(function(d,i){s+='<path class="area '+DRAW.LAYERS[i].cls+'" d="'+d+'"/>';});
      svg.innerHTML=s+'<path class="lline" d="'+g.load+'"/>';
      dayState.built=key;dayState.paths=svg.querySelectorAll("path.area");dayState.line=svg.querySelector("path.lline");
    }else{
      // Während der Überblendung nur die Flächen und die Lastlinie neu setzen, Achsen bleiben stehen
      g.areas.forEach(function(d,i){dayState.paths[i].setAttribute("d",d);});
      dayState.line.setAttribute("d",g.load);
    }
  }
  function lerpStack(a,b,t){
    var L=function(x,y){var o=[];for(var i=0;i<24;i++)o.push(x[i]+(y[i]-x[i])*t);return o;};
    return {layers:a.layers.map(function(la,i){return {bottom:L(la.bottom,b.layers[i].bottom),top:L(la.top,b.layers[i].top)};}),load:L(a.load,b.load),ymax:a.ymax+(b.ymax-a.ymax)*t};
  }
  function drawDay(){
    var target=dayTarget(),from=dayState.shown;
    cancelAnimationFrame(dayState.anim);
    if(!from||REDUCE){dayState.shown=target;dayFrame(target);}
    else{
      var t0=performance.now(),D=240;
      var step=function(now){var k=Math.min(1,(now-t0)/D),cur=lerpStack(from,target,EASE(k));dayState.shown=cur;dayFrame(cur);if(k<1)dayState.anim=requestAnimationFrame(step);};
      dayState.anim=requestAnimationFrame(step);
    }
    var m=dayState.days[dayState.month],sum=function(a){var s=0;for(var i=0;i<24;i++)s+=a[i];return s;};
    var imp=sum(m.imp),socMax=Math.max.apply(null,m.soc),full=-1;
    for(var h=0;h<24;h++)if(m.soc[h]>=0.95){full=h;break;}
    var name=MONTH_NAME[dayState.month];
    $("daysum").innerHTML=full>=0
      ?"Im "+name+" ist der Speicher im Schnitt gegen <b>"+(full+1)+" Uhr voll</b> und versorgt das Haus abends. Aus dem Netz kommen nur <b>"+nf1.format(imp)+" kWh am Tag</b>."
      :"Im "+name+" wird der Speicher im Schnitt nur zu <b>"+Math.round(socMax*100)+" % voll</b>. Aus dem Netz kommen <b>"+nf1.format(imp)+" kWh am Tag</b>, ein größerer Speicher ändert daran wenig.";
  }

  // Kurze Ansage für Screenreader: erst wenn die Eingabe kurz ruht, nicht beim ersten Laden
  var srTimer=null,srFirst=true;
  function announce(t){
    if(srFirst){srFirst=false;return;}
    clearTimeout(srTimer);srTimer=setTimeout(function(){$("sr-status").textContent=t;},800);
  }

  // Welche der vier Pflichtangaben fehlen noch? Zahlenfelder zählen erst, wenn jemand sie gesetzt hat (data-v).
  function filled(id){var b=document.querySelector('.nr-in[data-for="'+id+'"]');return !!(b&&b.hasAttribute("data-v"));}
  function missing(plzOk){
    var ok={plz:plzOk,aspect:state.aspect!==null,pv:filled("pv"),cons:filled("cons")};
    Object.keys(ok).forEach(function(k){var f=$("n-"+k);f.classList.toggle("ok",ok[k]);f.classList.toggle("offen",!ok[k]);if(k==="pv"||k==="cons")f.classList.toggle("leer",!ok[k]);});
    Array.prototype.forEach.call(document.querySelectorAll("#leer-list li"),function(li){li.classList.toggle("ok",!!ok[li.getAttribute("data-k")]);});
    return Object.keys(ok).filter(function(k){return !ok[k];});
  }
  function showEmpty(miss){
    var n=miss.length,t=n===1?"Noch 1 Angabe, dann rechne ich.":"Noch "+n+" Angaben, dann rechne ich.";
    $("leer-h").textContent=t;$("leer").hidden=false;$("res-body").hidden=true;$("f-bat").hidden=true;
    $("rbar").href="#inputs";$("rbar").querySelector(".rbar-cap").textContent="Rechner";
    $("rbar-main").textContent=n===1?"Noch 1 Angabe":"Noch "+n+" Angaben";
    $("rbar-sub").textContent=miss.map(function(k){return NEED[k];}).join(", ");
    $("to-pro").href="pro/";
    announce(t);
  }

  function render(){
    var plzOk=regionFromPlz(),miss=missing(plzOk);
    var p=read();outputs(p,plzOk);
    if(miss.length){showEmpty(miss);return;}
    $("leer").hidden=true;$("res-body").hidden=false;$("f-bat").hidden=false;$("res-tag").hidden=!example;
    BEWERTEN.show("rechner",!example);
    $("rbar").href="#ergebnis";$("rbar").querySelector(".rbar-cap").textContent=example?"Beispielhaus":"Dein Ergebnis";
    var res=evaluate(p);
    // Solange niemand die Speichergröße verschoben hat, zeigt der Rechner die Größe, bei der am meisten übrig bleibt
    if(batAuto&&res.best.net>0&&res.best.cap!==p.bat){FELDER.set("bat",res.best.cap);p.bat=res.best.cap;res.chosen=res.sweep[p.bat-1];}
    if(!example&&!quiet)markResult();
    var c=res.chosen,b=res.base;
    $("yield").textContent="Deine Anlage erzeugt rund "+nf0.format(Math.round(b.gen/10)*10)+" kWh im Jahr ("+nf0.format(b.gen/res.kwp)+" kWh je kWp, "+ASPECT_NAME[state.aspect]+", "+V("tilt")+"°)."
      +(b.curt>20?" Durch die 50-%-Grenze gehen ohne Speicher etwa "+nf0.format(b.curt)+" kWh verloren.":"");
    wheels(c.extraSelf);
    $("meterfoot").textContent=p.feed>0
      ?"Solarstrom, der sonst für "+nf2.format(p.feed)+" ct ins Netz gegangen wäre und jetzt "+nf2.format(p.price)+" ct Netzstrom ersetzt."
      :"Solarstrom, der ohne Speicher unvergütet ins Netz gegangen wäre und jetzt "+nf2.format(p.price)+" ct Netzstrom ersetzt.";
    $("k-save").textContent=euro(c.save);
    $("k-pay").textContent=isFinite(c.payback)?nf1.format(c.payback)+" J.":"nie";
    $("k-cost").textContent="bei "+euro(c.cost)+" Anschaffung";
    $("k-net").textContent=(c.net>=0?"+":"")+euro(c.net);
    $("k-net").style.color=c.net>=0?"var(--pos)":"var(--neg)";
    $("k-netd").textContent="nach "+p.life+" Jahren";
    $("b-aut").textContent=Math.round(b.autarky*100)+" % → "+Math.round(c.r.autarky*100)+" %";
    $("b-ev").textContent=Math.round(b.selfRate*100)+" % → "+Math.round(c.r.selfRate*100)+" %";
    $("t-aut0").style.transform="scaleX("+b.autarky+")";$("t-aut1").style.transform="scaleX("+c.r.autarky+")";
    $("t-ev0").style.transform="scaleX("+b.selfRate+")";$("t-ev1").style.transform="scaleX("+c.r.selfRate+")";
    var v;
    if(c.net>=0)v='Mit '+p.bat+' kWh <span class="ok">rechnet sich der Speicher nach etwa '+nf1.format(c.payback)+' Jahren.</span>';
    else v='Mit '+p.bat+' kWh <span class="no">holt der Speicher seine Kosten in '+p.life+' Jahren nicht rein.</span>';
    if(res.best.cap!==p.bat)v+=res.best.net>0?' Am meisten bleibt bei '+res.best.cap+' kWh übrig.':' Bei diesen Preisen rechnet sich keine Größe.';
    else if(res.best.net>0)v+=' Das ist auch die wirtschaftlichste Größe.';
    $("verdict").innerHTML=v;
    $("sweepsum").innerHTML=res.best.net>0?"Mit deinen Werten bleibt am meisten bei <b>"+res.best.cap+"&nbsp;kWh</b>: +"+euro(res.best.net).replace(" €","&nbsp;€")+" nach "+p.life+" Jahren, bezahlt nach "+nf1.format(res.best.payback)+" Jahren.":"Mit deinen Werten rechnet sich keine Speichergröße.";
    chart(res,p);
    var okNet=c.net>=0&&isFinite(c.payback);
    $("rbar-main").textContent=p.bat+" kWh · "+(okNet?"bezahlt nach "+nf1.format(c.payback)+" J.":"rechnet sich nicht");
    $("rbar-sub").innerHTML=(c.net>=0?"+":"")+euro(c.net)+" nach "+p.life+" Jahren"+(res.best.net>0?" · <i>"+(res.best.cap===p.bat?"wirtschaftlichste Größe":"am meisten bleibt bei "+res.best.cap+" kWh")+"</i>":"");
    dayState.days=daySeries(res.gen,res.load,p.bat,res.fc);drawDay();
    announce($("verdict").textContent+" Ersparnis "+euro(c.save)+" pro Jahr, Bilanz "+$("k-net").textContent+" nach "+p.life+" Jahren.");
    // Übergabe an den Angebots-Check im Hash (wird nicht an einen Server gesendet)
    var q={plz:$("plz").value.replace(/\D/g,""),kwp:V("pv"),aspect:state.aspect,tilt:V("tilt"),cons:p.cons,ev:p.ev,hp:p.hp,evt:p.evTime,bat:p.bat,price:p.price,eeg:state.eeg,feed:p.feed,life:p.life};
    $("to-pro").href="pro/#"+Object.keys(q).map(function(k){return k+"="+encodeURIComponent(q[k]);}).join("&");
    q.bprice=p.bprice;saved=Object.keys(q).map(function(k){return k+"="+encodeURIComponent(q[k]);}).join("&");
    if(!example){storeSet(saved);$("forget").hidden=false;}
    // Kasten zu Speicherklar Pro direkt unter den Kennzahlen, mit der besten Größe für dieses Haus
    var pt=" Prüf es kostenlos, als Ampel: grün, gelb oder rot. Der Bericht zeigt dann die beste Kombination aus PV-Anlage und Speicher. PLZ, Dach und Verbrauch von hier werden übernommen.";
    if(example){$("procta-h").textContent="Du hast schon ein Angebot?";$("procta-txt").textContent=pt.slice(1);}
    else if(res.best.net>0){$("procta-h").textContent="Für dein Haus bleibt bei "+res.best.cap+"\u00a0kWh am meisten übrig.";$("procta-txt").textContent="Steht in deinem Angebot eine andere Größe?"+pt;}
    else{$("procta-h").textContent="Bei deinen Werten rechnet sich keine Speichergröße.";$("procta-txt").textContent="Steht trotzdem ein Speicher in deinem Angebot?"+pt;}
  }

  seg("aspect","aspect");
  seg("evtime","evTime");
  Array.prototype.forEach.call(document.querySelectorAll("#daymonth button"),function(btn){btn.addEventListener("click",function(){dayState.month=+btn.getAttribute("data-v");Array.prototype.forEach.call(document.querySelectorAll("#daymonth button"),function(x){x.setAttribute("aria-pressed",String(x===btn));});drawDay();});});
  seg("eeg","eeg",function(){
    // EEG 2027 (Bundestag 10.12.2026): 7 ct für Dachanlagen unter 20 kW, Einspeisung höchstens 50 % bis zum Smart Meter
    if(state.eeg==="reform"){state.prevFeed=V("feed");FELDER.set("feed",7);}
    else FELDER.set("feed",state.prevFeed&&+state.prevFeed>0&&+state.prevFeed!==7?state.prevFeed:7.7);
  });

  // Zählung ohne Cookies (Umami), nur wenn das Skript geladen ist; keine Eingabewerte
  // Ereignisse vor dem Laden von Umami (z. B. beim Öffnen eines gespeicherten Links) warten bis zum load-Ereignis
  var tq=null;
  function track(n){try{if(window.umami)window.umami.track(n);else if(document.readyState!=="complete"){if(!tq){tq=[];window.addEventListener("load",function(){var q=tq;tq=null;q.forEach(function(x){try{if(window.umami)window.umami.track(x);}catch(e){}});});}tq.push(n);}}catch(e){}}
  $("to-pro").addEventListener("click",function(){track("rechner-zu-pro");});
  // Wird der Kasten zu Speicherklar Pro überhaupt gesehen? Einmal je Seitenaufruf, nicht beim Beispielhaus (ohne Werte)
  (function(){
    var box=$("procta"),seen=false;if(!box||!("IntersectionObserver" in window))return;
    try{var io=new IntersectionObserver(function(es){if(!seen&&!example&&es[0].isIntersecting){seen=true;track("rechner-pro-gesehen");io.disconnect();}},{threshold:0.6});io.observe(box);}catch(e){}
  })();
  // Ergebnis als Link speichern: die Werte stehen nur im Hash der Adresse, nichts geht an einen Server
  function savedUrl(){return location.origin+location.pathname+"#"+saved;}
  // Rückmeldung gut sichtbar: Knopf zeigt „Link kopiert ✓“, darunter ein Kasten mit dem Hinweis
  var saveLabel=$("save-link").textContent,saveTimer=null;
  function saveMsg(t){var m=$("save-msg");m.textContent=t;m.className="ok";
    var bt=$("save-link");bt.textContent="Link kopiert ✓";if(saveTimer)clearTimeout(saveTimer);saveTimer=setTimeout(function(){bt.textContent=saveLabel;},4000);}
  // Ohne Zwischenablage: Link zum Markieren anzeigen (nicht in die Adresszeile, sonst sähe Umami die Werte)
  function showUrl(url){var m=$("save-msg");m.className="ok";m.textContent="Kopier dir diesen Link: ";var i=document.createElement("input");i.className="in";i.readOnly=true;i.value=url;i.style.width="100%";i.addEventListener("focus",function(){i.select();});m.appendChild(i);i.focus();}
  // Nachfrage-Test Angebots-Upload (17.12.2026): zählt nur den Wunsch (Umami und Zähler im Worker, ohne Daten zur Person)
  function wunsch(o){try{if(window.BW_API)fetch(BW_API+"/wunsch",{method:"POST",keepalive:true,headers:{"Content-Type":"application/json"},body:JSON.stringify({ort:o})}).catch(function(){});}catch(e){}}
  $("upl-l-btn").addEventListener("click",function(){track("start-upload-wunsch");wunsch("start");$("upl-l").innerHTML='Danke, das zähle ich mit. Bis dahin prüfst du dein Angebot mit drei Zahlen daraus: <a href="pro/">kostenlose Ampel</a>.';});
  $("upl-r-btn").addEventListener("click",function(){track("rechner-upload-wunsch");wunsch("rechner");$("upl-r").textContent="Danke, das zähle ich mit. Bis dahin reichen drei Zahlen aus dem Angebot: Speichergröße, Gesamtpreis und PV-Leistung.";});
  $("save-link").addEventListener("click",function(){
    if(!saved)return;var url=savedUrl();track("rechner-link");
    var coarse=window.matchMedia&&window.matchMedia("(pointer:coarse)").matches;
    if(coarse&&navigator.share){navigator.share({title:"Mein Ergebnis im Speicher-Rechner",url:url}).catch(function(){});return;}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(url).then(function(){saveMsg("Link kopiert. Leg ihn dir als Lesezeichen ab oder schick ihn dir selbst.");},function(){showUrl(url);});}
    else showUrl(url);
  });
  // Eingaben auf diesem Gerät löschen: Speicher leeren und den Rechner leer neu laden (ohne Formular-Wiederherstellung)
  $("forget").addEventListener("click",function(){storeSet("");track("rechner-loeschen");location.replace(location.pathname+location.search);});
  var used=false;function markUsed(){if(!used){used=true;track("rechner-genutzt");}}
  // Einmal je Seitenaufruf: alle vier Angaben selbst eingetragen, das Ergebnis steht (ohne Werte)
  var resulted=false;function markResult(){if(!resulted){resulted=true;track("rechner-ergebnis");}}
  // Beispielhaus: füllt die vier Pflichtangaben mit den Werten am Knopf (gleich wie Hausgrafik und build.py)
  $("beispiel").addEventListener("click",function(){
    var d=this.dataset;example=true;batAuto=true;
    $("plz").value=d.plz;FELDER.set("pv",+d.pv);FELDER.set("cons",+d.cons);state.aspect=d.aspect;
    Array.prototype.forEach.call(document.querySelectorAll("#aspect button"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v")===d.aspect));});
    track("rechner-beispiel");render();
    if(window.matchMedia&&window.matchMedia("(max-width:860px)").matches)$("ergebnis").scrollIntoView({behavior:REDUCE?"auto":"smooth",block:"start"});
  });
  // Eigene Eingaben beenden das Beispielhaus; wer die Speichergröße selbst verschiebt, behält sie
  function own(e){if(!e.isTrusted)return;example=false;var t=e.target;if(t.id==="bat"||t.getAttribute("data-for")==="bat")batAuto=false;}
  $("inputs").addEventListener("input",own,true);
  Array.prototype.forEach.call(document.querySelectorAll("#inputs .seg button"),function(b){b.addEventListener("click",function(e){if(e.isTrusted)example=false;},true);});
  $("inputs").addEventListener("change",markUsed);
  Array.prototype.forEach.call(document.querySelectorAll("#inputs .seg button"),function(b){b.addEventListener("click",markUsed);});

  // Tasten − und + neben dem Regler für die Speichergröße
  function stepBat(d){batAuto=false;example=false;var el=$("bat"),v=Math.max(+el.min,Math.min(+el.max,Math.round(V("bat"))+d));if(v===V("bat"))return;el.value=v;
    el.dispatchEvent(new Event("input",{bubbles:true}));el.dispatchEvent(new Event("change",{bubbles:true}));}
  $("bat-minus").addEventListener("click",function(){stepBat(-1);});
  $("bat-plus").addEventListener("click",function(){stepBat(1);});

  // Ergebnisleiste am Handy: sichtbar, solange die Eingaben im Bild sind und das Ergebnis nicht
  (function(){
    var bar=$("rbar");if(!bar||!("IntersectionObserver" in window))return;
    var inForm=false,inRes=false;
    function upd(){var on=inForm&&!inRes;bar.classList.toggle("show",on);bar.setAttribute("aria-hidden",String(!on));bar.tabIndex=on?0:-1;}
    try{
      new IntersectionObserver(function(es){inForm=es[0].isIntersecting;upd();},{rootMargin:"-30% 0px -30% 0px"}).observe($("inputs"));
      new IntersectionObserver(function(es){inRes=es[0].isIntersecting;upd();},{rootMargin:"0px 0px -120px 0px"}).observe($("ergebnis"));
    }catch(e){}
  })();

  FELDER.init($("inputs"));
  $("assume-sum").textContent=FELDER.assumeText(V("price"),V("feed"),V("life"));$("h-eeg").textContent=FELDER.EEG_HINT[state.eeg];
  var pending=null;
  $("inputs").addEventListener("input",function(){if(pending)cancelAnimationFrame(pending);pending=requestAnimationFrame(render);});
  $("inputs").addEventListener("submit",function(e){e.preventDefault();});
  // Werte aus einem gespeicherten Link oder aus dem Browser übernehmen (gleiche Schlüssel)
  function applyQ(h){
    if(!h||h.indexOf("plz=")<0||h.indexOf("cons=")<0||h.indexOf("kwp=")<0)return false;
    var q={};h.split("&").forEach(function(kv){var i=kv.indexOf("=");if(i>0)q[kv.slice(0,i)]=decodeURIComponent(kv.slice(i+1));});
    if(!/^\d{5}$/.test(q.plz||"")||!document.querySelector('#aspect button[data-v="'+String(q.aspect).replace(/[^\w-]/g,"")+'"]'))return false;
    var num=function(k){var v=parseFloat(q[k]);return isFinite(v)?v:null;};
    $("plz").value=q.plz;state.aspect=q.aspect;
    Array.prototype.forEach.call(document.querySelectorAll("#aspect button"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v")===q.aspect));});
    [["pv","kwp"],["tilt","tilt"],["cons","cons"],["ev","ev"],["hp","hp"],["price","price"],["feed","feed"],["life","life"],["bprice","bprice"],["bat","bat"]].forEach(function(m){var v=num(m[1]);if(v!==null&&$(m[0]))FELDER.set(m[0],v);});
    if(num("bat")!==null)batAuto=false;
    [["evtime","evTime","evt"],["eeg","eeg","eeg"]].forEach(function(m){var v=q[m[2]];if(!v)return;var hit=false;
      Array.prototype.forEach.call(document.querySelectorAll("#"+m[0]+" button"),function(b){var on=b.getAttribute("data-v")===v;if(on)hit=true;b.setAttribute("aria-pressed",String(on));});
      if(hit)state[m[1]]=v;});
    $("assume-sum").textContent=FELDER.assumeText(V("price"),V("feed"),V("life"));$("h-eeg").textContent=FELDER.EEG_HINT[state.eeg];
    return true;
  }
  var fromLink=applyQ(location.hash.slice(1));
  // Werte aus der Adresse nehmen, bevor Umami die Seite zählt (Umami lädt danach, mit defer)
  if(fromLink){try{history.replaceState(null,"",location.pathname+location.search);}catch(e){}}
  // Sonst die letzten eigenen Eingaben aus dem Browser; still nachgerechnet, nicht als rechner-ergebnis gezählt
  var restored=!fromLink&&applyQ(storeGet());
  // Beim Laden fehlen die Pflichtangaben, render() zeigt nur den Leerzustand und rechnet nichts.
  // Hat der Browser Eingaben wiederhergestellt oder kommt jemand über einen gespeicherten Link, rechnet es gleich mit diesen.
  quiet=restored;render();quiet=false;
  if(fromLink){track("rechner-link-auf");setTimeout(function(){$("ergebnis").scrollIntoView({block:"start"});},0);}

  // ---------- Hausgrafik im Seitenkopf ----------
  (function(){
    var fig=$("scene");if(!fig)return;
    // Beispielhaus = Startwerte des Rechners plus Heizungs-Wärmepumpe (SCENE_HP kWh im Jahr, gleich in scripts/prerender.js)
    // Werte des Beispielhauses stehen am Knopf #beispiel (PLZ, Süd, kWp, Haushaltsstrom), der Rest sind die Startwerte der Regler
    var SCENE_HP=3500,ex=$("beispiel").dataset,p0=read(),IDX={jul:6,nov:10},data;
    p0.region=ex.plz[0];p0.roofs=[{kwp:+ex.pv,tilt:V("tilt"),aspect:+ex.aspect}];p0.cons=+ex.cons;p0.hp=SCENE_HP;p0.bat=+$("bat").getAttribute("value");
    // Mit den Startwerten kommen die Zahlen vorgerechnet aus build.py (SCENE0), sonst rechnet die Seite selbst
    if(typeof SCENE0!=="undefined"&&SCENE0.key===JSON.stringify(p0)+"|"+ex.plz)data=SCENE0.data;
    else{
      var pr=profiles(p0),days=daySeries(pr.gen,pr.load,p0.bat,pr.fc,undefined),sum=function(a){var s=0;for(var i=0;i<24;i++)s+=a[i];return s;};
      var MD=[31,28,31,30,31,30,31,31,30,31,30,31],hpDay=function(m){var h0=0,s=0;for(var i=0;i<m;i++)h0+=MD[i]*24;for(var j=h0;j<h0+MD[m]*24;j++)s+=pr.load.steady[j];return s/MD[m];};
      data={};Object.keys(IDX).forEach(function(k){var m=days[IDX[k]];data[k]={gen:sum(m.gen),load:sum(m.load),imp:sum(m.imp),direct:sum(m.direct),charge:sum(m.charge),dis:sum(m.discharge),exp:sum(m.exp),hp:hpDay(IDX[k])};});
    }
    // Leitungen über den Fotos: Stärke folgt den kWh am Tag, fast leere Wege verschwinden; Punkte laufen per CSS (sk-flow)
    var flows=["direct","charge","dis","imp","exp","hp"];
    var width=function(v){return v<0.2?0:Math.min(30,4+v*1.1);};
    var onScreen=true;
    if("IntersectionObserver" in window)try{new IntersectionObserver(function(es){onScreen=es[0].isIntersecting;fig.classList.toggle("off",!onScreen);}).observe(fig);}catch(e){}
    // November-Foto erst laden, wenn die Grafik startet (spart beim ersten Laden rund 30 KB)
    function loadNov(){var im=fig.querySelector(".ph-nov");if(im&&im.getAttribute("data-srcset")){im.srcset=im.getAttribute("data-srcset");im.removeAttribute("data-srcset");}}
    function show(season){
      if(season==="nov")loadNov();
      var v=data[season];fig.setAttribute("data-season",season);
      flows.forEach(function(k){var w=width(v[k]),g=$("f-"+k);if(g)g.style.strokeWidth=w.toFixed(1)+"px";
        Array.prototype.forEach.call(fig.querySelectorAll(".f-"+k),function(el){el.classList.toggle("flow-off",!w);});});
      $("sc-gen").textContent=nf1.format(v.gen);$("sc-load").textContent=nf1.format(v.load);$("sc-imp").textContent=nf1.format(v.imp);$("sc-exp").textContent=nf1.format(v.exp);
      $("sc-share").textContent=Math.round(100*(v.load-v.imp)/v.load)+" %";
      // Symbole im Bild: Dach, Netz (Pfeil ↓ = Bezug, ↑ = Einspeisung, je nachdem was überwiegt), Wärmepumpe, Haus, Speicher
      var bez=v.imp>=v.exp,net=$("sc-c-net").parentNode;
      $("sc-c-gen").textContent=nf1.format(v.gen);$("sc-c-load").textContent=nf1.format(v.load);$("sc-c-dis").textContent=nf1.format(v.dis);$("sc-hp").textContent=nf1.format(v.hp);
      $("sc-c-net").textContent=nf1.format(bez?v.imp:v.exp);$("sc-c-dir").textContent=bez?"↓":"↑";net.title=bez?"Aus dem Netz":"Ins Netz";
      Array.prototype.forEach.call(document.querySelectorAll("#season button"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v")===season));});
    }
    $("sc-note").textContent="kWh pro Tag. Beispiel: "+nf1.format(p0.roofs.reduce(function(s,r){return s+r.kwp;},0))+" kWp Süd, "+p0.roofs[0].tilt+"°, "+nf0.format(p0.cons)+" kWh Haushalt und "+nf0.format(p0.hp)+" kWh Wärmepumpe im Jahr, "+p0.bat+" kWh Speicher, "+REGIONS[p0.region].n.split(",")[0]+".";
    var touched=false;
    Array.prototype.forEach.call(document.querySelectorAll("#season button"),function(b){b.addEventListener("click",function(){touched=true;show(b.getAttribute("data-v"));});});
    // Startbild Juli; einmal nach dem Laden wechselt die Szene in den November, die Kernaussage der Seite
    fig.classList.add("no-trans");show("jul");void fig.offsetWidth;fig.classList.remove("no-trans");
    if(REDUCE){show("nov");return;}
    // Einblenden und Wechsel in den November erst, wenn die Grafik im Bild ist (auf dem Handy liegt sie unter dem Text)
    function start(){fig.classList.remove("wait");loadNov();setTimeout(function(){if(!touched)show("nov");},1600);}
    if("IntersectionObserver" in window){
      try{
        fig.classList.add("wait");
        var sio=new IntersectionObserver(function(es){if(es[0].isIntersecting){sio.disconnect();start();}},{threshold:0.5});
        sio.observe(fig);
      }catch(e){start();}
    }else start();
  })();

  // Bereiche weiter unten einmal einblenden
  try{
    if("IntersectionObserver" in window){
      document.documentElement.classList.add("js");
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -80px 0px"});
      Array.prototype.forEach.call(document.querySelectorAll(".reveal"),function(el){io.observe(el);});
    }
  }catch(e){}
})();

/* Pro-Box: Preis und Kauf nach Datum (Werte kommen beim Bauen aus src/pro-config.js) */
(function(){
  var b=document.getElementById("pricebox");if(!b)return;
  var today=new Date().toISOString().slice(0,10),pub=b.getAttribute("data-public"),intro=b.getAttribute("data-intro");
  if(intro&&today>intro){document.getElementById("pro-price").innerHTML=b.getAttribute("data-regular")+" € <small>einmalig</small>";document.getElementById("pro-intro").hidden=true;[].forEach.call(document.querySelectorAll(".js-price"),function(el){el.textContent=b.getAttribute("data-regular")+" €";});}
  if(pub&&today>=pub){document.getElementById("pro-buy").hidden=false;document.getElementById("pro-tag").textContent="Speicherklar Pro";}
})();

// Aufklapper (Annahmen, Vergleich, seit 21.12.2026): einmal je Seitenaufruf zählen, mit was
[].forEach.call(document.querySelectorAll("details.acc[data-was]"), function (d) {
  var done = false;
  d.addEventListener("toggle", function () { if (d.open && !done) { done = true; try { if (window.umami) window.umami.track("aufklappen", { was: d.getAttribute("data-was") }); } catch (e) {} } });
});
