const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
  await p.goto('http://localhost:8765/' + process.argv[2]);
  const r = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('body *').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.right > 392 && !el.closest('.dg-scroll, .tw, pre, .pages, .toc')) out.push(el.tagName + '.' + el.className + ' ' + Math.round(r.right) + ' ' + (el.id || ''));
    });
    return out.slice(0, 15);
  });
  console.log(r.join('\n'));
  await b.close();
})();
