import re, sys, json, html, pathlib, tomllib, subprocess
import yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent / "playbook"
pages = sorted(ROOT.glob("*.html"))
bad = 0
ids = {}
ext = {}
BAN = ["—", "&mdash;", "–", "артефакт", "CLAUDE.md", "три питання", "в одній з команд", "Archify", "archify"]
for p in pages:
    s = p.read_text()
    ids[p.name] = set(re.findall(r'\sid="([^"]+)"', s))
    for b in BAN:
        n = s.count(b)
        if n:
            bad += 1; print(f"BAN {p.name}: {b!r} x{n}")
    txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style|pre)[\s\S]*?</\1>", " ", s)))
    for m in re.finditer(r"\bне\s+[^.,;:!?()]{1,40},\s+а\s+[^.]{0,40}", txt):
        print(f"ANTI? {p.name}: {m.group(0)[:90]}")
    for m in re.finditer(r'<code data-lang="(\w+)">([\s\S]*?)</code>', s):
        lang, body = m.group(1), html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
        try:
            if lang == "json":
                json.loads(body)
            elif lang in ("yaml", "yml"):
                yaml.safe_load(body)
            elif lang == "toml":
                tomllib.loads(body)
            elif lang == "bash" and "<<'JSON'" in body:
                json.loads(body.split("<<'JSON'")[1].rsplit("JSON", 1)[0])
        except Exception as e:
            bad += 1; print(f"PARSE {p.name} [{lang}]: {e}\n   {body[:80]!r}")
    for h in re.findall(r'href="([^"]+)"', s):
        if h.startswith("http"):
            ext.setdefault(h, set()).add(p.name)
for p in pages:
    s = p.read_text()
    for h in re.findall(r'href="([^"]+)"', s):
        if h.startswith("http") or h.startswith("assets/"):
            continue
        f, _, a = h.partition("#")
        f = f or p.name
        if f not in ids:
            bad += 1; print(f"LINK {p.name}: no page {h}")
        elif a and a not in ids[f]:
            bad += 1; print(f"LINK {p.name}: no anchor {h}")
print("pages", len(pages), "ext links", len(ext), "problems", bad)
if "--ext" in sys.argv:
    import concurrent.futures as cf
    def chk(u):
        try:
            r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-L", "--max-time", "25", "-A", "Mozilla/5.0 (link-check)", "-w", "%{http_code}", html.unescape(u)], capture_output=True, text=True)
            return u, r.stdout.strip()
        except Exception as e:
            return u, "ERR"
    with cf.ThreadPoolExecutor(12) as ex:
        res = list(ex.map(chk, sorted(ext)))
    for u, c in res:
        if not c.startswith(("2", "3")):
            print(c, u, sorted(ext[u]))
    print("ext checked", len(res), "non-2xx/3xx", sum(1 for _, c in res if not c.startswith(("2", "3"))))
