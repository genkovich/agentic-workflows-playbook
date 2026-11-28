import sys, pathlib, importlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "playbook"
mods = sys.argv[1:] or ["p_index", "p_workflows", "p_steps", "p_days", "p_buy", "p_templates", "p_threats"]
names = {"p_index": "index.html", "p_workflows": "workflows.html", "p_steps": "steps.html", "p_days": "30-days.html",
         "p_buy": "buy.html", "p_templates": "templates.html", "p_threats": "threats.html"}
for m in mods:
    html = importlib.import_module(m).build()
    (OUT / names[m]).write_text(html, encoding="utf-8")
    print(m, len(html))
