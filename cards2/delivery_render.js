const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch();
  for (const n of ['merry_little_christmas','tis_the_season','merry_and_cozy']) {
    const pg = await b.newPage(); await pg.goto('file://' + path.join(__dirname, 'work', `delivery_${n}.html`));
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(600);
    await pg.pdf({ path: path.join(__dirname, 'out', `${n}_DOWNLOAD.pdf`), width: '8.5in', height: '11in', printBackground: true });
    await pg.close(); }
  await b.close(); })();
