(function () {
  var KEY = 'agentic-playbook:v2';
  var state = { c: {}, f: {} };
  try {
    var raw = JSON.parse(localStorage.getItem(KEY) || '{}') || {};
    state.c = raw.c || {};
    state.f = raw.f || {};
  } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  // checkboxes: data-id збігається з якорем пункту
  var boxes = all('input[type=checkbox][data-id]');
  boxes.forEach(function (b) {
    b.checked = !!state.c[b.dataset.id];
    b.addEventListener('change', function () {
      if (b.checked) state.c[b.dataset.id] = 1; else delete state.c[b.dataset.id];
      save(); counts();
    });
  });
  function counts() {
    all('[data-count]').forEach(function (el) {
      var root = document.getElementById(el.dataset.count);
      if (!root) return;
      var list = all('input[type=checkbox][data-id]', root);
      var done = list.filter(function (x) { return x.checked; }).length;
      el.textContent = done + '/' + list.length;
      el.classList.toggle('all', list.length > 0 && done === list.length);
    });
  }
  counts();

  // поля порогів
  var fields = all('input[data-field]');
  fields.forEach(function (f) {
    if (state.f[f.dataset.field] != null) f.value = state.f[f.dataset.field];
    f.addEventListener('input', function () {
      if (f.value) state.f[f.dataset.field] = f.value; else delete state.f[f.dataset.field];
      save();
    });
  });

  var reset = document.querySelector('[data-reset]');
  if (reset) reset.addEventListener('click', function () {
    if (!window.confirm('Зняти позначки й очистити поля на цій сторінці?')) return;
    boxes.forEach(function (b) { b.checked = false; delete state.c[b.dataset.id]; });
    fields.forEach(function (f) { f.value = ''; delete state.f[f.dataset.field]; });
    save(); counts();
  });
  var pr = document.querySelector('[data-print]');
  if (pr) pr.addEventListener('click', function () { window.print(); });

  // copy
  function copyText(t) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t);
    return new Promise(function (res, rej) {
      var ta = document.createElement('textarea');
      ta.value = t; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy') ? res() : rej(); } catch (e) { rej(e); }
      document.body.removeChild(ta);
    });
  }
  all('.code .copy').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var codeEl = btn.closest('.code').querySelector('pre code');
      var t = codeEl.textContent.split('\n').map(function (l) {
        return codeEl.dataset.lang === 'bash' ? l.replace(/^(\s*)\$ /, '$1') : l;
      }).join('\n');
      copyText(t).then(function () {
        btn.textContent = 'copied'; btn.classList.add('ok');
        setTimeout(function () { btn.textContent = 'copy'; btn.classList.remove('ok'); }, 1400);
      }, function () { btn.textContent = 'ctrl+c'; });
    });
  });

  // details: відкрити для друку і коли якір веде всередину
  function openAll() { all('details').forEach(function (d) { d.open = true; }); }
  window.addEventListener('beforeprint', openAll);
  if (window.matchMedia) {
    var mq = window.matchMedia('print');
    var onmq = function (e) { if (e.matches) openAll(); };
    if (mq.addEventListener) mq.addEventListener('change', onmq); else if (mq.addListener) mq.addListener(onmq);
    if (mq.matches) openAll();
  }
  function openHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    var d = el && el.closest('details');
    if (d && !d.open) { d.open = true; el.scrollIntoView(); }
  }
  window.addEventListener('hashchange', openHash); openHash();

  // scrollspy
  var links = all('.toc a');
  if ('IntersectionObserver' in window && links.length) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var cur = null;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var a = map[e.target.id];
        if (!a) return;
        if (cur) cur.classList.remove('on');
        cur = a; a.classList.add('on');
        if (a.scrollIntoView && window.matchMedia('(min-width:901px)').matches) a.scrollIntoView({ block: 'nearest' });
      });
    }, { rootMargin: '-48px 0px -75% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }
})();
