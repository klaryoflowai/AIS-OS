#!/usr/bin/env python3
"""Generează prototipul Vangardia (pagini statice RO) în ../prototype.

Rulare: python3 src/build.py
Fiecare pagină are URL propriu. Header, footer și bara de draft sunt comune.
Structura pentru EN: SLUGS mai jos mapează fiecare pagină RO la slugul EN viitor.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "prototype"
LOGO = (ROOT / "src" / "logo.svg").read_text().strip()

# pagina -> (fișier prototip, titlu meniu, slug RO în producție, slug EN viitor)
SLUGS = {
    "acasa": ("index.html", "Acasă", "/", "/en/"),
    "ce-facem": ("ce-facem.html", "Ce facem", "/ce-facem/", "/en/what-we-do/"),
    "domenii": ("domenii.html", "Domenii", "/domenii/", "/en/sectors/"),
    "certificare": ("certificare.html", "Certificare", "/certificare/", "/en/certification/"),
    "despre": ("despre.html", "Despre", "/despre/", "/en/about/"),
    "contact": ("contact.html", "Contact", "/contact/", "/en/contact/"),
}

PHONE = "+373 69 15 22 98"
EMAIL = "contact@vangardia.md"
ADDRESS = "str. Columna 104, et. 3, MD-2012, Chișinău, Republica Moldova"

ICONS = {
    "expert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
    "lab": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/></svg>',
    "transfer": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h13l-3-3M20 17H7l3 3"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
}


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} · Vangardia (prototip intern)</title>
<meta name="description" content="{desc}">
<!-- Producție: canonical + hreflang ro/en după aprobarea EN. Prototipul nu se indexează. -->
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/501ae34e1c328bdb.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
</head>
"""


def draftbar():
    return """<div class="draftbar" role="region" aria-label="Informații prototip">
  <div class="wrap">
    <span><span class="dot" aria-hidden="true"></span><b>Prototip intern pentru review</b><span class="long"> · nu este site-ul public · formularul nu trimite date · imagini provizorii</span></span>
    <span class="tools"><button type="button" data-notes-toggle aria-pressed="true">Note interne: afișate</button><a class="tool" href="review.html">Pachet review</a></span>
  </div>
</div>
"""


def lang_switch():
    return '<div class="lang" aria-label="Limba"><b>RO</b><span aria-hidden="true">·</span><span aria-disabled="true" title="Versiunea EN: structura e pregătită, traducerea urmează după aprobarea RO">EN</span></div>'


def header(active):
    items = []
    for key in ["acasa", "ce-facem", "domenii", "certificare", "despre", "contact"]:
        f, label, _, _ = SLUGS[key]
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{f}"{cur}>{label}</a></li>')
    nav = "".join(items)
    cta_href = f"contact.html?intentie=proiect&amp;din={active}" if active not in ("contact",) else "#cerere"
    return f"""<a class="skip" href="#main">Sari la conținut</a>
{draftbar()}<header class="hdr">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Vangardia, pagina principală">{LOGO}</a>
    <nav class="nav" aria-label="Meniu principal"><ul>{nav}</ul></nav>
    {lang_switch()}
    <a class="btn primary small" href="{cta_href}">Discută un proiect</a>
    <button class="burger" type="button" aria-label="Deschide meniul" aria-expanded="false" aria-controls="mnav"><span></span></button>
  </div>
</header>
<nav class="mnav" id="mnav" aria-label="Meniu mobil"><ul>{nav}</ul>
  <a class="btn primary" href="{cta_href}">Discută un proiect</a>
  {lang_switch()}
</nav>
"""


def footer(extra_js=""):
    links = "".join(f'<li><a href="{SLUGS[k][0]}">{SLUGS[k][1]}</a></li>' for k in ["ce-facem", "domenii", "certificare", "despre", "contact"])
    return f"""<footer class="ftr">
  <div class="wrap">
    <div class="grid">
      <div><a class="logo" href="index.html" aria-label="Vangardia, pagina principală">{LOGO}</a>
        <p style="margin-top:16px;max-width:34ch">Partener de dezvoltare pentru ferme și companii agroalimentare din Republica Moldova.</p></div>
      <div><h4>Pagini</h4><ul>{links}</ul></div>
      <div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:+37369152298">{PHONE}</a></li><li>{ADDRESS}</li></ul></div>
      <div><h4>Legal</h4><ul><li><span class="dis" title="Pagina existentă se păstrează la migrare">Politica de confidențialitate</span></li><li><span class="dis">Termeni și condiții</span></li><li><span class="dis">Setări cookie-uri</span></li></ul></div>
    </div>
    <div class="base"><span>© 2026 Vangardia · MANAGEMENTEXPERT CONSULTING SRL</span><span>Prototip intern · imaginile sunt ilustrative</span></div>
  </div>
</footer>
<script src="assets/js/site.js"></script>{extra_js}
</body>
</html>
"""


def page(key, title, desc, body, extra_js=""):
    html = head(title, desc) + f'<body data-page="{key}">\n' + header(key) + f'<main id="main">\n{body}\n</main>\n' + footer(extra_js)
    (OUT / SLUGS[key][0]).write_text(html, encoding="utf-8")


def ctaband(title, text, href, label, second=None):
    sec = f'<a class="btn ghost-light" href="{second[0]}">{second[1]}</a>' if second else ""
    return f"""<section class="section tight"><div class="wrap"><div class="ctaband">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btns"><a class="btn light" href="{href}">{label}</a>{sec}</div>
</div></div></section>"""


# ---------------------------------------------------------------- ACASĂ
home = f"""
<section class="hero" aria-labelledby="h-hero">
  <img src="assets/img/hero.webp" alt="Câmpuri agricole și o unitate de procesare, la apus" fetchpriority="high" width="1672" height="941">
  <span class="imgtag">Imagine ilustrativă</span>
  <div class="wrap">
    <p class="eyebrow light">Partener de dezvoltare agroalimentară · Republica Moldova</p>
    <h1 id="h-hero">Creșterea începe cu proiectul potrivit</h1>
    <p class="lead">Dezvoltăm proiecte pentru afaceri agroalimentare existente: de la investiție și finanțare la coordonarea implementării.</p>
    <div class="btns">
      <a class="btn primary" href="contact.html?intentie=proiect&amp;din=acasa">Discută un proiect</a>
      <a class="btn ghost-light" href="certificare.html">Pregătire pentru certificare</a>
    </div>
    <div class="inote">Hero provizoriu: fotografia actuală a site-ului (complex cu silozuri, probabil generată). Cerința D1: o fotografie reală, câmp larg, oameni la lucru, relief colinar, cu licență verificată.</div>
  </div>
</section>

<section class="section" aria-labelledby="h-unde">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">Unde lucrăm</p><h2 id="h-unde">Patru verigi în care<br>investiția potrivită contează</h2></div>
      <p class="muted">Pornim de la ce produci azi. Alege zona care te privește și vezi ce probleme rezolvăm acolo.</p>
    </div>
    <div class="bento">
      <a class="tile t1" href="domenii.html#postrecoltare"><img src="assets/img/chain-piata.webp" alt="Lăzi cu fructe și legume încărcate într-un camion" loading="lazy">
        <div class="t"><h3>Horticultură și postrecoltare</h3><p>Frig, sortare, ambalare și acces la piață.</p><span class="go">Vezi problemele →</span></div></a>
      <a class="tile t2" href="domenii.html#procesare"><img src="assets/img/chain-procesare.webp" alt="Linie de sortare și procesare" loading="lazy">
        <div class="t"><h3>Procesare</h3><p>Capacitate nouă, linii moderne, valoare adăugată.</p><span class="go">Vezi problemele →</span></div></a>
      <a class="tile t3" href="domenii.html#zootehnie"><img src="assets/img/market.webp" alt="Hangar cu baloți de fân și tractoare" loading="lazy">
        <div class="t"><h3>Zootehnie</h3><p>Furaje, ferme, gunoi de grajd.</p><span class="go">Vezi →</span></div></a>
      <a class="tile t4" href="domenii.html#subproduse"><img src="assets/img/chain-energie.webp" alt="Instalație de biogaz" loading="lazy">
        <div class="t"><h3>Biogaz și subproduse</h3><p>Energie și nutrienți din ce azi costă.</p><span class="go">Vezi →</span></div></a>
    </div>
    <div class="inote">Zootehnie: nu există fotografie potrivită pe site-ul actual. Provizoriu, baloți de fân. Toate cele patru cadre sunt de înlocuit cu fotografii reale licențiate (D1).</div>
  </div>
</section>

<section class="section bg-tint" aria-labelledby="h-oferta">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">Ce facem</p><h2 id="h-oferta">De la problema afacerii<br>la un proiect implementat</h2></div>
      <p class="muted">Comparăm opțiunile, structurăm investiția, pregătim finanțarea potrivită și coordonăm implementarea în limita mandatului. După fiecare pas decizi tu dacă mergem mai departe.</p>
    </div>
    <div class="flowline" aria-hidden="true"></div>
    <ol class="steps4" style="list-style:none;padding:0;margin:0">
      <li class="step"><span class="n">01</span><h3>Diagnostic și decizie</h3><span class="get">Primești</span><p>Alternative comparate și un verdict: continuăm, amânăm sau oprim.</p></li>
      <li class="step"><span class="n">02</span><h3>Structurarea proiectului</h3><span class="get">Primești</span><p>Soluția tehnică, bugetul pe componente și riscurile.</p></li>
      <li class="step"><span class="n">03</span><h3>Pregătirea finanțării</h3><span class="get">Primești</span><p>Surse realiste, aportul propriu necesar și documentele.</p></li>
      <li class="step"><span class="n">04</span><h3>Coordonarea implementării</h3><span class="get">Primești</span><p>Plan, responsabilități și urmărirea rezultatelor.</p></li>
    </ol>
    <p style="margin-top:26px"><a class="arrow" href="ce-facem.html">Vezi tot parcursul și ce decizi la fiecare pas</a></p>
  </div>
</section>

<section class="section" aria-label="Două puncte de intrare">
  <div class="wrap duo">
    <div class="card green">
      <p class="eyebrow">Proiect de investiție</p>
      <h3>Ai o investiție în minte?</h3>
      <p>Depozit frigorific, linie de sortare, procesare, irigare sau biogaz. Începem cu un diagnostic și îți spunem deschis dacă merită și în ce variantă.</p>
      <div class="btns"><a class="btn primary" href="contact.html?intentie=proiect&amp;din=acasa">Discută un proiect</a><a class="btn outline" href="ce-facem.html">Cum lucrăm</a></div>
    </div>
    <div class="card dark">
      <p class="eyebrow light">Certificare</p>
      <h3>Cumpărătorul îți cere un standard?</h3>
      <p>Te ajutăm să înțelegi ce ți se cere și să pregătești documentele, procesele și echipa pentru audit. Auditul și decizia aparțin organismului de certificare.</p>
      <ul class="tags ondark"><li>ISO 22000</li><li>FSSC 22000</li><li>IFS Food</li><li>BRCGS</li><li>GMP+</li><li>EFISC-GTP</li></ul>
      <div class="btns"><a class="btn light" href="certificare.html">Vezi pregătirea pentru certificare</a></div>
    </div>
  </div>
</section>

<section class="section bg-sand" aria-labelledby="h-stmt">
  <div class="wrap statement">
    <h2 id="h-stmt">Nu pornim de la finanțare.<br><span>Pornim de la proiect.</span></h2>
    <div>
      <p class="lead">Comparăm investițiile după cost, risc și valoarea pentru afacere. Te ajutăm să alegi proiectul potrivit și pașii pentru realizarea lui.</p>
      <p class="muted">Un proiect bine pregătit are valoare și când nu există un apel de finanțare deschis.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="h-exp">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">Expertiză</p><h2 id="h-exp">Experți și cercetare aplicată,<br>când problema o cere</h2></div>
      <p class="muted">Unele probleme nu se rezolvă doar cu un echipament nou. Aducem specialiștii potriviți și testăm înainte să investești.</p>
    </div>
    <div class="tri">
      <div class="mini"><span class="ico">{ICONS['expert']}</span><h3>Experți tehnici</h3><p>Validează soluția și dimensionarea în domeniul lor.</p></div>
      <div class="mini"><span class="ico">{ICONS['lab']}</span><h3>Testare și cercetare aplicată</h3><p>Verificăm pe scară mică o soluție nouă înainte de investiția mare.</p></div>
      <div class="mini"><span class="ico">{ICONS['transfer']}</span><h3>Transfer tehnologic</h3><p>Adaptăm o soluție dovedită la realitatea afacerii tale.</p></div>
    </div>
    <p style="margin-top:22px"><a class="arrow" href="ce-facem.html#expertiza">Cum funcționează</a></p>
  </div>
</section>
""" + ctaband("Spune-ne ce vrei să rezolvi", "Nu trebuie să ai un proiect pregătit. Patru câmpuri, fără documente. Stabilim împreună primul pas.",
              "contact.html?intentie=proiect&amp;din=acasa", "Discută un proiect", ("certificare.html", "Pregătire pentru certificare"))

page("acasa", "Acasă", "Vangardia dezvoltă proiecte pentru afaceri agroalimentare existente: de la investiție și finanțare la coordonarea implementării.", home)

# ---------------------------------------------------------------- CE FACEM
def stage(n, title, intro, gets, decide, aside=""):
    li = "".join(f"<li>{g}</li>" for g in gets)
    a = f'<p class="aside">{aside}</p>' if aside else ""
    return f"""<article class="stage" id="etapa-{n}">
  <div class="num">0{n}</div>
  <div><h3>{title}</h3><p class="intro">{intro}</p></div>
  <div class="box get"><h4>Ce primești</h4><ul>{li}</ul></div>
  <div class="box decide"><h4>Ce decizi înainte să continui</h4><p>{decide}</p></div>
  {a}
</article>"""

cefacem = f"""
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Acasă</a> / Ce facem</div>
    <p class="eyebrow">Ce facem</p>
    <h1>De la problema afacerii la un proiect implementat</h1>
    <p class="lead">Lucrăm cu ferme și companii agroalimentare existente. Fiecare etapă se încheie cu un rezultat pe care îl poți folosi și cu o decizie a ta: continuăm, ajustăm sau ne oprim.</p>
    <nav class="chipnav" aria-label="Pe această pagină"><a href="#parcurs">Parcursul în 4 etape</a><a href="#fara-apel">Fără apel deschis</a><a href="#expertiza">Experți și cercetare</a><a href="#exemplu">Exemplu: livadă</a><a href="#start">Cum începem</a></nav>
  </div>
</section>

<section class="section" id="parcurs" aria-labelledby="h-parcurs">
  <div class="wrap">
    <h2 id="h-parcurs" class="sr-only">Parcursul în patru etape</h2>
    <div class="stages">
      {stage(1, "Diagnostic și decizie", "Înțelegem afacerea, problema și investiția pe care o iei în calcul. Comparăm opțiunile înainte să cheltui pe proiect.",
             ["Imaginea clară a problemei și a datelor care lipsesc", "Alternative comparate după cost, risc și valoare", "Verdict de investiție: continuăm, amânăm sau oprim"],
             "Dacă investiția merită dezvoltată și ce variantă alegi.")}
      {stage(2, "Structurarea proiectului", "Transformăm varianta aleasă într-un proiect fundamentat, pe care îl poți prezenta unei bănci sau unui partener.",
             ["Soluția tehnică și dimensionarea", "Bugetul pe componente", "Riscurile și cum le reducem", "Etapele și furnizorii de consultat"],
             "Bugetul și riscurile pe care ți le asumi.")}
      {stage(3, "Pregătirea finanțării", "Potrivim finanțarea la proiect, nu invers.",
             ["Surse realiste: fonduri proprii, credit, leasing, granturi sau capital", "Aportul propriu necesar", "Lista documentelor și dosarul pregătit"],
             "Combinația de finanțare și aportul propriu pe care îl angajezi.",
             "Decizia de finanțare aparține băncii, programului sau investitorului. Noi pregătim proiectul și dosarul.")}
      {stage(4, "Coordonarea implementării", "Ducem proiectul la capăt în limita mandatului agreat.",
             ["Plan de implementare și calendar", "Responsabilități clare pentru furnizori și specialiști", "Urmărirea bugetului și a rezultatelor"],
             "Mandatul nostru și indicatorii pe care îi urmărim împreună.")}
    </div>
    <div class="inote">Sursa: Todoist «Definește parcursul serviciilor» (4 etape, livrabil, decizie de continuare). Prețurile etapelor, condiția de restituire și termenele nu se publică; se discută după primul contact.</div>
  </div>
</section>

<section class="section tight bg-sand" id="fara-apel" aria-labelledby="h-fara">
  <div class="wrap statement">
    <h2 id="h-fara">Proiectul are valoare<br><span>și fără un apel deschis</span></h2>
    <p class="lead">Un proiect bine structurat te ajută să negociezi cu banca și cu furnizorii sau să investești din surse proprii. Când apare un program potrivit, nu pornești de la zero.</p>
  </div>
</section>

<section class="section" id="expertiza" aria-labelledby="h-exp">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow">Expertiză</p><h2 id="h-exp">Experți, cercetare aplicată<br>și transfer tehnologic</h2></div>
      <p class="muted">Când problema o cere, nu cumpărăm direct echipament. Verificăm întâi ce funcționează în condițiile tale.</p>
    </div>
    <ol class="flow">
      <li><b>Nevoia ta</b>Ce trebuie rezolvat și cum măsurăm reușita.</li>
      <li><b>Evaluarea soluțiilor</b>Ce opțiuni există și ce expertiză lipsește.</li>
      <li><b>Experți și cercetare</b>Conectăm specialiști și organizații relevante.</li>
      <li><b>Testare sau pilot</b>Verificăm pe scară mică, cu criterii clare.</li>
      <li><b>Decizia de adoptare</b>Integrăm soluția doar dacă testul o susține.</li>
    </ol>
    <p class="small muted" style="margin-top:16px">Rolurile, condițiile de testare și drepturile asupra soluțiilor se stabilesc pentru fiecare proiect, înainte de angajamente.</p>
    <div class="inote">Nu afirmăm statut de oficiu de transfer tehnologic, institut de cercetare sau parteneriate de cercetare până nu avem dovezi scrise.</div>
  </div>
</section>

<section class="section bg-tint" id="exemplu" aria-labelledby="h-ex">
  <div class="wrap">
    <span class="badge">Exemplu ilustrativ · nu este un caz real</span>
    <h2 id="h-ex" style="margin-top:14px">O livadă care vrea frig și sortare</h2>
    <p class="lead" style="max-width:60ch">Cum ar arăta parcursul pentru o livadă care azi vinde din câmp și pierde din preț.</p>
    <ol class="flow" style="margin-top:24px">
      <li><b>Piața și capacitatea</b>Cui vinzi, ce volume, ce pierzi azi. <a href="#etapa-1">Etapa 1</a></li>
      <li><b>Variante comparate</b>Vânzare din câmp, frig propriu sau prestat, sortare proprie sau nu. <a href="#etapa-1">Etapa 1</a></li>
      <li><b>Echipamente și buget</b>Dimensionare, ofertă de la furnizori, riscuri. <a href="#etapa-2">Etapa 2</a></li>
      <li><b>Finanțare</b>Aport propriu, credit, program disponibil. <a href="#etapa-3">Etapa 3</a></li>
      <li><b>Implementare</b>Calendar, furnizori, recepție și urmărire. <a href="#etapa-4">Etapa 4</a></li>
    </ol>
    <div class="btns" style="margin-top:26px"><a class="btn primary" href="contact.html?intentie=proiect&amp;subiect=postrecoltare&amp;din=ce-facem">Discută un proiect similar</a></div>
  </div>
</section>

<section class="section" id="start" aria-labelledby="h-start">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">Cum începem</p><h2 id="h-start">Trei pași până la primul rezultat</h2></div></div>
    <ol class="next" style="max-width:760px">
      <li><b>Ne scrii pe scurt.</b> Numele, firma, cum îți răspundem și ce vrei să rezolvi. Fără documente.</li>
      <li><b>Discutăm.</b> O conversație scurtă despre afacere, ca să vedem dacă te putem ajuta.</li>
      <li><b>Propunere de diagnostic.</b> Rezultatul, livrabilele și onorariul le stabilim împreună înainte de start.</li>
    </ol>
  </div>
</section>
""" + ctaband("Ai o investiție în minte?", "Spune-ne ce vrei să rezolvi. Îți răspundem cu următorul pas concret.",
              "contact.html?intentie=proiect&amp;din=ce-facem", "Discută un proiect")

page("ce-facem", "Ce facem", "Parcursul Vangardia: diagnostic și decizie, structurarea proiectului, pregătirea finanțării, coordonarea implementării.", cefacem)

# ---------------------------------------------------------------- DOMENII
def prob(pid, title, pain, checks, svcs, sectors, img, alt, flip=False, extra=""):
    ch = "".join(f"<li>{c}</li>" for c in checks)
    sv = "".join(f'<li><a href="ce-facem.html#etapa-{n}">{t}</a></li>' for n, t in svcs)
    sc = "".join(f"<li>{s}</li>" for s in sectors)
    return f"""<article class="prob{' flip' if flip else ''}" id="{pid}" style="scroll-margin-top:110px">
  <div class="pimg"><img src="assets/img/{img}" alt="{alt}" loading="lazy"></div>
  <div class="pbody">
    <ul class="tags onlight" style="margin:0 0 14px">{sc}</ul>
    <h2 style="font-size:clamp(24px,2.6vw,32px)">{title}</h2>
    <p class="pain">{pain}</p>
    <div class="kv"><div><h4>Ce verificăm</h4><ul>{ch}</ul></div><div><h4>Servicii legate</h4><ul class="svc">{sv}</ul>{extra}</div></div>
    <a class="btn outline small" href="contact.html?intentie=proiect&amp;subiect={pid}&amp;din=domenii">Discută acest tip de proiect</a>
  </div>
</article>"""

domenii = f"""
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Acasă</a> / Domenii</div>
    <p class="eyebrow">Domenii</p>
    <h1>Pornim de la problema din afacerea ta</h1>
    <p class="lead">Exemplele de mai jos arată tipuri de probleme cu care vin companiile agroalimentare și cum le abordăm. Nu sunt lucrări realizate.</p>
    <div class="inote wire">Pagină la nivel de wireframe: structura și textele sunt de lucru, imaginile sunt provizorii.</div>
  </div>
</section>

<section class="section tight" id="sectoare" aria-labelledby="h-sect">
  <div class="wrap">
    <h2 id="h-sect" class="sr-only">Sectoare</h2>
    <div class="sectors">
      <div class="sector" id="horticultura"><h3>Horticultură</h3><p><a href="#postrecoltare">Pierderi după recoltare</a> · <a href="#apa-energie">apă și energie</a></p></div>
      <div class="sector" id="zootehnie"><h3>Zootehnie</h3><p><a href="#subproduse">Gunoi de grajd</a> · <a href="#procesare">procesare lapte și carne</a> · <a href="#apa-energie">energie</a></p></div>
      <div class="sector" id="procesare-sector"><h3>Procesare</h3><p><a href="#procesare">Capacitate</a> · <a href="certificare.html">certificare</a> · <a href="#subproduse">subproduse</a></p></div>
      <div class="sector" id="energie"><h3>Energie și biogaz</h3><p><a href="#subproduse">Biogaz</a> · <a href="#apa-energie">autoconsum și eficiență</a></p></div>
    </div>
  </div>
</section>

<section class="section tight" aria-label="Probleme frecvente">
  <div class="wrap" style="display:grid;gap:18px">
    {prob("postrecoltare", "Reducerea pierderilor după recoltare",
          "Vinzi din câmp la preț mic sau pierzi marfă pentru că nu ai frig, sortare sau ambalare.",
          ["Volume, sezonalitate și pierderi actuale", "Cui vinzi și ce cere cumpărătorul", "Frig propriu, prestat sau în comun", "Sortare și ambalare: ce se plătește"],
          [(1, "Diagnostic și decizie"), (2, "Structurarea proiectului"), (3, "Pregătirea finanțării")],
          ["Horticultură", "Postrecoltare"], "chain-infrastructura.webp", "Depozit frigorific și camioane")}
    {prob("procesare", "Extinderea capacității de procesare",
          "Comenzile cresc, dar linia actuală e la limită sau vinzi materie primă fără valoare adăugată.",
          ["Cererea confirmată și prețul de vânzare", "Linie nouă sau modernizarea celei existente", "Spațiu, utilități și personal", "Cerințe de siguranță alimentară"],
          [(1, "Diagnostic și decizie"), (2, "Structurarea proiectului"), (4, "Coordonarea implementării")],
          ["Procesare", "Zootehnie", "Horticultură"], "chain-procesare.webp", "Linie de sortare și procesare", flip=True,
          extra='<p class="small" style="margin-top:10px">Cumpărătorul îți cere un standard? <a href="certificare.html">Vezi Certificare</a></p>')}
    {prob("apa-energie", "Costul apei și al energiei",
          "Irigarea, frigul și procesarea consumă mult, iar costurile îți reduc marja.",
          ["Consumul real și unde se pierde", "Irigare eficientă și surse de apă", "Solar pentru autoconsum", "Recuperarea căldurii"],
          [(1, "Diagnostic și decizie"), (2, "Structurarea proiectului"), (3, "Pregătirea finanțării")],
          ["Horticultură", "Zootehnie", "Energie"], "chain-productie.webp", "Sistem de irigare pe un câmp cultivat")}
    {prob("subproduse", "Valorificarea subproduselor",
          "Gunoi de grajd, resturi vegetale sau deșeuri de procesare care azi costă bani.",
          ["Volume, compoziție și sezonalitate", "Biogaz, compost sau furaje", "Folosirea digestatului, în condițiile tehnice și legale aplicabile", "Beneficiul economic, evaluat, nu promis"],
          [(1, "Diagnostic și decizie"), (2, "Structurarea proiectului"), (4, "Coordonarea implementării")],
          ["Zootehnie", "Procesare", "Energie"], "chain-energie.webp", "Instalație de biogaz", flip=True)}
  </div>
</section>
""" + ctaband("Nu te regăsești în exemple?", "Spune-ne ce vrei să îmbunătățești. Stabilim împreună dacă și cum te putem ajuta.",
              "contact.html?intentie=proiect&amp;din=domenii", "Discută un proiect", ("certificare.html", "Pregătire pentru certificare"))

page("domenii", "Domenii", "Probleme frecvente în afacerile agroalimentare: pierderi după recoltare, capacitate de procesare, apă și energie, subproduse.", domenii)

# ---------------------------------------------------------------- CERTIFICARE
cert = f"""
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Acasă</a> / Certificare</div>
    <p class="eyebrow">Certificare</p>
    <h1>Pregătire pentru certificare alimentară și pentru furaje</h1>
    <p class="question">„Ce standard îmi cere cumpărătorul și ce trebuie să pregătesc?”</p>
    <p class="lead" style="margin-top:20px">Te ajutăm să răspunzi la această întrebare și să ajungi pregătit la audit. Auditul și decizia de certificare aparțin unui organism de certificare independent.</p>
  </div>
</section>

<section class="section tight" aria-labelledby="h-situatie">
  <div class="wrap">
    <h2 id="h-situatie" style="font-size:clamp(22px,2.4vw,30px)">Unde ești acum?</h2>
    <div class="choice" role="tablist" aria-label="Situația ta">
      <button type="button" role="tab" id="tab-prima" aria-controls="panel-prima" data-cert-tab="prima" aria-selected="true">
        <span class="ttl">Mă certific pentru prima dată</span>
        <span class="sub">Un cumpărător îți cere un standard și nu ai încă un sistem certificat.</span>
      </button>
      <button type="button" role="tab" id="tab-existent" aria-controls="panel-existent" data-cert-tab="existent" aria-selected="false" tabindex="-1">
        <span class="ttl">Am deja un certificat</span>
        <span class="sub">Vrei să-l menții, să-l reînnoiești sau să răspunzi unor cerințe noi.</span>
      </button>
    </div>
    <div class="tabpanel" role="tabpanel" id="panel-prima" aria-labelledby="tab-prima" data-cert-panel="prima">
      <div class="cols">
        <div><h3>Evaluarea inițială</h3><p>Pornim de la cerința cumpărătorului și de la ce ai deja în firmă. Îți arătăm ce lipsește și cât de departe ești de audit.</p>
          <ul><li>Ce standard și ce domeniu se potrivesc activității tale</li><li>Ce documente, procese și instruiri ai deja</li><li>Ce lipsește și în ce ordine rezolvăm</li></ul></div>
        <div><h3>Planul de pregătire</h3><p>Lucrăm cu echipa ta pe documente, procese și instruire, până la auditul inițial.</p>
          <ul><li>Documentație și proceduri</li><li>Ajustări de proces și înregistrări</li><li>Pregătirea echipei pentru audit</li></ul></div>
      </div>
      <div class="btns" style="margin-top:22px"><a class="btn primary" data-cert-cta href="contact.html?intentie=certificare&amp;situatie=prima&amp;din=certificare">Cere o evaluare pentru certificare</a></div>
    </div>
    <div class="tabpanel" role="tabpanel" id="panel-existent" aria-labelledby="tab-existent" data-cert-panel="existent" hidden>
      <div class="cols">
        <div><h3>Evaluăm ce ai nevoie pentru menținere sau reînnoire</h3><p>Pornim de la certificatul actual și de la ultimul raport de audit.</p>
          <ul><li>Neconformități deschise și acțiuni corective</li><li>Schimbări de versiune a standardului</li><li>Cerințe noi de la cumpărători</li><li>Pregătirea echipei pentru supraveghere sau recertificare</li></ul></div>
        <div><h3>Ce rămâne decizia ta</h3><p>Nu presupunem transferul certificatului și nici schimbarea organismului de certificare. Continui cu organismul actual, dacă nu decizi altfel.</p></div>
      </div>
      <div class="btns" style="margin-top:22px"><a class="btn primary" data-cert-cta href="contact.html?intentie=certificare&amp;situatie=existent&amp;din=certificare">Cere o evaluare pentru certificare</a></div>
    </div>
  </div>
</section>

<section class="section bg-tint" aria-labelledby="h-traseu">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">Traseul</p><h2 id="h-traseu">De la cerința cumpărătorului la audit</h2></div>
      <p class="muted">Primii trei pași îi facem împreună. Ultimul aparține organismului de certificare, independent de noi.</p></div>
    <ol class="track">
      <li><span class="who">Tu, cu sprijinul nostru</span><h3>1. Cerința cumpărătorului</h3><p>Ce standard, pentru ce produs, până când. Ideal, în scris.</p></li>
      <li><span class="who">Vangardia</span><h3>2. Evaluare inițială</h3><p>Ce ai, ce lipsește, ce standard și domeniu se potrivesc.</p></li>
      <li><span class="who">Vangardia, cu echipa ta</span><h3>3. Plan și pregătire</h3><p>Documente, procese și pregătirea echipei.</p></li>
      <li class="indep"><span class="who">Organism de certificare independent</span><h3>4. Audit și decizie</h3><p>Auditul și decizia de certificare. Tu contractezi organismul.</p></li>
    </ol>
    <div class="legend"><span>Pregătire și coordonare Vangardia</span><span class="i">Audit și decizie independente</span></div>
  </div>
</section>

<section class="section" aria-labelledby="h-cine">
  <div class="wrap">
    <h2 id="h-cine">Cine face ce</h2>
    <div class="whowhat">
      <div class="card green"><h3>Vangardia: pregătire și coordonare</h3>
        <ul><li>Clarificăm cerința cumpărătorului și standardul potrivit</li><li>Evaluarea inițială și planul de pregătire</li><li>Sprijin pentru documente, procese și instruire</li><li>Coordonăm pașii până la audit</li></ul></div>
      <div class="card neutral"><h3>Organismul de certificare: audit și decizie</h3>
        <ul><li>Efectuează auditul, independent de cine te-a pregătit</li><li>Decide dacă emite certificatul</li><li>Face auditurile de supraveghere și recertificare</li><li>Îl alegi și îl contractezi direct</li></ul></div>
    </div>
    <div class="inote">Nu publicăm nume sau logo de partener, reprezentare oficială, acreditări, prețuri sau termene până la confirmarea scrisă a mandatului și a regulilor de imparțialitate ale organismului (vezi fișa internă de partener).</div>
  </div>
</section>

<section class="section bg-sand" aria-labelledby="h-std">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">Standarde</p><h2 id="h-std">Standarde orientative</h2></div>
      <p class="muted">Standardul potrivit depinde de produs, de activitate și de cerința scrisă a cumpărătorului. Îl stabilim la evaluarea inițială.</p></div>
    <div class="std">
      <div class="card"><h3>Procesatori alimentari</h3>
        <ul class="stdlist">
          <li><b>ISO 22000</b><span>Sistem de management al siguranței alimentare.</span></li>
          <li><b>FSSC 22000</b><span>ISO 22000 cu cerințe suplimentare, recunoscut GFSI.</span></li>
          <li><b>IFS Food</b><span>Cerut frecvent de retaileri pentru unitățile de procesare.</span></li>
          <li><b>BRCGS Food Safety</b><span>Cerut de unii retaileri și deținători de mărci.</span></li>
        </ul></div>
      <div class="card"><h3>Lanțul furajelor</h3>
        <ul class="stdlist">
          <li><b>GMP+</b><span>Siguranța furajelor: producție, comerț, depozitare, transport.</span></li>
          <li><b>EFISC-GTP</b><span>Ingrediente furajere, după activitate și domeniul aplicabil.</span></li>
        </ul>
        <p class="small muted" style="margin-top:14px">Se certifică activitățile declarate, nu firma în ansamblu.</p></div>
    </div>
    <div class="inote">În așteptare, nepublicate: IFS Broker, BRCGS Packaging Materials și GLOBALG.A.P. Le adăugăm după ce confirmăm oferta, organismul aprobat și rolurile.</div>
  </div>
</section>

<section class="section" aria-labelledby="h-asks">
  <div class="wrap">
    <h2 id="h-asks">La prima evaluare te întrebăm</h2>
    <div class="asks">
      <div><b>Ce produci</b>Produsele și activitățile din unitate.</div>
      <div><b>Cui vinzi</b>Piața sau cumpărătorul țintă.</div>
      <div><b>Ce standard ți se cere</b>Dacă îl știi. Dacă nu, îl clarificăm.</div>
      <div><b>Până când</b>Termenul cerut de cumpărător.</div>
    </div>
    <p class="small muted" style="margin-top:14px">Nu trimiți documente la primul contact. Le cerem doar dacă e nevoie, după discuție.</p>
  </div>
</section>

<section class="section tight bg-tint" aria-labelledby="h-nu">
  <div class="wrap duo">
    <div><h2 id="h-nu">Ce nu promitem</h2>
      <ul class="nopromise"><li>Nu emitem certificate și nu suntem organism de certificare.</li><li>Nu garantăm obținerea certificatului.</li><li>Certificarea nu înseamnă acces automat la export sau la un anumit cumpărător.</li><li>Nu promitem finanțare pentru certificare.</li></ul></div>
    <div><h2>Întrebări frecvente</h2>
      <details class="faq"><summary>Vangardia îmi dă certificatul?</summary><p>Nu. Te pregătim pentru audit. Auditul și decizia aparțin unui organism de certificare pe care îl contractezi direct.</p></details>
      <details class="faq"><summary>Cât costă și cât durează?</summary><p>Depinde de standard, de mărimea unității și de cât ai deja pregătit. Îți spunem după evaluarea inițială, înainte să începem pregătirea.</p></details>
      <details class="faq"><summary>Pot păstra organismul de certificare actual?</summary><p>Da. Decizia îți aparține. Pregătirea nu depinde de organismul ales.</p></details>
    </div>
  </div>
</section>
""" + ctaband("Afli ce trebuie să pregătești", "Spune-ne ce produci, cui vinzi și ce standard ți se cere. Îți răspundem cu următorul pas.",
              "contact.html?intentie=certificare&amp;situatie=prima&amp;din=certificare", "Cere o evaluare pentru certificare")

page("certificare", "Certificare", "Pregătire pentru certificare alimentară și pentru furaje: evaluare inițială, plan de documente, procese și instruire până la audit.", cert)

# ---------------------------------------------------------------- DESPRE
despre = f"""
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Acasă</a> / Despre</div>
    <p class="eyebrow">Despre</p>
    <h1>Vangardia: dezvoltarea proiectului, de la decizie la implementare</h1>
    <p class="lead">Suntem partener de dezvoltare pentru ferme și companii agroalimentare existente. Integrăm managementul, finanțele, digitalizarea și experții potriviți într-un proiect fundamentat, cu decizie clară, plan și coordonare.</p>
    <div class="inote wire">Pagină la nivel de wireframe. Paragraful final RO/EN se preia exact din Strategy («Cine suntem, pentru cine și ce oferim»); acea pagină nu a fost recitită pentru acest draft.</div>
  </div>
</section>

<section class="section" aria-labelledby="h-roluri">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">Roluri</p><h2 id="h-roluri">Cine face ce într-un proiect</h2></div>
      <p class="muted">Vangardia coordonează. Fiecare partener răspunde de partea lui.</p></div>
    <table class="roles">
      <thead><tr><th>Cine</th><th>Rol</th></tr></thead>
      <tbody>
        <tr class="us"><td>Vangardia</td><td>Diagnostic, structurarea proiectului, pregătirea dosarului, coordonare în limita mandatului.</td></tr>
        <tr><td>Experți și organizații de cercetare</td><td>Validare tehnică, testare, transfer de soluții.</td></tr>
        <tr><td>Furnizori și constructori</td><td>Ofertă, livrare, montaj, service.</td></tr>
        <tr><td>Finanțatori</td><td>Decizia de finanțare.</td></tr>
        <tr><td>Organisme de certificare</td><td>Auditul și decizia de certificare.</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section tight bg-tint" aria-labelledby="h-forme">
  <div class="wrap duo">
    <div class="card"><h3 id="h-forme">Dezvoltare la comandă</h3><p>Lucrăm pentru companie, pe etape, fără participație la capital. Este forma obișnuită de colaborare.</p></div>
    <div class="card"><h3>Parteneriat cu participație</h3><p>Selectiv, pentru unele proiecte, evaluat și aprobat separat. Nu este o condiție pentru client.</p></div>
  </div>
</section>

<section class="section" aria-labelledby="h-echipa">
  <div class="wrap">
    <h2 id="h-echipa">Echipa</h2>
    <div class="people">
      <div class="ph">Portret real și rol<br>de aprobat</div><div class="ph">Portret real și rol<br>de aprobat</div><div class="ph">Portret real și rol<br>de aprobat</div><div class="ph">Portret real și rol<br>de aprobat</div>
    </div>
    <div class="inote">Doar persoane reale, cu rol și acord. Fără portrete generate prezentate drept echipă.</div>
    <h2 style="margin-top:56px">Parteneri</h2>
    <div class="logos"><div>Logo cu acord</div><div>Logo cu acord</div><div>Logo cu acord</div><div>Logo cu acord</div><div>Logo cu acord</div></div>
    <div class="inote">Numele și logo-urile apar doar cu relație documentată și acord scris. O discuție sau o prospectare nu este parteneriat. «Parteneriate» devine pagină proprie când există conținut real.</div>
  </div>
</section>

<section class="section tight bg-sand" aria-labelledby="h-geo">
  <div class="wrap duo">
    <div><h2 id="h-geo">Unde lucrăm</h2><p>Baza noastră este la Chișinău. Lucrăm cu companii din Republica Moldova.</p>
      <p class="muted">Extinderea în regiune este o direcție de dezvoltare, nu o prezență confirmată.</p></div>
    <div><h2>Proiecte proprii</h2><p>Proiectele proprii Vangardia și studiile de caz vor avea o secțiune separată de serviciile pentru clienți, când există material aprobat.</p>
      <p class="small muted">MANAGEMENTEXPERT CONSULTING SRL · IDNO 1017600049976 · {ADDRESS}</p></div>
  </div>
</section>
""" + ctaband("Vrei să lucrăm împreună?", "Fie că ai un proiect, fie că vrei să propui o colaborare, începem cu o discuție.",
              "contact.html?intentie=proiect&amp;din=despre", "Discută un proiect", ("contact.html?intentie=colaborare&amp;din=despre", "Propune o colaborare"))

page("despre", "Despre", "Rolul Vangardia și al partenerilor într-un proiect de dezvoltare agroalimentară.", despre)

# ---------------------------------------------------------------- CONTACT
contact = f"""
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Acasă</a> / Contact</div>
    <p class="eyebrow">Contact</p>
    <h1>Spune-ne ce vrei să rezolvi</h1>
    <p class="lead">Nu trebuie să ai un proiect pregătit. Patru informații ne ajung ca să stabilim primul pas.</p>
  </div>
</section>

<section class="section tight" aria-label="Formular de contact">
  <div class="wrap contact-grid">
    <div class="formcard">
      <div class="alert error" id="alert-err" role="alert" tabindex="-1">
        <h3>Cererea nu a fost trimisă</h3>
        <p>A apărut o problemă de conexiune. Datele tale sunt încă în formular.</p>
        <div class="btns"><button type="button" class="btn primary small" id="retry">Încearcă din nou</button><a class="btn outline small" href="tel:+37369152298">Sună: {PHONE}</a></div>
        <p class="small" style="margin:10px 0 0">Sau scrie-ne la <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      </div>

      <form id="cerere" novalidate>
        <div class="errsum" id="errsum" role="alert" tabindex="-1"></div>
        <fieldset>
          <legend>Despre ce vrei să vorbim?</legend>
          <div class="intents">
            <label><input type="radio" name="intentie" value="proiect" checked><span>Un proiect de investiție</span></label>
            <label><input type="radio" name="intentie" value="certificare"><span>Pregătire pentru certificare</span></label>
            <label><input type="radio" name="intentie" value="colaborare"><span>Colaborare sau parteneriat</span></label>
            <label><input type="radio" name="intentie" value="altceva"><span>Altă întrebare</span></label>
          </div>
        </fieldset>
        <p class="origin" id="origin"></p>
        <input type="hidden" id="f-origine" name="origine">

        <div class="row2">
          <div class="field"><label for="nume">Nume <span class="req" aria-hidden="true">*</span></label><input type="text" id="nume" name="nume" autocomplete="name" required aria-describedby="e-nume"><p class="err" id="e-nume"></p></div>
          <div class="field"><label for="firma">Firmă sau fermă <span class="req" aria-hidden="true">*</span></label><input type="text" id="firma" name="firma" autocomplete="organization" required aria-describedby="e-firma"><p class="err" id="e-firma"></p></div>
        </div>

        <div class="field">
          <span class="lbl" id="canal-q">Cum preferi să-ți răspundem? <span class="req" aria-hidden="true">*</span></span>
          <div class="seg" role="radiogroup" aria-labelledby="canal-q">
            <label><input type="radio" name="canal" value="email" checked> E-mail</label>
            <label><input type="radio" name="canal" value="telefon"> Telefon</label>
            <label><input type="radio" name="canal" value="whatsapp"> WhatsApp / Viber</label>
          </div>
          <label for="canal-val" id="canal-lbl" class="sr-only">Adresa de e-mail</label>
          <input type="email" id="canal-val" name="canal_val" required aria-describedby="e-canal-val">
          <p class="err" id="e-canal-val"></p>
        </div>

        <fieldset class="certbox" id="certbox" hidden>
          <legend>Câteva detalii pentru evaluare <span class="opt">(opțional, ne ajută să pregătim discuția)</span></legend>
          <div class="field" style="clear:both">
            <span class="lbl" id="sit-q">Situația ta</span>
            <div class="seg" role="radiogroup" aria-labelledby="sit-q">
              <label><input type="radio" name="situatie" value="prima" checked> Prima certificare</label>
              <label><input type="radio" name="situatie" value="existent"> Am deja un certificat</label>
            </div>
          </div>
          <div class="row2">
            <div class="field"><label for="produs">Ce produce firma</label><input type="text" id="produs" name="produs" placeholder="Ex.: conserve de legume"></div>
            <div class="field"><label for="piata">Piața sau cumpărătorul țintă</label><input type="text" id="piata" name="piata" placeholder="Ex.: retail din UE"></div>
            <div class="field"><label for="standard" id="std-lbl">Ce standard ți se cere <span class="opt">(dacă știi)</span></label>
              <select id="standard" name="standard"><option value="nu-stiu">Nu știu încă</option><option>ISO 22000</option><option>FSSC 22000</option><option>IFS Food</option><option>BRCGS Food Safety</option><option>GMP+</option><option>EFISC-GTP</option><option value="altul">Alt standard</option></select></div>
            <div class="field"><label for="termen" id="termen-lbl">Până când ai nevoie de certificat <span class="opt">(aprox.)</span></label>
              <select id="termen" name="termen"><option value="nedefinit">Nu avem un termen</option><option value="sub-3">În mai puțin de 3 luni</option><option value="3-6">În 3–6 luni</option><option value="6-12">În 6–12 luni</option><option value="peste-12">Peste 12 luni</option></select></div>
          </div>
        </fieldset>

        <div class="field"><label for="mesaj"><span id="mesaj-lbl">Ce vrei să rezolvi?</span> <span class="req" aria-hidden="true">*</span></label><span class="hint" id="h-mesaj">Câteva rânduri sunt suficiente.</span>
          <textarea id="mesaj" name="mesaj" required aria-describedby="h-mesaj e-mesaj"></textarea><p class="err" id="e-mesaj"></p></div>

        <p class="nodocs"><span aria-hidden="true">{ICONS['doc'].replace('<svg ', '<svg width="20" height="20" style="flex:none;color:#5d6863" ')}</span><span>Nu atașa documente acum. Dacă e nevoie, le cerem după prima discuție, pe un canal sigur.</span></p>

        <div class="field"><label class="check"><input type="checkbox" id="acord" name="acord" aria-describedby="e-acord"><span>Sunt de acord ca Vangardia să folosească aceste date ca să mă contacteze despre cererea mea. <a href="#" onclick="return false">Politica de confidențialitate</a></span></label><p class="err" id="e-acord"></p></div>

        <div class="submit-row"><button type="submit" class="btn primary" id="send">Trimite cererea</button><span class="small muted">Câmpurile cu <span class="req">*</span> sunt obligatorii.</span></div>
      </form>

      <div class="success" id="success" tabindex="-1" aria-live="polite">
        <div class="ok" aria-hidden="true">✓</div>
        <h2>Mulțumim, am primit cererea.</h2>
        <p>Iată ce ne-ai trimis:</p>
        <div class="recap" id="recap"></div>
        <h3>Ce urmează</h3>
        <ol class="next" id="next"></ol>
        <div class="inote">Termenul de răspuns se afișează doar după ce echipa și-l asumă. Confirmarea apare în producție numai după recepția reală în CRM.</div>
        <p class="small muted" style="margin-top:14px">Nu trimite documente până nu discutăm.</p>
        <button type="button" class="btn outline small" id="again">Trimite altă cerere</button>
      </div>
    </div>

    <aside class="side" aria-label="Date de contact">
      <div class="card green"><h3>Ce se întâmplă după ce trimiți</h3>
        <ol class="next"><li>Citim cererea și verificăm dacă te putem ajuta.</li><li>Te contactăm pe canalul ales pentru o discuție scurtă.</li><li>Îți propunem primul pas, cu rezultatul și costul stabilite înainte de start.</li></ol></div>
      <div class="card"><h3>Ne poți scrie și direct</h3>
        <dl><div><dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div><div><dt>Telefon</dt><dd><a href="tel:+37369152298">{PHONE}</a></dd></div><div><dt>Adresă</dt><dd>{ADDRESS}</dd></div></dl></div>
    </aside>
  </div>
</section>

<div class="protopanel" role="region" aria-label="Panou prototip">
  <span><b>Panou prototip</b> · date fictive</span>
  <div class="r"><button type="button" data-fill>Completează date fictive</button></div>
  <div class="r"><span>Simulează:</span><button type="button" data-sim="succes" aria-pressed="true">Succes</button><button type="button" data-sim="eroare" aria-pressed="false">Eroare</button></div>
</div>
"""

page("contact", "Contact", "Spune-ne ce vrei să rezolvi: proiect de investiție, pregătire pentru certificare sau colaborare.", contact)

print("Pagini generate în", OUT)
