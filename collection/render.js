const { chromium } = require('playwright');
const path = require('path');
const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 480, height: 672 }, deviceScaleFactor: 2 });
  for (const n of ['holiday_issue', 'merry_little_christmas', 'joyeux_noel']) {
    await pg.goto('file://' + path.join(dir, n + '.html'));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(1000);
    await pg.pdf({ path: path.join(dir, n + '.pdf'), width: '5in', height: '7in', printBackground: true });
    const els = await pg.$$('.pg');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(dir, `preview_${n}_${i + 1}.png`) });
  }
  await b.close();
})();
