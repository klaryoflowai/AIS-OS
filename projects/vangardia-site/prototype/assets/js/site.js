/* Vangardia — prototip intern. Nu trimite date nicăieri. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Note interne on/off (memorat local) */
  var KEY = "vg-notes";
  function setNotes(on) {
    document.body.classList.toggle("notes-off", !on);
    $$("[data-notes-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.textContent = on ? "Note interne: afișate" : "Note interne: ascunse";
    });
    try { localStorage.setItem(KEY, on ? "1" : "0"); } catch (e) {}
  }
  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) {}
  var q = new URLSearchParams(location.search);
  if (q.get("note") === "0") stored = "0";
  if (q.get("note") === "1") stored = "1";
  setNotes(stored !== "0");
  $$("[data-notes-toggle]").forEach(function (b) {
    b.addEventListener("click", function () { setNotes(document.body.classList.contains("notes-off")); });
  });

  /* Meniu mobil */
  var burger = $(".burger"), mnav = $("#mnav");
  if (burger && mnav) {
    burger.addEventListener("click", function () {
      var open = !mnav.classList.contains("open");
      mnav.classList.toggle("open", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && mnav.classList.contains("open")) { burger.click(); burger.focus(); }
    });
  }

  /* Certificare: două intrări */
  var tabs = $$("[data-cert-tab]");
  if (tabs.length) {
    var select = function (id, focus) {
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-cert-tab") === id;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        if (on && focus) t.focus();
      });
      $$("[data-cert-panel]").forEach(function (p) { p.hidden = p.getAttribute("data-cert-panel") !== id; });
      $$("[data-cert-cta]").forEach(function (a) {
        a.href = "contact.html?intentie=certificare&situatie=" + id + "&din=certificare";
      });
    };
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t.getAttribute("data-cert-tab")); });
      t.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
          e.preventDefault();
          var n = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
          select(n.getAttribute("data-cert-tab"), true);
        }
      });
    });
    var start = q.get("situatie") === "existent" ? "existent" : "prima";
    select(start);
  }

  /* Formular de contact */
  var form = $("#cerere");
  if (!form) return;

  var ORIGINS = { acasa: "Acasă", "ce-facem": "Ce facem", domenii: "Domenii", certificare: "Certificare", despre: "Despre" };
  var SUBJECTS = {
    postrecoltare: "Reducerea pierderilor după recoltare",
    procesare: "Extinderea capacității de procesare",
    "apa-energie": "Costul apei și al energiei",
    subproduse: "Valorificarea subproduselor"
  };
  var INTENTS = {
    proiect: {
      label: "Un proiect de investiție",
      ph: "Ex.: Avem 40 ha de livadă și vindem din câmp. Vrem să vedem dacă merită frig și sortare.",
      next: function (c) { return [
        "Citim cererea și verificăm dacă te putem ajuta.",
        "Te contactăm " + c + " pentru o discuție scurtă despre afacere și investiția pe care o iei în calcul.",
        "Dacă are sens, îți propunem un diagnostic: rezultatul, livrabilele și onorariul le stabilim împreună, înainte de start."
      ]; }
    },
    certificare: {
      label: "Pregătire pentru certificare",
      ph: "Ex.: Un lanț de magazine ne cere IFS Food. Nu știm de unde să începem.",
      next: function (c) { return [
        "Citim ce produci și ce cere cumpărătorul.",
        "Te contactăm " + c + " pentru câteva întrebări de clarificare.",
        "Îți propunem evaluarea inițială: ce verificăm, ce primești și costul, stabilite înainte de start. Auditul și decizia de certificare rămân la organismul de certificare."
      ]; }
    },
    colaborare: {
      label: "Colaborare sau parteneriat",
      ph: "Ex.: Suntem furnizor de echipamente frigorifice și vrem să discutăm o colaborare.",
      next: function (c) { return [
        "Citim propunerea ta.",
        "Te contactăm " + c + " dacă vedem o potrivire cu proiectele la care lucrăm.",
        "Stabilim împreună rolurile și pașii următori."
      ]; }
    },
    altceva: {
      label: "Altă întrebare",
      ph: "Spune-ne pe scurt cu ce te putem ajuta.",
      next: function (c) { return ["Citim mesajul.", "Îți răspundem " + c + "."]; }
    }
  };

  var intentInputs = $$("input[name=intentie]", form);
  var certbox = $("#certbox");
  var msg = $("#mesaj");
  function currentIntent() { var c = intentInputs.filter(function (i) { return i.checked; })[0]; return c ? c.value : "proiect"; }
  function applyIntent() {
    var it = currentIntent();
    certbox.hidden = it !== "certificare";
    msg.placeholder = INTENTS[it].ph;
    $("#mesaj-lbl").textContent = it === "colaborare" ? "Ce propui?" : "Ce vrei să rezolvi?";
  }
  intentInputs.forEach(function (i) { i.addEventListener("change", applyIntent); });

  // preselectare din URL
  var pre = q.get("intentie");
  if (pre && INTENTS[pre]) intentInputs.forEach(function (i) { i.checked = i.value === pre; });
  var sit = q.get("situatie");
  if (sit) $$("input[name=situatie]", form).forEach(function (i) { i.checked = i.value === sit; });
  var origin = q.get("din"), subj = q.get("subiect");
  var ob = $("#origin");
  if (origin && ORIGINS[origin]) {
    ob.innerHTML = "Ai venit din pagina <b>" + ORIGINS[origin] + "</b>" + (subj && SUBJECTS[subj] ? " · subiect: <b>" + SUBJECTS[subj] + "</b>" : "") + ". Am preselectat tipul cererii; îl poți schimba.";
    ob.classList.add("show");
  }
  $("#f-origine").value = (origin || "") + (subj ? "/" + subj : "");
  applyIntent();

  // canal de răspuns
  var chInputs = $$("input[name=canal]", form), chVal = $("#canal-val"), chLbl = $("#canal-lbl");
  function applyChannel() {
    var c = chInputs.filter(function (i) { return i.checked; })[0].value;
    if (c === "email") { chVal.type = "email"; chVal.autocomplete = "email"; chVal.placeholder = "nume@firma.md"; chLbl.textContent = "Adresa de e-mail"; }
    else { chVal.type = "tel"; chVal.autocomplete = "tel"; chVal.placeholder = "+373 6X XXX XXX"; chLbl.textContent = c === "whatsapp" ? "Număr WhatsApp sau Viber" : "Număr de telefon"; }
  }
  chInputs.forEach(function (i) { i.addEventListener("change", applyChannel); });
  applyChannel();

  // standard: schimbă eticheta pentru „am deja certificat”
  function applySituation() {
    var s = $$("input[name=situatie]", form).filter(function (i) { return i.checked; })[0];
    var ex = s && s.value === "existent";
    $("#std-lbl").firstChild.textContent = ex ? "Ce standard ai acum " : "Ce standard ți se cere ";
    $("#termen-lbl").firstChild.textContent = ex ? "Când este următorul audit " : "Până când ai nevoie de certificat ";
  }
  $$("input[name=situatie]", form).forEach(function (i) { i.addEventListener("change", applySituation); });
  applySituation();

  // validare
  var rules = [
    { id: "nume", test: function (v) { return v.trim().length > 1; }, m: "Scrie-ne numele tău." },
    { id: "firma", test: function (v) { return v.trim().length > 1; }, m: "Scrie numele firmei sau al fermei." },
    { id: "canal-val", test: function (v) {
        if (chVal.type === "email") return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim());
        return v.replace(/[^\d]/g, "").length >= 8;
      }, m: function () { return chVal.type === "email" ? "Verifică adresa de e-mail (ex.: nume@firma.md)." : "Verifică numărul de telefon (cel puțin 8 cifre)."; } },
    { id: "mesaj", test: function (v) { return v.trim().length >= 10; }, m: "Spune-ne în câteva cuvinte ce vrei să rezolvi." },
    { id: "acord", test: function () { return $("#acord").checked; }, m: "Avem nevoie de acordul tău ca să te putem contacta." }
  ];
  function validate(focus) {
    var bad = [];
    rules.forEach(function (r) {
      var el = $("#" + r.id), f = el.closest(".field");
      var ok = r.test(el.value);
      f.classList.toggle("invalid", !ok);
      el.setAttribute("aria-invalid", ok ? "false" : "true");
      var m = typeof r.m === "function" ? r.m() : r.m;
      f.querySelector(".err").textContent = m;
      if (!ok) bad.push({ id: r.id, m: m });
    });
    var sum = $("#errsum");
    if (bad.length) {
      sum.innerHTML = "<b>Mai avem nevoie de " + (bad.length === 1 ? "o completare" : bad.length + " completări") + ":</b><ul>" +
        bad.map(function (b) { return '<li><a href="#' + b.id + '">' + b.m + "</a></li>"; }).join("") + "</ul>";
      sum.classList.add("show");
      if (focus) sum.focus();
    } else sum.classList.remove("show");
    return !bad.length;
  }
  $$("input,textarea,select", form).forEach(function (el) {
    el.addEventListener("input", function () {
      var f = el.closest(".field"); if (f && f.classList.contains("invalid")) validate();
    });
  });

  // simulare (doar prototip)
  var sim = q.get("sim") === "eroare" ? "eroare" : "succes";
  function setSim(v) {
    sim = v;
    $$("[data-sim]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-sim") === v ? "true" : "false"); });
  }
  $$("[data-sim]").forEach(function (b) { b.addEventListener("click", function () { setSim(b.getAttribute("data-sim")); }); });
  setSim(sim);
  var fill = $("[data-fill]");
  if (fill) fill.addEventListener("click", function () {
    var it = currentIntent();
    $("#nume").value = "Andrei Exemplu";
    $("#firma").value = it === "certificare" ? "Conserve Exemplu SRL (fictiv)" : "Livada Exemplu SRL (fictiv)";
    chInputs.forEach(function (i) { i.checked = i.value === "telefon"; }); applyChannel();
    chVal.value = "+373 60 000 000";
    msg.value = it === "certificare"
      ? "Un lanț de magazine din România ne cere un standard de siguranță alimentară pentru conserve de legume. Vrem să știm ce trebuie pregătit."
      : "Avem 40 ha de măr și vindem din câmp. Vrem să vedem dacă merită un depozit frigorific și o linie de sortare.";
    if (it === "certificare") {
      $("#produs").value = "Conserve de legume și zacuscă";
      $("#piata").value = "Lanț de retail din România";
      $("#standard").value = "nu-stiu";
      $("#termen").value = "6-12";
    }
    $("#acord").checked = true;
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    $("#alert-err").classList.remove("show");
    if (!validate(true)) return;
    var btn = $("#send");
    btn.setAttribute("aria-busy", "true"); btn.disabled = true; btn.textContent = "Se trimite…";
    setTimeout(function () {
      btn.removeAttribute("aria-busy"); btn.disabled = false; btn.textContent = "Trimite cererea";
      if (sim === "eroare") {
        var a = $("#alert-err"); a.classList.add("show"); a.focus();
        return;
      }
      var it = currentIntent();
      var ch = chInputs.filter(function (i) { return i.checked; })[0].value;
      var chTxt = ch === "email" ? "pe e-mail" : ch === "whatsapp" ? "pe WhatsApp/Viber" : "la telefon";
      var rows = [["Tip cerere", INTENTS[it].label], ["Nume", $("#nume").value], ["Firmă", $("#firma").value], ["Răspuns", chTxt.replace(/^(pe|la) /, "") + ": " + chVal.value]];
      if (it === "certificare") {
        var s = $$("input[name=situatie]", form).filter(function (i) { return i.checked; })[0];
        rows.push(["Situație", s && s.value === "existent" ? "Are deja un certificat" : "Prima certificare"]);
        if ($("#produs").value) rows.push(["Produce", $("#produs").value]);
        if ($("#piata").value) rows.push(["Cumpărător/piață", $("#piata").value]);
        rows.push(["Standard", $("#standard").selectedOptions[0].text]);
        rows.push(["Termen", $("#termen").selectedOptions[0].text]);
      }
      $("#recap").innerHTML = "<dl>" + rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1].replace(/</g, "&lt;") + "</dd>"; }).join("") + "</dl>";
      $("#next").innerHTML = INTENTS[it].next(chTxt).map(function (t) { return "<li>" + t + "</li>"; }).join("");
      form.hidden = true;
      var ok = $("#success"); ok.classList.add("show"); ok.focus();
      window.scrollTo({ top: ok.getBoundingClientRect().top + window.scrollY - 110 });
    }, 900);
  });
  var retry = $("#retry");
  if (retry) retry.addEventListener("click", function () { setSim("succes"); form.requestSubmit(); });
  var again = $("#again");
  if (again) again.addEventListener("click", function () { location.reload(); });
})();
