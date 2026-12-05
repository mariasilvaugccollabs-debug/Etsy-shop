const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const dir = __dirname;
const jobs = { shop_icon: [500, 500, 2], banner_evergreen: [1680, 420, 2], banner_christmas: [1680, 420, 2], mini_banner: [1200, 160, 1] };
(async () => {
  const b = await chromium.launch();
  fs.mkdirSync(path.join(dir, 'out'), { recursive: true });
  for (const [n, [w, h, s]] of Object.entries(jobs)) {
    const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
    await pg.goto('file://' + path.join(dir, n + '.html'));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(800);
    await pg.screenshot({ path: path.join(dir, 'out', n + '.png') });
    await pg.close();
  }
  await b.close();
})();
