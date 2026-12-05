// node render.js layers  -> preview PNGs + raster deco layers
// node render.js canva   -> Canva-import PDFs
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const dir = __dirname, work = path.join(dir, 'work'), out = path.join(dir, 'out');
const names = ['merry_little_christmas', 'tis_the_season', 'merry_and_cozy'];
const stage = process.argv[2] || 'layers';
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const open = async (file, scale) => {
    const pg = await b.newPage({ viewport: { width: 480, height: 672 }, deviceScaleFactor: scale });
    await pg.goto('file://' + path.join(work, file + '.html'));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(700);
    return pg;
  };
  for (const n of names) {
    if (stage === 'layers') {
      let pg = await open(n + '__preview', 2);
      const els = await pg.$$('.pg');
      for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(out, `preview_${n}_${i + 1}.png`) });
      await pg.close();
      for (const k of [1, 2]) for (const L of ['under', 'over']) {
        pg = await open(`${n}__${L}${k}`, 4);
        await (await pg.$('.pg')).screenshot({ path: path.join(work, `${n}__${L}${k}.png`), omitBackground: true });
        await pg.close();
      }
    } else {
      const pg = await open(n + '__canva', 1);
      await pg.pdf({ path: path.join(out, n + '.pdf'), width: '5in', height: '7in', printBackground: true });
      await pg.close();
    }
  }
  await b.close();
})();
