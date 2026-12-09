#!/usr/bin/env python3
"""Pagina de review: prototype/review.html (sitemap, trasee, machete, decizii, verificări, surse)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "prototype"
LOGO = (ROOT / "src" / "logo.svg").read_text().strip()

TRACE_A = [
    ("A1-acasa", "Acasă. Mesajul și CTA-ul principal sunt în primul ecran."),
    ("A2-acasa-bento", "Atinge „Horticultură și postrecoltare” în grila de domenii."),
    ("A3-domenii-postrecoltare", "Domenii: „Reducerea pierderilor după recoltare”. Vede ce verificăm și serviciile legate."),
    ("A4-ce-facem-etapa1", "Ce facem, etapa 1: ce primește și ce decide înainte să continue."),
    ("A5-ce-facem-exemplu", "Exemplu ilustrativ marcat: livadă → piață → variante → buget → finanțare → implementare."),
    ("A6-cta-proiect-similar", "„Discută un proiect similar”."),
    ("A7-contact-preselectat", "Contact: intenția „proiect” e preselectată, pagina de origine și subiectul sunt afișate."),
    ("A8-contact-completat", "Patru informații, fără documente. Date fictive."),
    ("A9-confirmare", "Confirmare cu rezumatul cererii."),
    ("A10-ce-urmeaza", "Ce urmează, în 3 pași. Onorariul se stabilește înainte de start."),
]
TRACE_B = [
    ("B1-meniu", "Meniul mobil: „Certificare” are intrare directă."),
    ("B2-certificare", "Titlul și întrebarea clientului în primul ecran."),
    ("B3-alegere-situatie", "Alege „Mă certific pentru prima dată” sau „Am deja un certificat”."),
    ("B4-ce-primesti", "Ce primește: evaluare inițială și plan de pregătire."),
    ("B5-traseu-vangardia-vs-organism", "Traseul. Pasul 4 (audit și decizie) e separat vizual: organism independent."),
    ("B6-cine-face-ce", "Cine face ce: Vangardia versus organismul de certificare."),
    ("B7-cta-evaluare", "„Cere o evaluare pentru certificare”."),
    ("B8-contact-certificare", "Contact: intenția „certificare” e preselectată."),
    ("B9-detalii-evaluare", "Detalii opționale: ce produce, cumpărătorul, standardul (dacă îl știe), termenul."),
    ("B10-eroare", "Stare de eroare: datele rămân în formular, alternative telefon și e-mail."),
    ("B11-confirmare", "După reîncercare: confirmare cu rezumat."),
    ("B12-ce-urmeaza", "Ce urmează. Auditul și decizia rămân la organismul de certificare."),
    ("B13-validare", "Validare: rezumat de erori cu linkuri către câmpuri."),
]
MOCKS = [("index", "Acasă", "machetă"), ("ce-facem", "Ce facem", "machetă"), ("certificare", "Certificare", "machetă"),
         ("contact", "Contact", "machetă"), ("domenii", "Domenii", "wireframe"), ("despre", "Despre", "wireframe")]

DECISIONS = [
    ("Meniul V1", "Acasă · Ce facem · Domenii · Certificare · Despre · Contact. Parteneriatele stau în Despre; Proiecte și Perspective intră când există material aprobat.", "Aprob așa."),
    ("Denumirile etapelor", "Diagnostic și decizie → Structurarea proiectului → Pregătirea finanțării → Coordonarea implementării. Înlocuiesc etapele actuale „Identificăm oportunitatea…”.", "Aprob noile denumiri; sunt mai clare pentru client."),
    ("Ce spunem public despre diagnosticul plătit", "Pe site: „rezultatul, livrabilele și onorariul le stabilim împreună, înainte de start”. Fără „gratuit”, fără preț, fără condiția de restituire din oferta lui Ion.", "Aprob. Restituirea rămâne în oferta individuală."),
    ("Fotografiile", "Imaginile de pe site-ul actual par generate. Lipsește o fotografie pentru zootehnie. Hero-ul cerut (câmp, oameni la lucru) nu există.", "Ședință foto la 2–3 clienți sau parteneri, cu acord scris; stoc licențiat doar pentru completare."),
    ("Standardele vizibile pe Certificare", "Șase standarde orientative (ISO 22000, FSSC 22000, IFS Food, BRCGS Food Safety, GMP+, EFISC-GTP), fără partener, logo sau prețuri.", "Le publicăm ca orientative la lansare, după ce confirmăm că putem livra pregătirea pentru fiecare."),
    ("Canalele de răspuns din formular", "E-mail, telefon sau WhatsApp/Viber. Clientul alege unul singur.", "Păstrăm WhatsApp/Viber doar dacă cineva îl monitorizează zilnic."),
    ("Termenul de răspuns după trimitere", "Confirmarea nu promite un termen până nu e asumat.", "Numește responsabilul pentru cereri și termenul (ex. 2 zile lucrătoare)."),
    ("Prezența regională", "Am scos „Moldova · România · Ucraina” din hero. În Despre: „Extinderea în regiune este o direcție de dezvoltare, nu o prezență confirmată.”", "Aprob."),
    ("Parteneriatul cu participație", "În Despre apare ca formă selectivă, care nu e condiție pentru client.", "Păstrăm; arată că nu impunem equity."),
    ("Unde stă prototipul pentru review", "Acum: fișiere în repo, pe branch separat. Pe telefon se vede cel mai ușor ca link privat.", "Publicăm prototipul ca artifact privat, vizibil doar ție."),
]

VERIFY = [
    ("Certificare", ["Mandatul scris al Vangardia, entitatea juridică și organismul care emite fiecare certificat",
                     "Acordul organismului cu modelul de colaborare (politica de imparțialitate GIC, pct. 03)",
                     "Fără nume sau logo de partener, reprezentare, acreditări, prețuri sau termene până la confirmare",
                     "IFS Broker, BRCGS Packaging Materials și GLOBALG.A.P. rămân interne; HACCP de clarificat (implementare, instruire sau atestare)"]),
    ("Texte și dovezi", ["Paragraful Despre preluat exact din Strategy (RO/EN); nu l-am recitit pentru acest draft",
                         "Capacitatea reală pentru fiecare etapă și pentru cercetare aplicată / transfer tehnologic",
                         "Echipa: portrete reale, roluri și acord; partenerii: relație documentată și acord pentru nume și logo",
                         "Exemplul cu livada rămâne etichetat ilustrativ"]),
    ("Imagini", ["Proveniența și licența fiecărei fotografii; înlocuirea hero-ului (D1) și a cadrului pentru zootehnie",
                 "Cropuri separate desktop și mobil, alt text, exporturi AVIF/WebP"]),
    ("Formular și CRM", ["Rutare pe intenție (proiect / certificare / colaborare / altceva) și responsabil pentru fiecare",
                         "Un singur lead în CRM, notificare, protecție spam, dublu click, timeout; confirmarea doar după recepția reală",
                         "Fără date personale în analytics; Tally nu este considerat integrat fără test"]),
    ("Legal și încredere", ["Linkul la politica de confidențialitate lângă formular și data reală a revizuirii",
                            "Banner cookie: GA4 și Umami pornesc doar după acord",
                            "Linkurile sociale „#” de pe site-ul actual: profiluri verificate sau eliminate",
                            "Telefonul, e-mailul și adresa din footer, reconfirmate"]),
    ("Tehnic și migrare", ["Inventar URL și redirecturi de la ancorele landingului actual; noindex doar pe staging",
                           "Canonical, hreflang RO/EN, sitemap.xml, pagina 404",
                           "Test pe telefoane reale; tastatură, zoom 200%, cititor de ecran; LCP ≤ 2,5 s",
                           "Backup și rollback; publicare doar cu aprobare explicită"]),
]

SOURCES = [
    ("Citit", ["vangardia.md la 9 decembrie 2026: HTML, CSS (culori, fonturi), imagini, contacte",
               "Notion · Planul de migrare: integral (ultima editare 18 noiembrie)",
               "Notion · Anexa de execuție: direcția de redesign, brief pe pagini, maparea imaginilor, QA. Istoricul pliat, doar parțial",
               "Notion · Fișa GIC (context certificare): integral, folosită doar intern",
               "Todoist · „Definește parcursul serviciilor”, „Finalizează noul site” cu subtaskuri, „Pregătește secțiunea Certificare”"]),
    ("Necitit sau neverificat", ["Strategy (paragraful exact pentru Despre)", "Oferta Ion (diagnostic plătit, restituire)",
                                 "Referințele vizuale 1 și 2 și cropul IMG_4555 din anexă", "Folderul Drive cu materialele partenerului",
                                 "Fișa Hryhorii Mazur și taskul de clarificări comerciale"]),
]


def strip(items, folder):
    return "".join(f'<figure class="shot"><a href="review/{folder}/{f}.jpg"><img src="review/{folder}/{f}.jpg" alt="{c}" loading="lazy"></a><figcaption><b>{i + 1}.</b> {c}</figcaption></figure>' for i, (f, c) in enumerate(items))


mocks = "".join(f'''<div class="mock"><h3>{t} <span class="badge{' green' if lvl == 'machetă' else ''}">{lvl}</span></h3>
<div class="pair"><a class="d" href="review/machete/desktop-{k}.jpg"><img src="review/machete/desktop-{k}.jpg" alt="{t}, desktop" loading="lazy"><span>Desktop 1440</span></a>
<a class="m" href="review/machete/mobil-{k}.jpg"><img src="review/machete/mobil-{k}.jpg" alt="{t}, mobil" loading="lazy"><span>Mobil 390</span></a></div>
<a class="arrow small" href="{'index' if k == 'index' else k}.html">Deschide pagina</a></div>''' for k, t, lvl in MOCKS)

decisions = "".join(f'<li><h3>{t}</h3><p>{d}</p><p class="rec"><b>Recomandare:</b> {r}</p></li>' for t, d, r in DECISIONS)
verify = "".join(f'<div class="card"><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for t, xs in VERIFY)
sources = "".join(f'<div class="card{" green" if t == "Citit" else ""}"><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for t, xs in SOURCES)
pages = "".join(f'<a class="pcard" href="{f}"><b>{t}</b><span>{d}</span></a>' for f, t, d in [
    ("index.html", "Acasă", "Hero, bento, parcurs, două intrări"), ("ce-facem.html", "Ce facem", "4 etape: ce primești, ce decizi"),
    ("domenii.html", "Domenii", "Wireframe: probleme ale clientului"), ("certificare.html", "Certificare", "Două intrări, traseu, cine face ce"),
    ("despre.html", "Despre", "Wireframe: roluri, colaborare, echipă"), ("contact.html", "Contact", "Intenție preselectată, stări, date fictive")])

html = f"""<!DOCTYPE html>
<html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Pachet review · noul site Vangardia</title>
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/css/site.css">
<style>
.rv-h{{background:var(--forest);color:#dfe9e2;padding:28px 0 36px}}
.rv-h .logo{{color:#fff}} .rv-h h1{{color:#fff;margin-top:22px;max-width:22ch}} .rv-h p{{max-width:70ch}}
.status{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;padding:0;list-style:none}}
.status li{{font-size:13.5px;padding:5px 12px;border-radius:99px;background:rgb(255 255 255 / .1);border:1px solid rgb(255 255 255 / .2)}}
.toc{{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}} .toc a{{color:#fff;font-size:14.5px;padding:6px 12px;border:1px solid rgb(255 255 255 / .3);border-radius:99px;text-decoration:none}}
.pcards{{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}}
.pcard{{display:grid;gap:4px;padding:16px;border:1px solid var(--line);border-radius:8px;background:#fff;text-decoration:none;color:var(--ink)}}
.pcard b{{color:var(--green);font-size:18px}} .pcard span{{font-size:14.5px;color:var(--slate)}}
.sitemap{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px;overflow:auto}}
.sitemap img{{min-width:900px;width:100%}}
.rail{{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(220px,250px);gap:14px;overflow-x:auto;padding:4px 2px 16px;scroll-snap-type:x mandatory}}
.shot{{margin:0;scroll-snap-align:start}} .shot img{{border-radius:10px;border:1px solid var(--line);box-shadow:var(--shadow);background:#fff}}
.shot figcaption{{font-size:14px;line-height:1.4;margin-top:10px;color:#3a4540}}
.verdict{{display:grid;gap:12px;margin:18px 0 6px}} @media (min-width:900px){{.verdict{{grid-template-columns:1fr 1fr}}}}
.verdict div{{background:#fff;border:1px solid var(--line);border-left:4px solid var(--green);border-radius:6px;padding:14px 16px;font-size:15.5px}}
.mocks{{display:grid;gap:18px}} @media (min-width:900px){{.mocks{{grid-template-columns:1fr 1fr}}}}
.mock{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px}}
.mock h3{{display:flex;justify-content:space-between;align-items:center;font-size:19px}}
.pair{{display:grid;grid-template-columns:3fr 1fr;gap:10px;margin:8px 0 10px}}
.pair a{{display:block;height:420px;overflow:hidden;border:1px solid var(--line);border-radius:6px;position:relative;background:#f3f5f4}}
.pair img{{width:100%}} .pair span{{position:absolute;left:6px;bottom:6px;font-size:11.5px;background:rgb(0 0 0 / .6);color:#fff;padding:2px 7px;border-radius:99px}}
.decisions{{list-style:none;counter-reset:d;padding:0;margin:0;display:grid;gap:12px}}
@media (min-width:900px){{.decisions{{grid-template-columns:1fr 1fr}}}}
.decisions li{{counter-increment:d;background:#fff;border:1px solid var(--line);border-radius:8px;padding:18px 18px 14px 60px;position:relative}}
.decisions li::before{{content:counter(d);position:absolute;left:16px;top:16px;width:30px;height:30px;border-radius:50%;background:var(--forest);color:#fff;display:grid;place-items:center;font-weight:600}}
.decisions h3{{font-size:18px;margin-bottom:6px}} .decisions p{{font-size:15.5px;margin:0 0 8px}}
.rec{{background:var(--tint);padding:8px 10px;border-radius:6px}}
.grid3{{display:grid;gap:12px}} @media (min-width:900px){{.grid3{{grid-template-columns:repeat(3,1fr)}}}}
.grid3 .card,.grid2 .card{{padding:20px}} .grid3 h3,.grid2 h3{{font-size:18px}} .grid3 ul,.grid2 ul{{padding-left:18px;margin:0;font-size:15px}} .grid3 li,.grid2 li{{margin:5px 0}}
.grid2{{display:grid;gap:12px}} @media (min-width:900px){{.grid2{{grid-template-columns:1fr 1fr}}}}
</style></head>
<body>
<header class="rv-h"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Deschide prototipul">{LOGO}</a>
  <h1>Pachet review · noul site Vangardia</h1>
  <p>Draft vizual navigabil, în română, pornind de la identitatea site-ului actual. Scopul: să vezi pe telefon și pe desktop cum ajunge un client la serviciul potrivit și cum vă contactează.</p>
  <ul class="status"><li>Privat, pentru review</li><li>vangardia.md neatins</li><li>Fără deploy</li><li>Formularul nu e conectat la CRM</li><li>Date fictive</li></ul>
  <nav class="toc" aria-label="Cuprins"><a href="#pagini">Pagini</a><a href="#sitemap">Sitemap</a><a href="#test">Test de acceptare</a><a href="#machete">Machete</a><a href="#decizii">Decizii</a><a href="#verificari">De verificat</a><a href="#surse">Surse</a></nav>
</div></header>
<main>
<section class="section tight" id="pagini"><div class="wrap">
  <h2>Prototipul navigabil</h2>
  <p class="muted">Fiecare pagină are URL propriu. Notele galbene sunt interne; le ascunzi din bara de sus („Note interne”).</p>
  <div class="pcards">{pages}</div>
</div></section>

<section class="section tight bg-tint" id="sitemap"><div class="wrap">
  <h2>Sitemap</h2>
  <div class="sitemap"><a href="review/sitemap.png"><img src="review/sitemap.svg" alt="Sitemap V1: Acasă, Ce facem, Domenii, Certificare, Despre, Contact, cu CTA-urile către Contact"></a></div>
</div></section>

<section class="section tight" id="test"><div class="wrap">
  <h2>Test de acceptare pe mobil (iPhone 13)</h2>
  <p class="muted">Cercul galben arată unde atinge vizitatorul. Glisează orizontal.</p>
  <h3 style="margin-top:28px">Traseul A · O livadă care vrea frig și sortare</h3>
  <div class="rail">{strip(TRACE_A, "trasee")}</div>
  <div class="verdict"><div><b>Ce primește clientul:</b> la fiecare etapă vede „Ce primești” și „Ce decizi înainte să continui”; exemplul cu livada îi arată tot parcursul.</div>
    <div><b>Ce se întâmplă după trimitere:</b> rezumatul cererii și 3 pași: citim, te contactăm pe canalul ales, propunem diagnosticul cu rezultat, livrabile și onorariu stabilite înainte de start.</div></div>
  <h3 style="margin-top:36px">Traseul B · Un procesator căruia retailerul i-a cerut un standard</h3>
  <div class="rail">{strip(TRACE_B, "trasee")}</div>
  <div class="verdict"><div><b>Ce primește clientul:</b> evaluare inițială și plan pentru documente, procese și echipă; vede clar că auditul și decizia sunt ale organismului independent.</div>
    <div><b>Ce se întâmplă după trimitere:</b> rezumat cu produsul, cumpărătorul, standardul și termenul; 3 pași până la propunerea de evaluare. Eroarea păstrează datele și oferă telefon și e-mail.</div></div>
</div></section>

<section class="section tight bg-sand" id="machete"><div class="wrap">
  <h2>Machete desktop și mobil</h2>
  <p class="muted">Acasă, Ce facem, Certificare și Contact la nivel de machetă. Domenii și Despre la nivel de wireframe. Click pe imagine pentru pagina întreagă.</p>
  <div class="mocks">{mocks}</div>
</div></section>

<section class="section tight" id="decizii"><div class="wrap">
  <h2>Decizii de aprobat de tine</h2>
  <ol class="decisions">{decisions}</ol>
</div></section>

<section class="section tight bg-tint" id="verificari"><div class="wrap">
  <h2>De verificat înainte de orice publicare</h2>
  <div class="grid3">{verify}</div>
</div></section>

<section class="section tight" id="surse"><div class="wrap">
  <h2>Surse folosite</h2>
  <div class="grid2">{sources}</div>
  <p class="small muted" style="margin-top:16px">Structura pentru engleză: slugurile EN sunt fixate în generator (src/build.py) și în sitemap; comutatorul EN e vizibil, dar inactiv până la aprobarea textelor RO.</p>
</div></section>
</main>
<script src="assets/js/site.js"></script>
</body></html>
"""
(OUT / "review.html").write_text(html, encoding="utf-8")
print("scris", OUT / "review.html")
