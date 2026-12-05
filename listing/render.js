const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  fs.mkdirSync(path.join(dir, 'out'), { recursive: true });
  const jobs = [
    ...['01_hero', '02_front_back', '03_two_palettes', '04_what_you_get', '05_how_it_works', '06_digital'].map(n => [n, 2000, 2000]),
    ...['pin_01', 'pin_02', 'pin_03'].map(n => [n, 1000, 1500]),
  ];
  for (const [n, w, h] of jobs) {
    const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await pg.goto('file://' + path.join(dir, n + '.html'));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(800);
    await pg.screenshot({ path: path.join(dir, 'out', n + '.jpg'), type: 'jpeg', quality: 92 });
    await pg.close();
  }
  const pg = await b.newPage();
  await pg.goto('file://' + path.join(dir, 'delivery.html'));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(800);
  await pg.pdf({ path: path.join(dir, 'out', 'Wrapped_With_Love_Instructions.pdf'), width: '8.5in', height: '11in', printBackground: true });
  await b.close();
})();
