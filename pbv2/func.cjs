const { chromium } = require('playwright');
const assert = require('assert');
const BASE = 'http://localhost:8765/';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, permissions: ['clipboard-read', 'clipboard-write'] });
  const p = await ctx.newPage();
  const out = [];
  // 1. copy
  await p.goto(BASE + 'steps.html#s0-managed', { waitUntil: 'networkidle' });
  const fig = p.locator('#s0-managed figure.code').first();
  await fig.locator('.copy').click();
  const clip = await p.evaluate(() => navigator.clipboard.readText());
  const expected = await fig.locator('pre code').evaluate(e => e.textContent);
  assert.strictEqual(clip, expected); JSON.parse(clip);
  out.push('copy json: ok, ' + clip.length + ' chars, button=' + await fig.locator('.copy').textContent());
  // bash copy strips "$ "
  const sh = p.locator('#s2-worktree figure.code').first();
  await sh.scrollIntoViewIfNeeded(); await sh.locator('.copy').click();
  const clip2 = await p.evaluate(() => navigator.clipboard.readText());
  assert.ok(clip2.startsWith('git worktree add') && !/^\$ /m.test(clip2));
  out.push('copy bash: ok, prompt stripped: ' + JSON.stringify(clip2.split('\n')[0]));
  // 2. checkboxes: id == data-id, persist
  const mism = await p.evaluate(() => Array.from(document.querySelectorAll('li.it')).filter(li => li.id !== li.querySelector('input').dataset.id).length);
  assert.strictEqual(mism, 0);
  const n = await p.locator('li.it').count();
  await p.locator('#s0-owner > input').check();
  await p.locator('#s0-sso > input').check();
  out.push('count after 2 checks: ' + await p.locator('#s0-access .cnt').textContent());
  await p.reload({ waitUntil: 'networkidle' });
  assert.ok(await p.locator('#s0-owner > input').isChecked() && await p.locator('#s0-sso > input').isChecked());
  assert.ok(!(await p.locator('#s0-plan > input').isChecked()));
  out.push(`checkboxes: ${n} items on steps, persisted after reload, counter=` + await p.locator('#s0-access .cnt').textContent());
  // fields on steps
  await p.locator('input[data-field="s2-size"]').fill('350');
  // 3. fields on 30 days
  await p.goto(BASE + '30-days.html', { waitUntil: 'networkidle' });
  await p.locator('input[data-field="g-cfr-t"]').fill('15%');
  await p.locator('input[data-field="d-final"]').fill('2026-12-28');
  await p.locator('#w1-team > input').check();
  await p.reload({ waitUntil: 'networkidle' });
  assert.strictEqual(await p.locator('input[data-field="g-cfr-t"]').inputValue(), '15%');
  assert.strictEqual(await p.locator('input[data-field="d-final"]').inputValue(), '2026-12-28');
  out.push('fields: persisted after reload; week-1 counter=' + await p.locator('#week-1 .cnt').textContent() + '; fields on page=' + await p.locator('input[data-field]').count());
  // state on another page untouched
  await p.goto(BASE + 'steps.html', { waitUntil: 'networkidle' });
  assert.strictEqual(await p.locator('input[data-field="s2-size"]').inputValue(), '350');
  // 4. reset
  p.once('dialog', d => d.accept());
  await p.locator('[data-reset]').click();
  assert.ok(!(await p.locator('#s0-owner > input').isChecked()));
  await p.goto(BASE + '30-days.html', { waitUntil: 'networkidle' });
  assert.strictEqual(await p.locator('input[data-field="g-cfr-t"]').inputValue(), '15%');
  out.push('reset: clears current page only');
  // 5. anchors resolve + toc highlight
  await p.goto(BASE + 'workflows.html', { waitUntil: 'networkidle' });
  const dn = await p.locator('details').count(); const dclosed = await p.locator('details:not([open])').count();
  await p.emulateMedia({ media: 'print' }); await p.waitForTimeout(100);
  const dprint = await p.locator('details:not([open])').count(); await p.emulateMedia({ media: 'screen' });
  out.push(`details on workflows: ${dn}, closed on screen: ${dclosed}, closed in print: ${dprint}`); assert.strictEqual(dprint, 0);
  await p.goto(BASE + 'steps.html#s3-mutation', { waitUntil: 'networkidle' });
  const top = await p.locator('#s3-mutation').evaluate(e => e.getBoundingClientRect().top);
  assert.ok(top >= 40 && top < 200, 'anchor top ' + top);
  out.push('anchor #s3-mutation top=' + Math.round(top) + ', toc active=' + await p.locator('.toc a.on').first().textContent());
  // 6. print: nothing hidden that matters
  await p.emulateMedia({ media: 'print' });
  const pr = await p.evaluate(() => ({
    side: getComputedStyle(document.querySelector('.side')).display,
    copy: getComputedStyle(document.querySelector('.copy')).display,
    preWrap: getComputedStyle(document.querySelector('.code pre')).whiteSpace,
    details: document.querySelectorAll('details').length, detailsClosed: document.querySelectorAll('details:not([open])').length,
    svgs: Array.from(document.querySelectorAll('svg.dg')).map(s => Math.round(s.getBoundingClientRect().width) + '/' + Math.round(s.closest('.dg-scroll').getBoundingClientRect().width)),
  }));
  out.push('print: ' + JSON.stringify(pr));
  console.log(out.join('\n'));
  await b.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
