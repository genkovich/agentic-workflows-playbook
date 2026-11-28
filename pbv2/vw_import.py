"""Повертає текст з final.md voice-writer у text_*.json дослівно, за мітками в квадратних дужках."""
import json, re, sys
name, final = sys.argv[1], sys.argv[2]
d = json.load(open(f"text_{name}.json"))
got = {}
for ln in open(final):
    m = re.match(r"^\s*(?:[-*]\s*|#+\s*)?\[([\w.-]+)\]\s*(.*\S)\s*$", ln)
    if m:
        got[m.group(1)] = m.group(2).strip()
miss = []
def take(key, old):
    if key in got:
        return got[key]
    miss.append(key); return old
d["lead"] = take("lead", d["lead"])
if "metrics" in d: d["metrics"] = take("metrics", d["metrics"])
for k, v in d.items():
    if isinstance(v, dict) and "items" in v:
        v["title"] = take(k, v["title"]); v["intro"] = take(k + ".intro", v["intro"])
        for it in v["items"]:
            it[1] = take(it[0], it[1])
            if it[2] or (it[0] + ".why") in got:
                it[2] = got.get(it[0] + ".why", it[2]) if it[2] else ""
                if it[2] and (it[0] + ".why") not in got: miss.append(it[0] + ".why")
if "go" in d:
    g = d["go"]; g["intro"] = take("go.intro", g["intro"])
    g["yes"] = [take(f"go.yes.{i}", x) for i, x in enumerate(g["yes"])]
    g["no"] = [take(f"go.no.{i}", x) for i, x in enumerate(g["no"])]
extra = set(got) - {k for k in got if True} 
json.dump(d, open(f"text_{name}.json", "w"), ensure_ascii=False, indent=1)
print(name, "keys in final:", len(got), "missing:", miss)
