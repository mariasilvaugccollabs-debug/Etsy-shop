// node render2.js [filter]  -> work2/raw/<id>.png (transparent; papers opaque)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const work = path.join(__dirname, process.env.WORK || 'work2'); const only = process.argv[2];
(async () => {
  const meta = JSON.parse(fs.readFileSync(path.join(work, 'items.json')));
  const b = await chromium.launch(); const pgs = {};
  fs.mkdirSync(path.join(work, 'raw'), { recursive: true });
  for (const m of meta) {
    if (only && !m.id.includes(only)) continue;
    const pad = m.kind === 'paper' ? 0 : 30;
    const key = `${m.w}x${m.h}s${m.scale}`;
    if (!pgs[key]) pgs[key] = await b.newPage({ viewport: { width: m.w + pad, height: m.h + pad }, deviceScaleFactor: m.scale });
    const pg = pgs[key];
    await pg.goto('file://' + path.join(work, 'items', m.id + '.html'));
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(50);
    await pg.screenshot({ path: path.join(work, 'raw', m.id + '.png'), omitBackground: m.kind !== 'paper',
      clip: { x: 0, y: 0, width: m.w + pad, height: m.h + pad } });
  }
  await b.close();
})();
