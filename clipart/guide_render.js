const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + path.join(__dirname, process.env.FINAL || 'final', 'guide.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  await pg.pdf({ path: path.join(__dirname, process.env.FINAL || 'final', 'READ_ME_Thank_You_and_Terms_of_Use.pdf'), width: '8.5in', height: '11in', printBackground: true });
  await b.close(); })();
