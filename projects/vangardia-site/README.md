# Vangardia · prototip pentru noul site (draft intern)

Draft vizual navigabil, în română, pentru review. Nu modifică vangardia.md, nu e publicat, formularul nu trimite date.

## Ce conține

- `prototype/` · site-ul static: `index.html` (Acasă), `ce-facem.html`, `domenii.html`, `certificare.html`, `despre.html`, `contact.html`
- `prototype/review.html` · pachetul de review: sitemap, cele două trasee de acceptare pe mobil, machete desktop/mobil, decizii, verificări, surse
- `prototype/review/` · `sitemap.svg/png`, `machete/` (desktop 1440, mobil 390), `trasee/` (iPhone 13)
- `src/` · generatoarele: `build.py` (pagini), `sitemap.py`, `review.py`, `capture.js` (capturi Playwright)

## Cum îl deschizi local

```bash
cd projects/vangardia-site/prototype
python3 -m http.server 8765
# apoi http://localhost:8765/review.html
```

## Cum regenerezi

```bash
cd projects/vangardia-site
python3 src/build.py && python3 src/sitemap.py
# cu serverul de mai sus pornit:
node src/capture.js && python3 src/review.py
```

## Parametri utili în prototip

- `contact.html?intentie=proiect|certificare|colaborare|altceva&din=<pagina>&subiect=<problema>&situatie=prima|existent`
- `?sim=eroare` pe Contact simulează eroarea la trimitere
- `?note=0` ascunde notele interne galbene

## Surse de identitate

Culori, font (Inter Tight), logo și fotografii preluate de pe vangardia.md la 9 decembrie 2026. Fotografiile sunt provizorii: par generate și nu au licență verificată.
