const { chromium } = require('playwright');
const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 480, height: 672 }, deviceScaleFactor: 2 });
  for (const n of ['cherry', 'icy']) {
    await pg.goto('file://' + dir + '/' + n + '.html');
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(1000);
    await pg.pdf({ path: dir + '/' + n + '.pdf', width: '5in', height: '7in', printBackground: true });
    const els = await pg.$$('.pg');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${dir}/${n}_${i + 1}.png` });
  }
  await b.close();
})();
