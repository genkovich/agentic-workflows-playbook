"""Генератор статичних сторінок роздатки. Сам сайт без збірки: на виході звичайні html."""
import html
import re
import textwrap

from urls import U

CHECKED = "28.11.2026"
PAGES = [
    ("index.html", "Огляд"),
    ("workflows.html", "4 workflow"),
    ("steps.html", "Кроки 0-4"),
    ("30-days.html", "30 днів"),
    ("buy.html", "Плани і доступ"),
    ("templates.html", "Шаблони"),
    ("threats.html", "Модель загроз"),
]


class Ctx:
    refs = []
    toc = []
    ids = set()


def esc(s):
    return html.escape(s, quote=False)


# ---------- inline markup ----------
def ref(url):
    if url not in Ctx.refs:
        Ctx.refs.append(url)
    n = Ctx.refs.index(url) + 1
    return f'<sup class="ref"><a href="#ref-{n}" title="{html.escape(url)}">{n}</a></sup>'


def inl(s):
    stash = []

    def keep(h):
        stash.append(h)
        return f"\x00{len(stash) - 1}\x00"

    s = re.sub(r"\x02(.*?)\x03", lambda m: keep(m.group(1)), s)
    s = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{esc(m.group(1))}</code>"), s)
    s = re.sub(r"\{\{([^}]+)\}\}", lambda m: keep("".join(ref(u.strip()) for u in m.group(1).split(" , "))), s)
    s = re.sub(r"\[\[([a-z0-9_, ]+)\]\]", lambda m: keep("".join(ref(U[k.strip()]) for k in m.group(1).split(","))), s)

    def link(m):
        t, u = m.group(1), m.group(2)
        ext = u.startswith("http")
        attr = ' target="_blank" rel="noopener"' if ext else ""
        return keep(f'<a href="{html.escape(u)}"{attr}>') + t + keep("</a>")

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = esc(s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], s)
    return s


# ---------- code highlight ----------
def _hl_line(lang, line):
    out = []
    pos = 0
    if lang in ("bash", "sh", "yaml", "yml", "toml", "python", "ini", "text", "gitignore", "codeowners", "dockerfile", "makefile"):
        cmt = r"(?:(?<=\s)|^)#.*$"
    elif lang in ("ts", "js", "jsonc"):
        cmt = r"//.*$"
    else:
        cmt = r"(?!x)x"
    if lang == "text":
        strs = r"(?!x)x"
    else:
        strs = r'"(?:\\.|[^"\\])*"|\'(?:[^\'\\]|\\.)*\''
    rx = re.compile(f"(?P<c>{cmt})|(?P<s>{strs})")
    key = None
    if lang in ("yaml", "yml"):
        m = re.match(r"^(\s*(?:-\s+)?)([A-Za-z_][\w.\-/]*)(:)(?=\s|$)", line)
        if m:
            out.append(esc(m.group(1)) + f'<span class="k">{esc(m.group(2))}</span>' + m.group(3))
            pos = m.end()
    elif lang == "toml":
        m = re.match(r"^(\s*)(\[\[?[^\]]+\]\]?)\s*$", line)
        if m:
            return esc(m.group(1)) + f'<span class="h">{esc(m.group(2))}</span>'
        m = re.match(r"^(\s*)([A-Za-z_][\w.\-]*)(\s*=)", line)
        if m:
            out.append(esc(m.group(1)) + f'<span class="k">{esc(m.group(2))}</span>' + esc(m.group(3)))
            pos = m.end()
    elif lang in ("md", "markdown"):
        if re.match(r"^#{1,6} ", line):
            return f'<span class="h">{esc(line)}</span>'
        if re.match(r"^<!--.*-->$", line.strip()):
            return f'<span class="c">{esc(line)}</span>'
        return esc(line)
    elif lang in ("bash", "sh"):
        m = re.match(r"^(\s*)(\$ )", line)
        if m:
            out.append(esc(m.group(1)) + '<span class="p">$ </span>')
            pos = m.end()
    for m in rx.finditer(line, pos):
        out.append(esc(line[pos:m.start()]))
        if m.group("c") is not None:
            out.append(f'<span class="c">{esc(m.group("c"))}</span>')
        else:
            tok = m.group("s")
            cls = "s"
            if lang in ("json", "jsonc") and re.match(r"\s*:", line[m.end():]):
                cls = "k"
            out.append(f'<span class="{cls}">{esc(tok)}</span>')
        pos = m.end()
    out.append(esc(line[pos:]))
    return "".join(out)


def code(lang, text, title=""):
    text = text.strip("\n")
    body = "\n".join(_hl_line(lang, ln) for ln in text.split("\n"))
    cap = f'<span class="lang">{esc(lang)}</span>'
    if title:
        cap += f'<span class="file">{inl(title)}</span>'
    return (
        f'<figure class="code"><figcaption>{cap}<button class="copy" type="button" aria-label="Копіювати код">copy</button></figcaption>'
        f'<pre tabindex="0"><code data-lang="{esc(lang)}">{body}</code></pre></figure>'
    )


# ---------- block markup ----------
def blocks(text):
    text = textwrap.dedent(text).strip("\n")
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"^```(\w+)?\s*(.*)$", ln)
        if m:
            lang, title = m.group(1) or "text", m.group(2).strip()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append(code(lang, "\n".join(buf), title))
            i = j + 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-+:?$", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append(table(rows[0], rows[1:]))
            continue
        if re.match(r"^(- |\d+\. )", ln):
            tag = "ul" if ln.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                    i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inl(x)}</li>" for x in items) + f"</{tag}>")
            continue
        m = re.match(r"^(!|i)> (.*)$", ln)
        if m:
            cls = "warn" if m.group(1) == "!" else "note"
            out.append(f'<p class="call {cls}">{inl(m.group(2))}</p>')
            i += 1
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(```|\||- |\d+\. |!> |i> )", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inl(' '.join(buf))}</p>")
    return "\n".join(out)


def table(head, rows, cls=""):
    th = "".join(f"<th>{inl(h)}</th>" for h in head)
    trs = []
    for r in rows:
        tds = []
        for c in r:
            c2 = c
            mark = ""
            if c2 in ("так", "ні", "частково", "окремо"):
                mark = {"так": "y", "ні": "n", "частково": "p", "окремо": "p"}[c2]
                tds.append(f'<td><span class="yn {mark}">{c2}</span></td>')
            else:
                tds.append(f"<td>{inl(c2)}</td>")
        trs.append("<tr>" + "".join(tds) + "</tr>")
    return f'<div class="tw"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


# ---------- components ----------
def _uid(i):
    assert i not in Ctx.ids, f"duplicate id {i}"
    Ctx.ids.add(i)
    return i


def h2(i, title, sub="", count=None):
    _uid(i)
    Ctx.toc.append((2, i, re.sub(r"`", "", title)))
    s = f'<p class="sub">{inl(sub)}</p>' if sub else ""
    cnt = f'<span class="cnt" data-count="{count}"></span>' if count else ""
    return f'<h2 id="{i}"><a class="anc" href="#{i}" aria-label="Посилання на розділ">#</a>{inl(title)}{cnt}</h2>{s}'


def h3(i, title, toc=True, count=None):
    _uid(i)
    if toc:
        Ctx.toc.append((3, i, re.sub(r"`", "", title)))
    cnt = f'<span class="cnt" data-count="{count}"></span>' if count else ""
    return f'<h3 id="{i}"><a class="anc" href="#{i}" aria-label="Посилання на розділ">#</a>{inl(title)}{cnt}</h3>'


ROLE_CLS = {
    "EM": "r-em", "Tech lead": "r-tl", "Platform": "r-pf", "Security": "r-sec", "IT": "r-it",
    "Dev": "r-dev", "Власник": "r-own", "Керівництво": "r-ex", "Команда": "r-dev",
}


def roles(rs):
    if not rs:
        return ""
    return "".join(f'<span class="role {ROLE_CLS.get(r, "")}">{esc(r)}</span>' for r in rs.split(", "))


def item(i, title, how="", check="", role="", done=""):
    """Пункт чекліста: дія + як + перевірка. id чекбокса = якір."""
    _uid(i)
    parts = [f'<li class="it" id="{i}"><input type="checkbox" data-id="{i}" aria-label="Зроблено">',
             '<div class="b">',
             f'<div class="t"><a class="anc" href="#{i}" aria-label="Посилання на пункт">#</a><span class="tt">{inl(title)}</span>{roles(role)}</div>']
    if how:
        parts.append(f'<div class="how"><span class="lbl">як</span><div class="c">{blocks(how)}</div></div>')
    if done:
        parts.append(f'<div class="ver done"><span class="lbl">готово</span><div class="c">{blocks(done)}</div></div>')
    if check:
        parts.append(f'<div class="ver"><span class="lbl">перевірка</span><div class="c">{blocks(check)}</div></div>')
    parts.append("</div></li>")
    return "\n".join(parts)


def citem(i, title, why="", role="", more="", extra=""):
    """Пункт чекліста одним рядком: дія, дрібне «навіщо», згорнуті деталі. id чекбокса = якір."""
    _uid(i)
    w = f'<p class="why">{inl(why)}{(" " + more) if more else ""}</p>' if (why or more) else ""
    return (f'<li class="it ck" id="{i}"><input type="checkbox" data-id="{i}" aria-label="Зроблено"><div class="b">'
            f'<div class="t"><a class="anc" href="#{i}" aria-label="Посилання на пункт">#</a><span class="tt">{inl(title)}</span>{roles(role)}</div>{w}{extra}</div></li>')


def tech(i, title, how, check=""):
    """Один технічний блок усередині «Як налаштувати», з власним якорем."""
    _uid(i)
    body = blocks(how) if how else ""
    if check:
        body += f'<div class="ver"><span class="lbl">перевірка</span><div class="c">{blocks(check)}</div></div>'
    return f'<section class="tb" id="{i}"><h4>{inl(title)}</h4>{body}</section>'


def howto(parts):
    return f'<details class="dt how-dt"><summary>Як налаштувати</summary><div class="dt-b">{"".join(parts)}</div></details>' if parts else ""


def checklist(i, items):
    return f'<ol class="cl" id="{i}-list">' + "\n".join(items) + "</ol>"


def sect(i, body):
    return f'<section class="grp" id="{i}-grp">{body}</section>'


def details(summary, body, cls=""):
    return f'<details class="dt {cls}"><summary>{inl(summary)}</summary><div class="dt-b">{body}</div></details>'


def meta(pairs):
    return '<dl class="meta">' + "".join(f"<div><dt>{esc(k)}</dt><dd>{inl(v)}</dd></div>" for k, v in pairs) + "</dl>"


def field(i, label="", w=7, unit=""):
    return "\x02" + (f'<span class="fld"><input type="text" data-field="{i}" size="{w}" aria-label="{html.escape(label or i)}" placeholder="…">'
            f'{("<i>" + esc(unit) + "</i>") if unit else ""}</span>') + "\x03"


# ---------- page shell ----------
def page(fn, title, lead, body, desc=""):
    lead_html = inl(lead)
    nav = "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == fn else ""}>{esc(t)}</a>' for f, t in PAGES
    )
    toc = []
    for lvl, i, t in Ctx.toc:
        toc.append(f'<a class="l{lvl}" href="#{i}">{inl(t)}</a>')
    refs = ""
    if Ctx.refs:
        lis = []
        for n, u in enumerate(Ctx.refs, 1):
            short = re.sub(r"^https?://(www\.)?", "", u)
            lis.append(f'<li id="ref-{n}"><a href="{html.escape(u)}" target="_blank" rel="noopener">{esc(short)}</a></li>')
        refs = (f'<section class="refs" id="refs"><h2>Джерела</h2><p class="sub">Первинна документація вендорів і проєктів. '
                f'Перевірено {CHECKED}. Плани й назви налаштувань міняються: перед закупівлею відкрийте посилання.</p><ol>{"".join(lis)}</ol></section>')
    idx = [f for f, _ in PAGES].index(fn)
    prev = f'<a class="pv" href="{PAGES[idx - 1][0]}">← {esc(PAGES[idx - 1][1])}</a>' if idx > 0 else "<span></span>"
    nxt = f'<a class="nx" href="{PAGES[idx + 1][0]}">{esc(PAGES[idx + 1][1])} →</a>' if idx < len(PAGES) - 1 else "<span></span>"
    tools = ('<div class="tools"><button type="button" data-print>Друк</button>'
             '<button type="button" data-reset>Скинути позначки</button></div>') if 'type="checkbox"' in body or "data-field" in body else \
            '<div class="tools"><button type="button" data-print>Друк</button></div>'
    out = f"""<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Agentic workflows у команді</title>
<meta name="description" content="{html.escape(desc or re.sub(r"\[\[[a-z0-9_, ]+\]\]", "", lead))}">
<meta name="author" content="Кирило Сулімовський">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">До змісту</a>
<header class="top">
<a class="brand" href="index.html">agentic-workflows<span>/playbook</span></a>
<nav class="pages" aria-label="Сторінки">{nav}</nav>
</header>
<div class="shell">
<aside class="side" aria-label="На цій сторінці">
<div class="side-h">На сторінці</div>
<nav class="toc">{"".join(toc)}</nav>
{tools}
</aside>
<main id="main">
<div class="ph">
<h1>{inl(title)}</h1>
<p class="lead">{lead_html}</p>
</div>
{body}
{refs}
<nav class="pn" aria-label="Сусідні сторінки">{prev}{nxt}</nav>
<footer>Кирило Сулімовський · роздатка до ефіру «Agentic workflows у компанії», 28.11.2026 · факти про інструменти перевірено {CHECKED} · позначки й поля зберігаються тільки у вашому браузері</footer>
</main>
</div>
<script src="assets/app.js"></script>
</body>
</html>
"""
    # виноски нумеруємо в порядку появи на сторінці
    order = []
    for m in re.finditer(r'href="#ref-(\d+)"', out):
        if m.group(1) not in order:
            order.append(m.group(1))
    remap = {old: str(i) for i, old in enumerate(order, 1)}
    out = re.sub(r'<a href="#ref-(\d+)" title="([^"]*)">\d+</a>', lambda m: f'<a href="#ref-{remap[m.group(1)]}" title="{m.group(2)}">{remap[m.group(1)]}</a>', out)
    lis = re.findall(r'<li id="ref-(\d+)">(.*?)</li>', out)
    if lis:
        new = "".join(f'<li id="ref-{remap[o]}">{body}</li>' for o, body in sorted(lis, key=lambda x: int(remap[x[0]])))
        out = re.sub(r'(<section class="refs" id="refs">.*?<ol>).*?(</ol></section>)', lambda m: m.group(1) + new + m.group(2), out, flags=re.S)
    Ctx.refs, Ctx.toc, Ctx.ids = [], [], set()
    return out
