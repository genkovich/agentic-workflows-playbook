const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const OUT = path.resolve(__dirname, '..', 'playbook-shots-v2');
const BASE = 'http://localhost:8765/';
const PAGES = ['index', 'workflows', 'steps', '30-days', 'buy', 'templates', 'threats'];
(async () => {
  const b = await chromium.launch();
  const log = [];
  for (const [w, tag] of [[1440, 'desktop'], [390, 'mobile']]) {
    const ctx = await b.newContext({ viewport: { width: w, height: w < 600 ? 844 : 900 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', e => errs.push(String(e)));
    for (const pg of PAGES) {
      await p.goto(BASE + pg + '.html', { waitUntil: 'networkidle' });
      await p.screenshot({ path: path.join(OUT, `${pg}-${tag}.png`), fullPage: true });
      const ov = await p.evaluate(() => Array.from(document.querySelectorAll('.pl section, .pl section *')).filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline').map(e => e.className + ':' + e.textContent.slice(0, 30)));
      if (ov.length) log.push('PL-OVERFLOW ' + pg + '-' + tag + ' ' + ov.join(' | '));
      const plw = await p.evaluate(() => Array.from(document.querySelectorAll('.pl-scroll')).filter(e => e.scrollWidth > e.clientWidth + 1).length);
      if (plw) log.push('PL-SCROLLS ' + pg + '-' + tag + ' ' + plw);
      const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: document.documentElement.scrollHeight }));
      log.push(`${pg}-${tag} sw=${m.sw} cw=${m.cw} h=${m.h}${m.sw > m.cw ? ' OVERFLOW' : ''}`);
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
      const ids = await p.evaluate(() => Array.from(document.querySelectorAll('figure.dgf')).map(f => f.id));
      for (const id of ids) {
        const el = p.locator('#' + id);
        await el.scrollIntoViewIfNeeded();
        await el.screenshot({ path: path.join(OUT, `diagram-${id.replace('dg-', '')}-${tag}.png`) });
      }
    }
    if (errs.length) log.push('CONSOLE ERRORS ' + tag + ': ' + errs.join(' | '));
    await ctx.close();
  }
  // diagrams large (2x) for close reading
  const ctx2 = await b.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2 });
  const p2 = await ctx2.newPage();
  for (const pg of ['workflows', 'steps']) {
    await p2.goto(BASE + pg + '.html', { waitUntil: 'networkidle' });
    await p2.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    const ids = await p2.evaluate(() => Array.from(document.querySelectorAll('figure.dgf')).map(f => f.id));
    for (const id of ids) await p2.locator('#' + id).screenshot({ path: path.join(OUT, `diagram-${id.replace('dg-', '')}-2x.png`) });
  }
  await ctx2.close();
  // print
  const ctx3 = await b.newContext({ viewport: { width: 1100, height: 900 } });
  const p3 = await ctx3.newPage();
  for (const pg of PAGES) {
    await p3.goto(BASE + pg + '.html', { waitUntil: 'networkidle' });
    await p3.emulateMedia({ media: 'print' });
    await p3.pdf({ path: path.join(OUT, `print-${pg}.pdf`), format: 'A4', printBackground: true });
  }
  await p3.goto(BASE + 'workflows.html'); await p3.emulateMedia({ media: 'print' });
  await p3.setViewportSize({ width: 794, height: 1123 });
  await p3.screenshot({ path: path.join(OUT, 'print-workflows-page1.png') });
  await p3.goto(BASE + 'steps.html#s1-guard'); await p3.emulateMedia({ media: 'print' }); await p3.waitForTimeout(150);
  await p3.locator('#s1-guard').screenshot({ path: path.join(OUT, 'print-steps-item.png') });
  await ctx3.close();
  // dark
  const ctx4 = await b.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'dark' });
  const p4 = await ctx4.newPage();
  await p4.goto(BASE + 'steps.html#dg-pr', { waitUntil: 'networkidle' });
  await p4.screenshot({ path: path.join(OUT, 'dark-steps.png') });
  await ctx4.close();
  fs.writeFileSync(path.join(OUT, 'shots.log'), log.join('\n') + '\n');
  console.log(log.filter(l => /OVERFLOW|ERROR|PL-/.test(l)).join('\n') || 'no overflow, no console errors');
  await b.close();
})();
