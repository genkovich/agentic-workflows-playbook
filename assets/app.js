(function () {
  var KEY = 'agentic-playbook:v1';
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { state = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }

  var boxes = Array.prototype.slice.call(document.querySelectorAll('input[type=checkbox][data-id]'));
  boxes.forEach(function (b) {
    b.checked = !!state[b.dataset.id];
    b.addEventListener('change', function () {
      if (b.checked) state[b.dataset.id] = 1; else delete state[b.dataset.id];
      save(); refresh();
    });
  });

  function count(root) {
    var all = root.querySelectorAll('input[type=checkbox][data-id]');
    var done = 0;
    for (var i = 0; i < all.length; i++) if (all[i].checked) done++;
    return [done, all.length];
  }
  function refresh() {
    document.querySelectorAll('[data-count]').forEach(function (el) {
      var root = document.getElementById(el.dataset.count);
      if (!root) return;
      var c = count(root);
      el.textContent = c[0] + ' / ' + c[1];
      var chip = el.closest('.chip');
      if (chip) chip.classList.toggle('done', c[1] > 0 && c[0] === c[1]);
    });
    document.querySelectorAll('[data-bar]').forEach(function (el) {
      var root = document.getElementById(el.dataset.bar);
      if (!root) return;
      var c = count(root);
      el.style.width = (c[1] ? Math.round(100 * c[0] / c[1]) : 0) + '%';
    });
  }
  refresh();

  var reset = document.querySelector('[data-reset]');
  if (reset) reset.addEventListener('click', function () {
    if (!window.confirm('Зняти всі позначки на цій сторінці?')) return;
    boxes.forEach(function (b) { b.checked = false; delete state[b.dataset.id]; });
    save(); refresh();
  });
  var pr = document.querySelector('[data-print]');
  if (pr) pr.addEventListener('click', function () { window.print(); });

  // Висота вбудованих діаграм: підганяємо iframe під сам рисунок (той самий origin).
  function fit(frame) {
    try {
      var doc = frame.contentDocument;
      var svg = doc && doc.querySelector('.diagram-container svg');
      if (!svg) return;
      var r = svg.getBoundingClientRect();
      if (r.height > 40) {
        frame.style.aspectRatio = 'auto';
        frame.style.height = Math.ceil(r.bottom + 10) + 'px';
      }
    } catch (e) {}
  }
  var frames = Array.prototype.slice.call(document.querySelectorAll('.diagram iframe'));
  frames.forEach(function (f) {
    f.addEventListener('load', function () { fit(f); setTimeout(function () { fit(f); }, 400); });
    if (f.contentDocument && f.contentDocument.readyState === 'complete') fit(f);
  });
  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { frames.forEach(function (f) { f.style.height = ''; f.style.aspectRatio = ''; fit(f); }); }, 150);
  });
})();
