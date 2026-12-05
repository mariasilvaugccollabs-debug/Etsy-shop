// listing_html/*.html -> listing/*.jpg (images 3000x2250, pins 1000x1500)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const dir = path.join(__dirname, 'listing_html'); const out = path.join(__dirname, 'listing');
  fs.mkdirSync(out, { recursive: true });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const pin = f.startsWith('pin');
    const p = await b.newPage({ viewport: pin ? { width: 1000, height: 1500 } : { width: 1500, height: 1125 }, deviceScaleFactor: pin ? 1 : 2 });
    await p.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, f.replace('.html', '.jpg')), type: 'jpeg', quality: 88 }); await p.close();
  }
  await b.close();
})();
