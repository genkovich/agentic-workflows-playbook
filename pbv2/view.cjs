// viewport screenshots at anchors: node view.cjs page.html width name anchor1 anchor2 ...
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [pg, width, name, ...anchors] = process.argv.slice(2);
  const w = parseInt(width, 10);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: w, height: w < 600 ? 844 : 1000 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  for (const a of anchors) {
    await p.goto('http://localhost:8765/' + pg + '#' + a, { waitUntil: 'networkidle' });
    await p.waitForTimeout(150);
    const f = path.resolve(__dirname, '..', 'playbook-shots-v2', `${name}-${a}.png`);
    await p.screenshot({ path: f });
    console.log(f);
  }
  await b.close();
})();
