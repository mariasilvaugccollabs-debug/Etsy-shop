const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const root = path.join(__dirname, 'listing');
(async () => {
  const b = await chromium.launch();
  for (const n of fs.readdirSync(root)) {
    const d = path.join(root, n);
    if (!fs.statSync(d).isDirectory()) continue;
    fs.mkdirSync(path.join(d, 'out'), { recursive: true });
    for (const f of fs.readdirSync(d).filter(f => f.endsWith('.html'))) {
      const k = f.replace('.html', '');
      const [w, h] = k.startsWith('pin') ? [1000, 1500] : [2000, 2000];
      const pg = await b.newPage({ viewport: { width: w, height: h } });
      await pg.goto('file://' + path.join(d, f));
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(600);
      await pg.screenshot({ path: path.join(d, 'out', k + '.jpg'), type: 'jpeg', quality: 90 });
      await pg.close();
    }
  }
  await b.close();
})();
