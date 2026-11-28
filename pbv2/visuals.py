"""Ілюстрації для workflows.html: карта workflow, дерево файлів, мок PR, git-граф, графік canary, матриця доступу.
Усе inline HTML/SVG, кольори з тих самих CSS-змінних. Мок-дані позначені як приклад."""
from lib import esc, inl
from diagrams import tw

EX = '<span class="ex">приклад</span>'


def _fig(i, title, body, example=True, cls=""):
    return (f'<figure class="dgf vis {cls}" id="{i}"><figcaption><b>{esc(title)}</b>{EX if example else ""}</figcaption>'
            f'<div class="vis-b">{body}</div></figure>')


class Svg:
    """SVG з перевіркою, що текст не виходить за полотно."""

    def __init__(self, aid, w, h, title):
        self.aid, self.w, self.h = aid, w, h
        self.o = [f'<svg class="dg" id="{aid}-svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">']

    def t(self, x, y, s, cls="mg", anchor="start", mono=True, size=11):
        wd = tw(s, mono, size)
        x0 = x if anchor == "start" else x - wd if anchor == "end" else x - wd / 2
        if x0 < 0 or x0 + wd > self.w:
            print("OVERFLOW", self.aid, repr(s), round(x0), round(x0 + wd), self.w)
        self.o.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>')

    def raw(self, s):
        self.o.append(s)

    def done(self):
        return "".join(self.o) + "</svg>"


# ---------- вступ: карта чотирьох workflow ----------
def wfmap(rows):
    """rows: [(anchor, title, io, spec)]. Клітинка = етап, колір = хто веде, позначка = гейт на виході."""
    o = ['<nav class="wfmap" aria-label="Карта workflow">']
    for anchor, title, io, spec in rows:
        steps = spec["steps"]
        cells = []
        for k, st in enumerate(spec["stages"]):
            gates = [steps[i]["gate"] for i in st["steps"] if steps[i].get("gate")]
            marks = "".join(f'<i class="mk mk-{g}" title="{"гейт людини" if g == "human" else "автоматичний гейт"}"></i>' for g in gates)
            if len(st["t"]) > 15:
                print("OVERFLOW", "wfmap", repr(st["t"]), len(st["t"]), 15)
            cells.append(f'<span class="c c-{st["kind"]}"><em>{k + 1:02d}</em>{esc(st["t"])}{marks}</span>')
        o.append(f'<a href="#{anchor}"><span class="h"><b>{esc(title)}</b><small>{esc(io)}</small></span>'
                 f'<span class="cs">{"".join(cells)}</span></a>')
    o.append('<div class="wfmap-k"><span><i class="k-ag"></i>веде агент</span><span><i class="k-hu"></i>веде людина</span>'
             '<span><i class="k-sy"></i>GitHub і CI</span><span><i class="mk mk-human"></i>гейт людини</span>'
             '<span><i class="mk mk-auto"></i>автоматичний гейт</span></div></nav>')
    return "".join(o)


# ---------- фіча: дерево файлів ----------
def filetree(i, title, root, items):
    """items: [(depth, name, cmd, kind)] kind: 'd' тека, 'f' файл. cmd: команда, що створює файл."""
    rows = [f'<li class="d0"><span class="nm dir">{esc(root)}</span></li>']
    n = 0
    for depth, name, cmd, kind in items:
        tag = f'<span class="by"><code>{esc(cmd)}</code></span>' if cmd else ""
        if len(name) + depth * 2 > 26 or len(cmd) > 16:
            print("OVERFLOW", i, repr(name), repr(cmd))
        rows.append(f'<li class="d{depth}"><span class="nm {"dir" if kind == "d" else "file"}">{esc(name)}</span>{tag}</li>')
    return _fig(i, title, f'<ul class="ftree">{"".join(rows)}</ul>', example=False, cls="vis-tree")


# ---------- фіча: мок PR ----------
def prmock(i):
    checks = ["lint", "test", "build", "secret-scan", "pr-size"]
    ch = "".join(f'<li><i class="ok">✓</i><code>{c}</code><span>required</span></li>' for c in checks)
    body = f'''<div class="pr">
<div class="pr-h"><span class="pr-st">Open</span><b>checkout-discounts: знижки в кошику</b><small>#412 · sdd/checkout-discounts → main · 14 комітів</small></div>
<div class="pr-g">
<div class="pr-c"><div class="pr-t">Checks</div><ul class="pr-ch">{ch}</ul><div class="pr-n"><span class="g g-a">auto</span> ruleset не дає злити, доки хоч один червоний</div></div>
<div class="pr-c"><div class="pr-t">AI-ревʼюер · Comment</div><div class="pr-cm"><code>src/cart/discount.ts:88</code><p>Знижка рахується до податку, а критерій AC-3 у spec.md каже після. Перевірте порядок.</p></div><div class="pr-n">коментар без approve: merge від нього не залежить</div></div>
<div class="pr-c"><div class="pr-t">Review</div><div class="pr-rv"><span class="who">@olena</span><span class="g g-h">людина</span><span class="btn">Approve</span></div><div class="pr-rv off"><span class="who">@author</span><span class="na">не може схвалити свій PR</span></div><div class="pr-mg">Merge pull request</div><div class="pr-n">кнопка активна після approve не від автора</div></div>
</div></div>'''
    return _fig(i, "що бачить людина в PR перед merge", body, cls="vis-pr")


# ---------- баг: git-граф ----------
def gitgraph(i):
    W, H = 760, 196
    s = Svg(i, W, H, "git-граф фікса: коміт з тестом червоний у CI, коміт з фіксом зелений")
    ym, yb = 46, 118
    xs = [60, 170, 330, 500, 640]
    s.raw(f'<line x1="24" y1="{ym}" x2="{W - 24}" y2="{ym}" class="gl"/>')
    s.raw(f'<path d="M{xs[1]} {ym} C {xs[1] + 50} {ym}, {xs[1] + 30} {yb}, {xs[2] - 80} {yb} L {xs[3] + 76} {yb} C {xs[4] - 20} {yb}, {xs[4] - 50} {ym}, {xs[4]} {ym}" class="gl gl-b" fill="none"/>')
    s.t(24, ym + 20, "main", "gt-l")
    s.t(xs[1] + 36, yb + 20, "fix/billing-142", "gt-l")
    for x, lab in [(xs[0], "v1.4.0"), (xs[1], "a41c9e")]:
        s.raw(f'<circle cx="{x}" cy="{ym}" r="6" class="gc"/>')
        s.t(x, ym - 14, lab, "nt", "middle")
    # коміт 1: тільки тест
    s.raw(f'<circle cx="{xs[2]}" cy="{yb}" r="7" class="gc gc-err"/>')
    s.t(xs[2], yb - 16, "test: reproduce #142", "mg", "middle")
    s.raw(f'<rect x="{xs[2] - 58}" y="{yb + 40}" width="116" height="20" rx="3" class="gb gb-err"/>')
    s.t(xs[2], yb + 54, "✗ CI test: FAILED", "gb-t err", "middle", size=10.5)
    s.t(xs[2], yb + 74, "доказ: тест ловить баг", "nt", "middle", mono=False, size=10.5)
    # коміт 2: фікс
    s.raw(f'<circle cx="{xs[3]}" cy="{yb}" r="7" class="gc gc-ok"/>')
    s.t(xs[3], yb - 16, "fix: tax cache TTL", "mg", "middle")
    s.raw(f'<rect x="{xs[3] - 62}" y="{yb + 40}" width="124" height="20" rx="3" class="gb gb-ok"/>')
    s.t(xs[3], yb + 54, "✓ required checks", "gb-t ok", "middle", size=10.5)
    s.t(xs[3], yb + 74, "той самий тест зелений", "nt", "middle", mono=False, size=10.5)
    # merge
    s.raw(f'<circle cx="{xs[4]}" cy="{ym}" r="7" class="gc gc-m"/>')
    s.raw(f'<rect x="{xs[4] - 52}" y="{ym + 16}" width="104" height="22" class="gate gate-human"/>')
    s.t(xs[4], ym + 31, "ЛЮДИНА merge", "gate-t gate-t-human", "middle", size=10.5)
    s.t(xs[4], ym - 14, "merge #143", "nt", "middle")
    return _fig(i, "історія фікса в git: два коміти, два прогони CI", f'<div class="dg-scroll">{s.done()}</div>', cls="vis-git")


# ---------- реліз: canary ----------
def canary(i):
    W, H = 760, 292
    s = Svg(i, W, H, "canary-розкатка: частка трафіку і частка помилок у часі, точка рішення")
    x0, x1 = 56, W - 170
    tb, tt = 132, 34      # панель трафіку
    eb, et = 226, 168     # панель помилок

    def X(m):
        return x0 + (x1 - x0) * m / 60

    def Y(p):
        return tb - (tb - tt) * p / 100

    def E(e):
        return eb - (eb - et) * e / 2.0

    s.t(x0, 18, "трафік на v1.4.0", "gt-l")
    for p in (0, 25, 50, 100):
        s.raw(f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" class="grid"/>')
        s.t(x0 - 8, Y(p) + 4, f"{p}%", "nt", "end")
    plan = [(0, 5), (15, 5), (15, 25), (30, 25), (30, 50), (45, 50), (45, 100), (60, 100)]
    s.raw('<path d="M' + " L".join(f"{X(m):.1f} {Y(p):.1f}" for m, p in plan) + '" class="cv cv-plan" fill="none"/>')
    fact = [(0, 5), (15, 5), (15, 25), (24, 25)]
    s.raw('<path d="M' + " L".join(f"{X(m):.1f} {Y(p):.1f}" for m, p in fact) + f' L{X(24):.1f} {tb} L{X(0):.1f} {tb} Z" class="cv-area"/>')
    s.raw('<path d="M' + " L".join(f"{X(m):.1f} {Y(p):.1f}" for m, p in fact) + '" class="cv cv-fact" fill="none"/>')
    s.raw(f'<path d="M{X(24):.1f} {Y(25):.1f} L{X(24):.1f} {Y(0):.1f} L{X(60):.1f} {Y(0):.1f}" class="cv cv-rb" fill="none"/>')
    s.t(x1 + 8, Y(100) + 4, "план: 5, 25, 50, 100%", "nt")
    s.t(x1 + 8, Y(0) + 4, "факт: відкат на v1.3.0", "mg err")
    s.t(X(7.5), Y(5) - 6, "5%", "nt", "middle")
    s.t(X(19.5), Y(25) - 6, "25%", "nt", "middle")
    # панель помилок
    s.t(x0, et - 12, "error rate", "gt-l")
    for e in (0, 1, 2):
        s.raw(f'<line x1="{x0}" y1="{E(e):.1f}" x2="{x1}" y2="{E(e):.1f}" class="grid"/>')
        s.t(x0 - 8, E(e) + 4, f"{e}%", "nt", "end")
    s.raw(f'<line x1="{x0}" y1="{E(1):.1f}" x2="{x1}" y2="{E(1):.1f}" class="thr"/>')
    s.t(x1 + 8, E(1) + 4, "поріг з runbook: 1%", "mg err")
    er = [(0, 0.2), (6, 0.25), (12, 0.2), (15, 0.3), (18, 0.6), (21, 0.95), (24, 1.4), (27, 0.9), (31, 0.3), (40, 0.2), (60, 0.2)]
    s.raw('<path d="M' + " L".join(f"{X(m):.1f} {E(e):.1f}" for m, e in er) + '" class="cv cv-err" fill="none"/>')
    for m in (0, 15, 30, 45, 60):
        s.t(X(m), eb + 16, f"{m} хв", "nt", "middle", mono=False, size=10.5)
    # точка рішення через обидві панелі
    xd = X(24)
    s.raw(f'<line x1="{xd:.1f}" y1="{tt - 8}" x2="{xd:.1f}" y2="{eb}" class="dec"/>')
    s.raw(f'<circle cx="{xd:.1f}" cy="{E(1.4):.1f}" r="4.5" class="gc gc-err"/>')
    s.t(xd + 9, E(1.4) + 1, "1,4%: агент шле звіт", "nt")
    s.raw(f'<rect x="{xd - 86:.1f}" y="{eb + 28}" width="172" height="22" class="gate gate-human"/>')
    s.t(xd, eb + 43, "ЛЮДИНА rollback або fix", "gate-t gate-t-human", "middle", size=10.5)
    return _fig(i, "canary: агент стежить за порогом, рішення за людиною", f'<div class="dg-scroll">{s.done()}</div>', cls="vis-canary")


# ---------- легасі: хто що бачить ----------
def access(i):
    rows = [
        ("src/legacy/", "старий модуль", ("r", "читає"), ("x", "deny Read")),
        ("docs/spikes/*.md", "висновки з доказами", ("w", "пише"), ("r", "читає")),
        ("docs/refactor/PLAN.md", "план і «не чіпаємо»", ("w", "пише"), ("r", "читає")),
        ("tests/legacy/", "тести на поточну поведінку", ("w", "пише"), ("r", "запускає")),
        ("src/billing/", "новий код", ("x", "не чіпає"), ("w", "пише")),
    ]
    sym = {"r": "○", "w": "●", "x": "✕"}
    tr = []
    for path, what, a, b in rows:
        if len(path) > 22:
            print("OVERFLOW", i, repr(path))
        tr.append(f'<tr><td><code>{esc(path)}</code><small>{esc(what)}</small></td>'
                  + "".join(f'<td class="ac ac-{k}"><i>{sym[k]}</i>{esc(t)}</td>' for k, t in (a, b)) + "</tr>")
    body = ('<table class="acc"><thead><tr><th></th><th><span class="who-a">Агент-розвідник</span><small>plan mode, без правок</small></th>'
            '<th><span class="who-a">Агент-виконавець</span><small>нова сесія, свій worktree</small></th></tr></thead>'
            f'<tbody>{"".join(tr)}</tbody></table>')
    return _fig(i, "дві сесії, різний доступ: виконавець не бачить старого коду", body, example=False, cls="vis-acc")
