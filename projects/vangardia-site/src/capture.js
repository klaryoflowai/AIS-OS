// Generează machetele (desktop/mobil) și traseele de acceptare pe mobil.
// Necesită prototipul servit la http://localhost:8765 (python3 -m http.server 8765 în prototype/).
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');

const BASE = process.env.BASE || 'http://localhost:8765/';
const OUT = path.resolve(__dirname, '../prototype/review');
fs.mkdirSync(OUT + '/machete', { recursive: true });
fs.mkdirSync(OUT + '/trasee', { recursive: true });

const HL = `.tap-hl{outline:4px solid #f4b400!important;outline-offset:4px!important;border-radius:6px;position:relative;z-index:5}
.tap-dot{position:absolute;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgb(244 180 0 / .55);border:3px solid #f4b400;z-index:9999;pointer-events:none}`;

async function mark(page, sel) {
  await page.evaluate(({ sel, HL }) => {
    if (!document.getElementById('hlcss')) { const s = document.createElement('style'); s.id = 'hlcss'; s.textContent = HL; document.head.appendChild(s); }
    document.querySelectorAll('.tap-hl,.tap-dot').forEach(e => { e.classList.remove('tap-hl'); if (e.classList.contains('tap-dot')) e.remove(); });
    const el = document.querySelector(sel); if (!el) return;
    el.classList.add('tap-hl');
    const r = el.getBoundingClientRect();
    const d = document.createElement('div'); d.className = 'tap-dot';
    d.style.left = (r.left + r.width / 2 + window.scrollX) + 'px'; d.style.top = (r.top + r.height / 2 + window.scrollY) + 'px';
    document.body.appendChild(d);
  }, { sel, HL });
}
async function reveal(page, sel, top = 90) {
  await page.evaluate(({ sel, top }) => {
    const el = document.querySelector(sel); const y = el.getBoundingClientRect().top + window.scrollY - top;
    window.scrollTo(0, Math.max(0, y));
  }, { sel, top });
  await page.waitForTimeout(250);
}
async function shot(page, file) { await page.screenshot({ path: `${OUT}/trasee/${file}.jpg`, type: 'jpeg', quality: 78 }); }

(async () => {
  const b = await chromium.launch();

  // ---------- Machete
  const pages = ['index', 'ce-facem', 'certificare', 'contact', 'domenii', 'despre'];
  const d = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const dp = await d.newPage();
  for (const p of pages) {
    await dp.goto(`${BASE}${p}.html?note=0`); await dp.waitForTimeout(400);
    await dp.screenshot({ path: `${OUT}/machete/desktop-${p}.jpg`, fullPage: true, type: 'jpeg', quality: 72 });
  }
  await d.close();
  const m = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const mp = await m.newPage();
  for (const p of pages) {
    await mp.goto(`${BASE}${p}.html?note=0`); await mp.waitForTimeout(400);
    await mp.screenshot({ path: `${OUT}/machete/mobil-${p}.jpg`, fullPage: true, type: 'jpeg', quality: 70 });
  }
  await m.close();

  // ---------- Traseu A: livadă, frig și sortare
  const ctxA = await b.newContext({ ...devices['iPhone 13'] });
  const a = await ctxA.newPage();
  await a.goto(`${BASE}index.html?note=0`); await a.waitForTimeout(400);
  await shot(a, 'A1-acasa');
  await reveal(a, '.bento', 70); await mark(a, '.tile.t1'); await shot(a, 'A2-acasa-bento');
  await a.click('.tile.t1'); await a.waitForTimeout(400);
  await reveal(a, '#postrecoltare .svc', 430); await mark(a, '#postrecoltare .svc a'); await shot(a, 'A3-domenii-postrecoltare');
  await a.click('#postrecoltare .svc a'); await a.waitForTimeout(400);
  await reveal(a, '#etapa-1', 70); await shot(a, 'A4-ce-facem-etapa1');
  await reveal(a, '#exemplu', 70); await shot(a, 'A5-ce-facem-exemplu');
  await reveal(a, '#exemplu .btn', 420); await mark(a, '#exemplu .btn'); await shot(a, 'A6-cta-proiect-similar');
  await a.click('#exemplu .btn'); await a.waitForTimeout(400);
  await a.evaluate(() => window.scrollTo(0, 0)); await reveal(a, '.formcard', 70); await shot(a, 'A7-contact-preselectat');
  await a.evaluate(() => document.querySelector('[data-fill]').click()); await reveal(a, '#mesaj', 260); await shot(a, 'A8-contact-completat');
  await a.click('#send'); await a.waitForTimeout(1300);
  await reveal(a, '#success', 70); await shot(a, 'A9-confirmare');
  await reveal(a, '#next', 120); await shot(a, 'A10-ce-urmeaza');
  await ctxA.close();

  // ---------- Traseu B: procesator, retailerul cere un standard
  const ctxB = await b.newContext({ ...devices['iPhone 13'] });
  const p = await ctxB.newPage();
  await p.goto(`${BASE}index.html?note=0`); await p.waitForTimeout(400);
  await p.click('.burger'); await p.waitForTimeout(250); await mark(p, '#mnav a[href="certificare.html"]'); await shot(p, 'B1-meniu');
  await p.click('#mnav a[href="certificare.html"]'); await p.waitForTimeout(400);
  await shot(p, 'B2-certificare');
  await reveal(p, '.choice', 120); await mark(p, '#tab-prima'); await shot(p, 'B3-alegere-situatie');
  await reveal(p, '#panel-prima', 80); await shot(p, 'B4-ce-primesti');
  await reveal(p, '.track', 80); await shot(p, 'B5-traseu-vangardia-vs-organism');
  await reveal(p, '.whowhat', 80); await shot(p, 'B6-cine-face-ce');
  await reveal(p, '#panel-prima .btn', 420); await mark(p, '#panel-prima .btn'); await shot(p, 'B7-cta-evaluare');
  await p.click('#panel-prima .btn'); await p.waitForTimeout(400);
  await reveal(p, '.formcard', 70); await shot(p, 'B8-contact-certificare');
  await p.evaluate(() => document.querySelector('[data-fill]').click()); await reveal(p, '#certbox', 90); await shot(p, 'B9-detalii-evaluare');
  // stare de eroare, apoi reîncercare
  await p.evaluate(() => document.querySelector('[data-sim="eroare"]').click()); await p.click('#send'); await p.waitForTimeout(1300);
  await reveal(p, '#alert-err', 80); await shot(p, 'B10-eroare');
  await p.click('#retry'); await p.waitForTimeout(1300);
  await reveal(p, '#success', 70); await shot(p, 'B11-confirmare');
  await reveal(p, '#next', 120); await shot(p, 'B12-ce-urmeaza');
  // validare: formular gol
  await p.goto(`${BASE}contact.html?intentie=certificare&situatie=prima&din=certificare&note=0`); await p.waitForTimeout(300);
  await p.click('#send'); await p.waitForTimeout(300); await reveal(p, '#errsum', 80); await shot(p, 'B13-validare');
  await ctxB.close();

  await b.close();
  console.log('ok');
})();
