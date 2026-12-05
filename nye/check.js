// node check.js -> lists elements that stick out of their page
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch();
  for (const k of ['letter', 'a4']) { const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, 'out', `kit_${k}.html`), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => [...document.querySelectorAll('.page')].flatMap((pg, i) => { const P = pg.getBoundingClientRect();
      return [...pg.querySelectorAll('.in *')].filter(e => { const R = e.getBoundingClientRect(); return R.width && (R.right > P.right - 20 || R.bottom > P.bottom - 20 || R.left < P.left + 20); })
        .slice(0, 2).map(e => `p${i + 1} ${e.tagName} ${e.textContent.slice(0, 30)}`); }));
    console.log(k, r.length ? r : 'ok'); }
  await b.close(); })();
