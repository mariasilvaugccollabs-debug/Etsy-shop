// node render.js  -> out/*.pdf and preview PNGs of every page (out/prev/<size>_NN.png)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const k of ['letter', 'a4']) {
    const p = await b.newPage({ deviceScaleFactor: k === 'letter' ? 2 : 1 });
    await p.goto('file://' + path.join(__dirname, 'out', `games_${k}.html`), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, 'out', `games_${k}.pdf`), preferCSSPageSize: true, printBackground: true });
    if (k === 'letter') {
      fs.mkdirSync(path.join(__dirname, 'out/prev'), { recursive: true });
      const els = await p.$$('.page');
      for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(__dirname, 'out/prev', `p${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close();
})();
