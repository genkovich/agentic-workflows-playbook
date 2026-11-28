import re, html, pathlib, subprocess
root = pathlib.Path("../playbook"); out = pathlib.Path("text"); out.mkdir(exist_ok=True)
lint = str(pathlib.Path.home() / ".claude/kyrylo-voice-data/slop_lint.py")
att = str(pathlib.Path.home() / ".claude/kyrylo-voice-data/attest.py")
code = []
for p in sorted(root.glob("*.html")):
    s = p.read_text()
    for m in re.finditer(r'<figcaption>(.*?)</figcaption><pre[^>]*><code data-lang="(\w+)">([\s\S]*?)</code>', s):
        body = html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))
        if m.group(2) in ("md", "text") or re.search(r"[а-яіїєґ]{4,}", body):
            code.append(body)
    svg = "\n".join(html.unescape(t) for t in re.findall(r"<text[^>]*>([^<]*)</text>", s))
    m_ = s[s.index('<main'):s.index('<section class="refs"') if '<section class="refs"' in s else s.index('<nav class="pn"')]
    m_ = re.sub(r'<figure class="code">[\s\S]*?</figure>', "\n", m_)
    m_ = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", "\n", m_)
    m_ = re.sub(r"</(section|header|footer|summary|small|code|b|span|i)>", " \n", m_)
    m_ = re.sub(r"<sup class=\"ref\">.*?</sup>", "", m_)
    m_ = re.sub(r"</(p|li|h1|h2|h3|tr|div|td|th|dt|dd)>", "\n", m_)
    m_ = html.unescape(re.sub(r"<[^>]+>", "", m_))
    m_ = re.sub(r"[ \t]+", " ", m_); m_ = re.sub(r"\n\s*\n+", "\n", m_)
    (out / (p.stem + ".txt")).write_text(m_ + "\n" + svg)
(out / "codeblocks.txt").write_text("\n".join(code))
for f in sorted(out.glob("*.txt")):
    r = subprocess.run(["python3", lint, str(f)], capture_output=True, text=True)
    o = r.stdout + r.stderr
    hard = [l for l in o.split("\n") if re.match(r"\[(HARD|CALQUE)", l)]
    soft = sorted(set(re.findall(r"^\[([A-Z0-9?-]+)\]", o, re.M)) - {"HARD", "CALQUE"})
    a = subprocess.run(["python3", att, str(f)], capture_output=True, text=True).stdout
    alien = len(re.findall(r"ALIEN\]", a)); pairs = a.split("WORD-PAIRS")[-1].count("\n   [") if "WORD-PAIRS" in a else 0
    print(f"{f.stem:11} slop_lint exit={r.returncode} hard={len(hard)} soft={','.join(soft)} | attest: alien_words={alien} pairs={pairs}")
    for h in hard: print("    ", h[:160])
