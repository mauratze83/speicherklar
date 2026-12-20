/* Bewertung für Rechner und kostenlose Ampel (seit 09.12.2026). Eingebunden von build.py in index.html und pro/index.html.
   Platzhalter im HTML: <div class="bwf" data-art="rechner" hidden></div> bzw. data-art="ampel".
   BEWERTEN.show(art, an) blendet das Formular ein oder aus. Erst nur Sterne; nach dem ersten Stern klappen Text (freiwillig),
   Name und Einwilligung auf. Ohne Text zählt der Worker nur die Sterne (nie öffentlich), mit Text wartet die Bewertung
   auf Manuels Freigabe (/freigabe/). Spam-Schutz: verstecktes Feld "hp" und Zeit seit dem Einblenden "ms" (Worker prüft).
   Wer abgeschickt hat, sieht das Formular dieser Art nicht mehr (Local Storage "speicherklar-bewertet-<art>").
   Umami: "bewertung" mit art, sterne, text (ja/nein). Worker-Adresse: BW_API (build.py, aus pro-config.js). */
var BEWERTEN = (function () {
  var NAME = { rechner: ["der Rechner", "Rechner", "Nutzer des Rechners", "Was hat dir der Rechner gezeigt? Was hat gefehlt?"],
    ampel: ["die Ampel", "Kostenlose Ampel", "Nutzer der kostenlosen Ampel", "Hat dir die Ampel bei deinem Angebot geholfen? Was hat gefehlt?"] };
  var MIN = 20, MAX = 1000, done = {};
  var mem = function (art, v) { try { if (v) localStorage.setItem("speicherklar-bewertet-" + art, v); return localStorage.getItem("speicherklar-bewertet-" + art); } catch (e) { return null; } };
  var track = function (d) { try { if (window.umami) window.umami.track("bewertung", d); } catch (e) {} };
  function build(el) {
    var art = el.getAttribute("data-art"), N = NAME[art], id = "bwf-" + art;
    el.innerHTML = '<form class="bw-form bw-frei" novalidate>' +
      '<h2 id="' + id + '-h">War ' + N[0] + ' hilfreich?</h2>' +
      '<p class="sub">Ich lese jede Bewertung selbst und veröffentliche sie mit dem Hinweis „' + N[1] + '“, auch wenn sie kritisch ist.</p>' +
      '<div class="bw-pick" role="radiogroup" aria-labelledby="' + id + '-h">' + [1, 2, 3, 4, 5].map(function (v) {
        return '<button type="button" role="radio" aria-checked="false" data-v="' + v + '" aria-label="' + v + (v === 1 ? " Stern" : " Sterne") + '">★</button>'; }).join("") + "</div>" +
      '<div class="bw-more" hidden>' +
      '<div class="field"><label for="' + id + '-t">Ein paar Sätze dazu <small>(freiwillig)</small></label>' +
      '<textarea class="in" id="' + id + '-t" rows="4" maxlength="' + MAX + '" placeholder="' + N[3] + '"></textarea>' +
      '<span class="hint">Mit Text kann ich deine Bewertung veröffentlichen, 20 bis 1.000 Zeichen, ohne Links und Mailadressen. Nur Sterne helfen mir auch, die bleiben bei mir.</span></div>' +
      '<div class="bw-pub" hidden><div class="field"><label for="' + id + '-n">Name, wie er unter der Bewertung stehen soll <small>(freiwillig)</small></label>' +
      '<input class="in" type="text" id="' + id + '-n" maxlength="40" autocomplete="off" placeholder="z. B. Petra aus Krefeld">' +
      '<span class="hint">Leer lassen, dann steht dort „' + N[2] + '“.</span></div>' +
      '<label class="bw-ok"><input type="checkbox"> <span>Ich bin einverstanden, dass meine Bewertung mit Sternen, Text, Name und Datum auf www.speicherklar.de veröffentlicht wird. Mehr dazu in der <a href="' + (location.pathname.indexOf("/pro/") >= 0 ? "../" : "") + 'datenschutz.html#bewertungen">Datenschutzerklärung</a>.</span></label></div>' +
      '<div class="bw-hp" aria-hidden="true"><label>Bitte leer lassen <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>' +
      '<p class="wait-msg" role="status" aria-live="polite"></p>' +
      '<button class="btn btn-on" type="submit">Abschicken</button></div></form>';
    var f = el.querySelector("form"), btns = f.querySelectorAll(".bw-pick button"), more = f.querySelector(".bw-more"), pub = f.querySelector(".bw-pub"),
      ta = f.querySelector("textarea"), nm = f.querySelector("input[type=text]"), ok = f.querySelector(".bw-ok input"), hp = f.querySelector(".bw-hp input"),
      msg = f.querySelector(".wait-msg"), sub = f.querySelector("button[type=submit]"), stars = 0;
    el._t0 = Date.now();
    function paint(n) { Array.prototype.forEach.call(btns, function (b) { var v = +b.getAttribute("data-v"); b.classList.toggle("on", v <= n); b.setAttribute("aria-checked", String(v === stars)); }); }
    function pick(v) { stars = v; paint(v); more.hidden = false; }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("click", function () { pick(+b.getAttribute("data-v")); });
      b.addEventListener("mouseenter", function () { paint(+b.getAttribute("data-v")); });
      b.addEventListener("mouseleave", function () { paint(stars); });
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -1 : 0; if (!d) return;
        e.preventDefault(); pick(Math.max(1, Math.min(5, (stars || 0) + d))); btns[stars - 1].focus();
      });
    });
    ta.addEventListener("input", function () { pub.hidden = !ta.value.trim(); });
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var text = ta.value.trim(), name = text ? nm.value.trim() : "";
      var err = !stars ? "Bitte wähl 1 bis 5 Sterne." : text && text.length < MIN ? "Bitte schreib mindestens 20 Zeichen oder lass das Feld leer." : /https?:|www\.|@/i.test(text + " " + name) ? "Bitte ohne Links und Mailadressen." : text && !ok.checked ? "Bitte bestätige, dass ich die Bewertung veröffentlichen darf." : "";
      if (err) { msg.className = "wait-msg err"; msg.textContent = err; return; }
      sub.disabled = true; sub.textContent = "Wird gesendet…";
      fetch(BW_API + "/review", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ art: art, stars: stars, text: text, name: name, ok: !!text, hp: hp.value, ms: Date.now() - el._t0 }) })
        .then(function (r) { return r.json(); }).then(function (j) {
          sub.disabled = false; sub.textContent = "Abschicken";
          if (!j.ok) { msg.className = "wait-msg err"; msg.textContent = j.error || "Das hat gerade nicht geklappt. Bitte versuch es gleich noch einmal."; return; }
          track({ art: art, sterne: String(stars), text: text ? "ja" : "nein" });
          mem(art, new Date().toISOString().slice(0, 10)); done[art] = true;
          el.innerHTML = '<div class="bw-form bw-frei bw-danke" role="status"><h2>Danke!</h2><p class="sub">' + (text
            ? "Ich lese deine Bewertung und gebe sie dann frei. Sie erscheint auf der Seite von Speicherklar Pro, sobald dort mindestens drei Bewertungen stehen."
            : "Deine Sterne sind angekommen. Sie helfen mir zu sehen, was ich besser machen kann.") + "</p></div>";
        }, function () { sub.disabled = false; sub.textContent = "Abschicken"; msg.className = "wait-msg err"; msg.textContent = "Keine Verbindung. Bitte versuch es gleich noch einmal."; });
    });
  }
  function show(art, on) {
    var el = document.querySelector('.bwf[data-art="' + art + '"]');
    if (!el || typeof BW_API === "undefined" || !BW_API) return;
    if (on && (mem(art) && !done[art])) on = false;
    if (on && !el.firstChild) build(el);
    el.hidden = !on;
  }
  return { show: show };
})();
