const { chromium } = require('playwright');
const path = require('path');
const OUT = path.resolve(__dirname, '..', 'playbook-shots-v2');
const BASE = 'http://localhost:8765/';
// usage: node shot.cjs page.html [selector] [name] [width]
(async () => {
  const [pg, sel, name, width] = process.argv.slice(2);
  const b = await chromium.launch();
  const w = parseInt(width || '1440', 10);
  const ctx = await b.newContext({ viewport: { width: w, height: w < 600 ? 844 : 900 }, deviceScaleFactor: w < 600 ? 2 : 1 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto(BASE + pg, { waitUntil: 'networkidle' });
  const file = path.join(OUT, (name || pg.replace('.html', '')) + '.png');
  if (sel && sel !== '-') {
    const el = p.locator(sel).first();
    await el.scrollIntoViewIfNeeded();
    await el.screenshot({ path: file });
  } else {
    await p.screenshot({ path: file, fullPage: true });
  }
  const ov = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
  console.log(file, JSON.stringify(ov), errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
  await b.close();
})();
