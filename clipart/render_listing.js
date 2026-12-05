// FINAL=<dir> node render_listing.js  -> <FINAL>/listing/*.jpg
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const fin = path.join(__dirname, process.env.FINAL);
  const dir = path.join(fin, 'listing_html'); const out = path.join(fin, 'listing'); fs.mkdirSync(out, { recursive: true });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const pin = f.startsWith('pin'); const pg = await b.newPage({ viewport: pin ? { width: 1000, height: 1500 } : { width: 1500, height: 1125 }, deviceScaleFactor: pin ? 1 : 2 });
    await pg.goto('file://' + path.join(dir, f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(500);
    await pg.screenshot({ path: path.join(out, f.replace('.html', '.jpg')), type: 'jpeg', quality: 90 }); await pg.close(); }
  await b.close(); })();
