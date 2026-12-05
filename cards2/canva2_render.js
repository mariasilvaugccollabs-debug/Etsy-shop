const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const work = path.join(__dirname, 'work'), out = path.join(__dirname, 'out');
const stage = process.argv[2];
(async () => {
  const b = await chromium.launch();
  if (stage === 'items') {
    const meta = JSON.parse(fs.readFileSync(path.join(work, 'items.json')));
    const pg = await b.newPage({ viewport: { width: 480, height: 672 }, deviceScaleFactor: 4 });
    for (const m of meta) {
      await pg.goto('file://' + path.join(work, 'items', m.id + '.html'));
      await pg.screenshot({ path: path.join(work, 'items', m.id + '.png'), omitBackground: m.kind !== 'bg' });
    }
  } else {
    for (const n of ['merry_little_christmas', 'tis_the_season', 'merry_and_cozy']) {
      const pg = await b.newPage();
      await pg.goto('file://' + path.join(work, n + '__canva2.html'));
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(800);
      await pg.pdf({ path: path.join(out, n + '.pdf'), width: '5in', height: '7in', printBackground: true });
      await pg.screenshot({ path: path.join(work, n + '__canva2_check.png'), fullPage: true });
      await pg.close();
    }
  }
  await b.close();
})();
