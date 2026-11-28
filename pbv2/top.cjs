const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 390, height: 700 } })).newPage();
for (const pg of ['index','workflows','steps','30-days','buy','templates','threats']) { await p.goto('http://localhost:8765/' + pg + '.html', { waitUntil: 'networkidle' }); await p.screenshot({ path: path.resolve(__dirname, '..', 'playbook-shots-v2', `mobile-top-${pg}.png`) }); }
await b.close(); })();
