const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const work = path.join(__dirname, 'work'); const only = process.argv[2];
(async () => {
  const meta = JSON.parse(fs.readFileSync(path.join(work, 'items.json')));
  const b = await chromium.launch();
  const pgs = {};
  for (const m of meta) {
    if (only && !m.id.includes(only)) continue;
    const scale = m.kind === 'illus' ? 15 : 6;
    const key = m.w + 'x' + m.h + 's' + scale;
    if (!pgs[key]) pgs[key] = await b.newPage({ viewport: { width: m.w + 40, height: m.h + 40 }, deviceScaleFactor: scale });
    const pg = pgs[key];
    await pg.goto('file://' + path.join(work, 'items', m.id + '.html'));
    await pg.evaluate(() => document.fonts.ready);
    fs.mkdirSync(path.join(work, 'raw'), { recursive: true });
    await pg.screenshot({ path: path.join(work, 'raw', m.id + '.png'), omitBackground: true, clip: { x: 0, y: 0, width: m.w + 40, height: m.h + 40 } });
  }
  await b.close();
})();
