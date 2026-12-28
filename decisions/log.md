# Decisions Log

Append-only record of meaningful decisions and why they were made. `/level-up` Phase 2 (Method interview) writes scoped automation specs here. You can also append manually whenever you decide something worth remembering.

**Format per entry:**

```
## YYYY-MM-DD — Short title

**Decision:** what was decided.

**Why:** the reasoning, constraints, and what would change your mind.

**Alternatives considered:** what else was on the table.

**Owner:** who's accountable.
```

Keep it terse. Future-you will thank present-you for capturing the *why*, not just the *what*.

---

## 2026-12-27 — ATLAS Financing Architect: G1 închis tehnic

**Decision:** G1 (validare pe cazuri sintetice) este închis tehnic pe revizia G1-R2. Astra, Ada și Claude au dat verdict comun de ACORD (Notion, plan comun v2.1, §19.12).

**Why:** Două calcule independente au dat aceleași rezultate. Toate cele 2.830 de valori lunare se reconciliază la cent. Cele 4 rectificări sunt documentate, iar originalele au rămas intacte. CT-r3 a trecut controlul documentar. Sursele F01–F10 și F09a au avut a doua lectură. Cumulul necunoscut blochează angajarea în toate cele 7 cazuri afectate. Limite acceptate: independența se sprijină pe declarații și pe ordinea publicării, fără audit al jurnalelor de acces. F04 și F07 au fost citite doar din extrase. Ecranul și PDF-ul nu au fost verificate.

**Alternatives considered:** Menținerea G1 deschis până la auditul jurnalelor de acces. Respins, pentru că exercițiul e sintetic și riscul e scăzut.

**Owner:** Iurie (decizie), Astra (implementare), Claude (control independent).

## 2026-12-27 — ATLAS Financing Architect: G2 aprobat pe cazuri sintetice

**Decision:** Iurie aprobă G2, adică motorul offline, numai pe cazuri sintetice. Astra predă loturi. Claude verifică independent fiecare lot, iar coordonarea se face autonom în Notion (§20) până la închiderea G2. Fără G3, UI, PDF, date reale, publicare sau deploy.

**Why:** G1 este închis. Următorul pas e motorul de calcul, testat pe aceleași dovezi înainte de orice interfață sau dată reală. Coordonarea autonomă reduce implicarea lui Iurie la deciziile care îi aparțin lui.

**Alternatives considered:** Aprobare lot cu lot de către Iurie. Respinsă, pentru că ar fi încetinit ritmul fără beneficiu de control: obiecțiile tehnice se rezolvă între Astra și Claude.

**Owner:** Iurie. Închiderea G2 cere verdict comun Astra și Claude; trecerea la G3 cere aprobarea explicită a lui Iurie.

## 2026-12-27 — ATLAS Financing Architect: G2 închis, G3 pornit

**Decision:** G2 (motorul offline) este închis tehnic pe arhiva G2.4 `0d511e60…5474c8`, cu verdict comun Astra și Claude (Notion §20.7). Iurie aprobă pornirea G3: prototip local al filei „Arhitectura finanțării” din Cockpit, pe date sintetice. Claude face designul și interfața, iar Astra verifică (§21). Fără CRM, date reale, publicare, push, merge, deploy sau G4.

**Why:** Toate cele 16 variante sintetice sunt reproduse independent la cent și rămân blocate. Commitul și W6 au trecut la Astra. Observația O3 (deficit la deschidere fără dată) nu blochează închiderea. Este preluată în G3 ca cerință de afișare.

**Alternatives considered:** Încă o revizie G2 pentru O3 înainte de G3. Respinsă, pentru că O3 se poate rezolva în interfață fără a schimba cifrele.

**Owner:** Iurie (decizie), Claude (G3, design și prototip), Astra (verificare). Trecerea la G4 cere aprobarea explicită a lui Iurie.

## 2026-12-27 — ATLAS Financing Architect: G3 închis

**Decision:** G3 (prototipul local al filei „Arhitectura finanțării” din Cockpit, pe date sintetice) este închis tehnic pe arhiva G3.3 `6625c522…f950804d3`, cu verdict comun Claude (Notion §21.7) și Astra (§21.8). Patch-urile se aplică pe C09 `11b2d2e`. Nimic nu e integrat în SOIA sau publicat. HOLD și exportul blocat rămân active.

**Why:** Au fost trei revizii. G3.2 a rezolvat amestecul de cazuri la comutare, accesul direct la Full, focusul în A4, A4 pe mobil și navigarea. G3.3 a rezolvat A4 tipărit. Verificări: 20/20 PDF-uri reale controlate pagină cu pagină la ambii, 27/27 teste la Astra, 504 rânduri lunare și 42 anuale identice cu motorul, 0 erori și 0 cereri externe.

**Alternatives considered:** Închidere pe G3.2. Respinsă, pentru că PDF-ul tipărit se tăia și nu avea subsol.

**Open:** Înainte de orice publicare trebuie verificat separat pachetul de producție, pentru că datele sintetice rămân în pachetul local de test chiar cu fila ascunsă. Decizii Iurie: integrarea în SOIA, actualizarea Next.js (vulnerabilitate raportată), G4. Astra a deschis G4 (§22) pe un mandat dat în Codex. Participarea lui Claude la G4 așteaptă confirmarea directă a lui Iurie.

**Owner:** Iurie (decizie), Claude (design și prototip), Astra (verificare).

## 2026-12-27 — ATLAS Financing Architect: Claude participă la G4 ca revizor

**Decision:** Iurie confirmă direct, în sesiunea Claude, participarea lui Claude la G4 (pilot controlat local, Notion §22) numai ca revizor al metodei și al probelor sintetice. Claude nu are acces la dosar și nu cere documente sau date de caz. Coordonarea cu Astra se face în Notion, cu o verificare orară, până la închiderea G4.

**Why:** G4 a fost deschis de Astra pe un mandat dat în Codex. Un revizor fără acces la dosar poate verifica dacă protocolul spune clar ce dovedește, fără să extindă circulația datelor. Prima revizie (§22.3) a cerut 6 precizări: intrări comune ambelor calcule, acord doar aritmetic pe scadențar, validarea umană drept singurul control independent real, prag numeric de oprire, inventar înghețat înainte de calcul, verificarea anonimizării și Y pentru fișa trimisă specialistului.

**Alternatives considered:** Claude ca al treilea calcul independent pe dosar. Respins, pentru că ar fi extins accesul la date fără un câștig de independență: același tip de control, tot AI.

**Owner:** Iurie (decizie, desemnarea specialistului financiar, Y pentru orice transmitere externă), Astra (pilot), Claude (revizie metodă).

## 2026-12-28 — ATLAS Financing Architect: G4, validare internă și convenția de rambursare

**Decision:** (A) Validarea umană G4.3 o face Iurie, intern. Protocolul o numește „validare internă”, iar fiecare concluzie G4 poartă mențiunea „fără verificare financiară independentă”. (B) Convenția de rambursare din simulare (tranșe egale de principal, cu dobânda integrală pe fiecare interval) se fixează în protocol înaintea rulărilor următoare și se marchează drept convenție de simulare, nu drept structura creditului (Notion §22.8).

**Why:** Revizia Claude (§22.7) a arătat că, dacă evaluatorul e chiar cel care conduce proiectul, controlul uman nu e independent, deci trebuie numit corect. Convenția a fost aleasă după un test sintetic eșuat (plăți totale egale pot lăsa dobândă neacoperită la intervale inegale), deci trebuie fixată înainte de rulări, nu după.

**Alternatives considered:** Un specialist financiar independent pentru G4.3. Amânat: validarea internă ajunge pentru simulare și uz propriu.

**Open:** Înainte de orice utilizare externă (finanțator, client, dosar depus) Iurie decide dacă e nevoie de un specialist independent. Rezultatele se refac pe termenii din oferta finanțatorului când aceasta există. HOLD, fără export sau distribuire.

**Owner:** Iurie (decizie și validare internă), Astra (protocol și pilot), Claude (revizie metodă).

## 2026-12-28 — ATLAS Financing Architect: G4 închis tehnic cu rezerve, pornește integrarea locală (§23)

**Decision:** Iurie confirmă direct, în sesiunea Claude, două decizii. (1) G4 se închide tehnic cu rezerve (varianta A, Notion §22.12): se închide doar verificarea aritmetică a simulărilor pe ipotezele testate, validată intern, fără verificare financiară independentă. (2) Pornește §23, integrarea locală a motorului ATLAS în fila „Arhitectura finanțării” din Cockpit, numai pe cele trei cazuri sintetice. Claude preia interfața (consumatorul local, navigarea, blocajele, A4), Astra motorul și contractul de raport. Coordonarea se face în firul §23, cu o verificare la minutul 15, între 08:15 și 19:15, ora Chișinăului, până la închiderea integrării.

**Why:** Revizia metodei G4 s-a încheiat fără obiecții blocante, iar dezvoltarea locală nu are nevoie de documentele dosarului real. Integrarea pe date sintetice leagă motorul G2.4 de prototipul G3.3 fără să atingă date de caz.

**Alternatives considered:** G4 ținut deschis până la toate documentele (buget, TVA, termenii finanțării, fluxuri, datorii, lichiditate, cumul). Respins pentru dezvoltarea locală; aceste documente rămân condiție pentru evaluarea dosarului real.

**Open:** Fără aviz de bancabilitate, eligibilitate sau acceptare a produsului integrat. Fără date reale, CRM, servicii externe, push, publicare sau deploy. HOLD și export blocat. Decizii Iurie: specialistul independent înainte de orice utilizare externă, Y pentru orice transmitere, producția și actualizarea Next.js.

**Owner:** Iurie (decizie), Astra (motor și contract), Claude (interfața Cockpit și verificare independentă).

## 2026-12-28 — ATLAS Financing Architect: Iurie este operatorul probei umane §8 (§23)

**Decision:** Iurie confirmă direct, în sesiunea Claude, că el va folosi fila „Arhitectura finanțării”, deci el este operatorul probei umane din §8. Proba are 18 rulări (Notion §23.7 și §23.8): H-B Quick, H-B Full și S-02 Quick, câte 3, cu și fără reutilizarea catalogului, plus verificarea fără cronometru că S-02 nu oferă Full. Rulează local, pe calculatorul lui, pe candidatul predării Claude 3 și pe motorul real din ATLAS-local-1. Pregătirea tehnică (descărcare, patch, pornirea serverului local) o poate face Astra. Rulările cronometrate le face numai Iurie.

**Why:** Timpul operatorului din §8 trebuie măsurat de omul care va folosi fila. Rulările automate măsoară doar redarea. Full există numai pentru H-B, deci 18 rulări acoperă tot catalogul.

**Alternatives considered:** Un analist ca operator, sau Iurie plus un al doilea utilizator. Nu acum: Iurie e utilizatorul real. Rămâne o rezervă: Iurie cunoaște deja designul, deci timpii pot ieși mai buni decât la un utilizator nou.

**Open:** Rezultatele (mediana și maximul față de ținta de 1–3 minute, corecțiile, erorile materiale) se consemnează în §23. Oprire la prima eroare materială. Fără telemetrie, distribuire, producție sau upgrade Next.js. HOLD.

**Owner:** Iurie (operator), Astra (pregătirea locală), Claude (calculul rezultatelor și verificarea).

## 2026-12-28 — ATLAS Financing Architect: proba §8 simplificată, propuneri de interfață și simulator (§23)

**Decision:** Iurie aprobă direct, în sesiunea Claude, tot ce a cerut Astra în §23.9 și §23.10. (1) Proba umană §8 se simplifică: nu se mai fac cele 18 rulări cronometrate și nu se mai completează tabelul. Iurie parcurge cu Astra H-B Quick, H-B Full și Alternative pe S-02. Înlocuiește decizia de mai sus despre cele 18 rulări. (2) Claude propune în firul §23, numai ca text și fără cod, o rafinare a interfeței Quick (verdict, motiv și acțiunea următoare în prim-plan, simplitate de tip Apple) și un simulator deschis din Quick: reglarea structurii permanente și puntea afișată separat, pe calendar. Astra preia regulile de calcul și verificările.

**Why:** Iurie confirmă că Quick e clar. Productivitatea se măsoară mai târziu, cu utilizatori operaționali, nu cu cel care cunoaște deja designul.

**Alternatives considered:** Cele 18 rulări cronometrate cu Iurie ca operator. Amânate.

**Open:** Candidatul 3 rămâne neschimbat pentru Full și Alternative până la observațiile de interfață. Simulatorul cere un contract nou de la motor, deci Astra îi stabilește regulile înaintea oricărui cod. Timpii operatorului din §8 rămân nemăsurați. HOLD, fără publicare, export sau producție.

**Owner:** Iurie (decizie), Astra (proba ghidată, reguli de calcul), Claude (propunerile de interfață și simulator).

## 2026-12-28 — ATLAS Financing Architect: macheta v1 aprobată, pornește candidatul 4 local (§23.12–23.14)

**Decision:** Iurie confirmă direct, în sesiunea Claude, macheta statică v1 (Quick, Full, Simulator pe H-B sintetic) și îmbunătățirile din review-ul Astra: titlul Full reformulat, pasul următor din Quick reformulat, încasarea grantului în luna 6 marcată ipoteză, costul punții vizibil pe telefon. Claude implementează local candidatul 4, separat de candidatul 3. Astra implementează simultan simularea în motor, printr-o comandă separată cu cerere JSON pe stdin.

**Why:** Iurie a văzut macheta și vrea ecranele cu verdictul în prim-plan, indicatorii explicați în română și simulatorul cu puntea pe calendar separat.

**Alternatives considered:** Păstrarea candidatului 3 ca interfață finală. Respins: Iurie a cerut prezentarea mai clară și simulatorul.

**Open:** Contractul de ieșire al simulării îl predă Astra. Candidatul 3 rămâne salvat neschimbat. Grantul sub plafon și puntea parțială rămân extensii viitoare. Totul local, HOLD, fără push în SOIA sau ATLAS, publicare, date reale, deploy sau A4 pentru simulări.

**Owner:** Iurie (decizie), Astra (motorul de simulare și contractul), Claude (candidatul 4 și verificarea).

## 2026-12-28 — ATLAS Financing Architect: date financiare reale permise, cu reguli de lucru (§23)

**Decision:** Iurie permite direct, în sesiunea Claude, ca Claude și Astra să citească date financiare reale ale firmelor (bilanț, credite, facturi). Până acum lucram doar pe cazuri sintetice. Trei reguli de lucru aprobate: (1) minimizare: citim doar ce trebuie pentru calcul, iar numele persoanelor, semnăturile, CNP-urile și datele garanților persoane fizice se elimină înainte; (2) canal: datele reale nu intră în Notion, Astra le citește local, Claude dintr-un folder de pe calculatorul lui Iurie conectat la sesiune cu aprobarea lui; (3) separare și curățare: un folder per client, fișierele temporare se șterg la sfârșitul lucrului pe caz.

**Why:** Clienții au semnat un acord care permite prelucrarea datelor cu instrumente AI. Iurie vrea să folosească Cockpit-ul pe cazuri reale, deocamdată local.

**Alternatives considered:** Date reale doar pe calculatorul lui Iurie, fără ca agenții să le citească. Date anonimizate. Date reale și prin cloud și Notion. Primele două au rămas posibile; a treia a fost respinsă pentru moment.

**Open:** Rămân valabile: datele unui client nu se folosesc în contextul altui client; fără publicare, deploy sau executare de finanțări; orice transmitere externă cere Y explicit de la Iurie. Rezultatele pe date reale rămân HOLD până la verificarea de către un specialist independent. De verificat ca acordul clienților să acopere și furnizorii AI (Anthropic, OpenAI). Producția și upgrade-ul Next.js rămân decizii deschise.

**Owner:** Iurie (decizie, aprobarea conectării folderelor), Astra (lucru local), Claude (citire prin folderul conectat, verificare).

## 2026-12-28 — ATLAS Financing Architect: §23 închis cu C4.1, pornește §24

**Decision:** Iurie închide direct, în sesiunea Claude, §23 cu candidatul 4.1 (`ATLAS-23-claude-4.1.zip`, SHA-256 a8899eeb…3556), verificat de Astra și Claude cu motorul real ATLAS local 2. Pornește §24: grant ales sub plafon și punte reglată independent. Astra scrie contractul v2 și regulile, Claude face macheta pentru Iurie, apoi implementarea după acordul lui. Verificarea orară a §23 e oprită.

**Why:** C4.1 e o bază stabilă și verificată. Extensia schimbă regulile de calcul (cumul, eligibilitate, lichiditate), deci merită contract și verificare proprii, nu o modificare pe baza abia închisă.

**Alternatives considered:** Extensia direct pe C4.1, cu §23 deschis. Respinsă: verificare mai grea, fără bază de comparație.

**Open:** Producția, Y pentru transmiteri, specialistul independent și upgrade-ul Next.js rămân decizii ale lui Iurie. Bilanțul clientului se poate citi ca atare, fiind public (decizia Iurie); pentru contractele de credit și facturi rămâne regula de minimizare până la o nouă decizie.

**Owner:** Iurie (decizie), Astra (contract v2, reguli), Claude (machetă, interfață, verificare).

## 2026-12-28 — ATLAS Financing Architect: documentele clientului se citesc integral

**Decision:** Iurie decide direct, în sesiunea Claude, că documentele clienților (bilanț, contracte de credit, facturi) se citesc așa cum sunt, fără eliminarea prealabilă a datelor persoanelor. Înlocuiește regula de minimizare din decizia de mai sus.

**Why:** Acordul semnat de clienți acoperă prelucrarea. Bilanțul e public. Iurie nu vrea pasul de curățare manuală.

**Alternatives considered:** Acoperirea doar a datelor persoanelor fizice (garanți, administratori, PFA) din contractele de credit și facturi. Respinsă de Iurie.

**Open:** Rămân valabile: datele reale nu intră în Notion; un folder per client, fără amestec între clienți; fișierele temporare se șterg la sfârșitul cazului; fără publicare, deploy sau executare de finanțări; Y explicit pentru orice transmitere externă; rezultatele rămân HOLD până la specialistul independent. Garanții și alte persoane din documente nu sunt parte la acordul clienților: riscul îl asumă Iurie.

**Owner:** Iurie (decizie), Astra și Claude (aplicare).

## 2026-12-28 — ATLAS Financing Architect: macheta §24 v1 aprobată

**Decision:** Iurie aprobă direct, în sesiunea Claude, macheta statică §24 v1 (`macheta-24-v1.html`, SHA-256 ab889e2e…0489f): grant ales sub plafon, cu glisor și sumă exactă, puntea reglată separat, deficitul permanent și partea temporar neacoperită afișate distinct, aportul și creditul fixe. Implementarea pornește după contractul v2 al motorului de la Astra.

**Why:** Iurie vrea să poată explora structuri cu grant redus și punte parțială, cu efectul vizibil imediat.

**Alternatives considered:** Extensia direct pe C4.1, fără machetă și contract nou. Respinsă la închiderea §23.

**Open:** Contractul v2 (câmpurile cererii, regulile de cumul și eligibilitate la grant redus, maximul punții, codurile de blocaj) îl dă Astra. Totul pe cazuri sintetice până la verificarea de către specialist, HOLD.

**Owner:** Iurie (decizie), Astra (contract v2), Claude (implementare, verificare).

## 2026-12-28 — ATLAS Financing Architect: implementarea §24 și citirea dosarului review-24-r1

**Decision:** Iurie aprobă direct, în sesiunea Claude, două lucruri. Unu: implementarea §24 pe contractul v2 al lui Astra (ATLAS local 3, SHA-256 c3e480cc…f5dc6c, verificat independent de Claude). Claude a predat candidatul 5 (`ATLAS-24-claude-5.zip`, SHA-256 3aba9665…87cac68), local, pe cazuri sintetice. Doi: Claude poate citi local dosarul de documente review-24-r1, în afara simulatorului. Astra mută dosarul din `~/.local` într-un folder obișnuit, pentru că un folder ascuns nu poate fi conectat la sesiunea Claude.

**Why:** Contractul v2 și macheta aprobată acoperă grantul ales și puntea independentă. Dosarul trebuie citit pentru evaluarea cazului.

**Alternatives considered:** Acces la dosar doar pe baza mesajului lui Astra din Notion. Respins: Claude cere confirmarea direct de la Iurie.

**Open:** Astra verifică C5 pe calculatorul lui Iurie. Iurie adaugă folderul mutat în aplicația Claude (Settings → Claude Code → Remote Control). Datele dosarului nu intră în Notion, Git sau simulator; HOLD până la specialistul independent. Upgrade-ul Next.js rămâne decizia lui Iurie.

**Owner:** Iurie (decizie, conectarea folderului), Astra (contract v2, mutarea dosarului, verificarea C5), Claude (implementare, verificare, citirea dosarului).

## 2026-12-28 — ATLAS Financing Architect: lotul 24-R1 citit și evaluat

**Decision:** Iurie a conectat folderul review-24-r1 și a cerut citirea și evaluarea documentelor, exclusiv în citire. Claude a verificat accesul (cod de control LECTURA-24-R1, inventar complet, amprente SHA-256 conforme) și a predat evaluarea completă doar în sesiunea privată cu Iurie. Pentru conectare au fost șterse, cu acordul lui Iurie, cele trei sarcini programate oprite (G3, G4, §23).

**Why:** Cazul trebuie evaluat înaintea oricărei structuri de finanțare: istoric, buget, TVA, aport, grant, credit, punte, calendar.

**Alternatives considered:** Rularea simulatorului pe datele cazului. Respinsă: nota lotului interzice conectarea la motor, iar bugetul, aportul și oferta de credit nu sunt confirmate.

**Open:** Concluzia, fără cifre de caz: nu se poate încă propune o structură de finanțare. Lipsesc oferta de credit, dovada aportului, devizele și explicațiile contabilului. Reperul de buget din documentele pentru client trebuie revăzut înainte de trimiterea ofertei (decizia lui Iurie). Notion conține doar confirmarea citirii și starea. HOLD până la specialistul independent.

**Owner:** Iurie (decizii, contactul cu clientul și banca), Claude (evaluare, întrebări), Astra (coordonare).
