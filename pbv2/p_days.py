import json
import pathlib

from lib import blocks, checklist, citem, field, h2, inl, page

F = field
TXT = json.loads((pathlib.Path(__file__).parent / "text_days.json").read_text())

ROLE = {
    "w1-team": "Власник", "w1-rules": "Власник", "w1-access": "IT", "w1-baseline": "Tech lead", "w1-thresholds": "Власник",
    "w2-agents": "Tech lead", "w2-verify": "Dev", "w2-guard": "Platform", "w2-tasks": "Dev", "w2-retro": "Tech lead",
    "w3-gates": "Platform", "w3-size": "Platform", "w3-worktree": "Dev", "w3-bottleneck": "Tech lead", "w3-retro": "Tech lead",
    "w4-measure": "Tech lead", "w4-cost": "Власник", "w4-security": "Security", "w4-report": "Власник",
}
# куди дивитись за деталями: посилання не входять у текст пункту
MORE = {
    "w1-rules": [("крок 0", "steps.html#s0-policy-doc"), ("шаблон", "templates.html#tpl-policy")],
    "w1-access": [("крок 0", "steps.html#s0-access"), ("плани", "buy.html#plans")],
    "w1-baseline": [("команди", "steps.html#s0-baseline")],
    "w2-agents": [("крок 1", "steps.html#s1-agents"), ("шаблон", "templates.html#tpl-agents")],
    "w2-verify": [("крок 1", "steps.html#s1-verify")],
    "w2-guard": [("крок 1", "steps.html#s1-guard"), ("конфіг", "templates.html#tpl-managed")],
    "w2-tasks": [("шаблон задачі", "templates.html#tpl-task")],
    "w3-gates": [("крок 2", "steps.html#s2-gates"), ("CI", "templates.html#tpl-ci")],
    "w3-size": [("крок 2", "steps.html#s2-prsize")],
    "w3-worktree": [("крок 2", "steps.html#s2-worktree")],
    "w3-bottleneck": [("AI-ревʼю", "steps.html#s2-aireview")],
    "w4-cost": [("як рахувати", "buy.html#budget")],
    "w4-security": [("модель загроз", "threats.html")],
}
METRICS = [
    ("lead", "Час від задачі до проду"), ("merge", "Час від відкриття PR до merge"), ("rev", "Час до першого ревʼю"),
    ("size", "Розмір PR у рядках"), ("cfr", "Частка невдалих релізів"), ("cost", "Вартість на людину на місяць"),
]


def build():
    b = []
    b.append(blocks(f"Старт: {F('d-start', 'дата старту', 10)} День рішення: {F('d-final', 'дата рішення', 10)}"))
    b.append(h2("baseline", "Цифри: до, після, поріг", TXT["metrics"]))
    rows = "".join(f"| {name} | {F(f'm-{k}-b', name + ' до', 7)} | {F(f'm-{k}-a', name + ' після', 7)} | {F(f'm-{k}-t', name + ' поріг', 7)} |\n    " for k, name in METRICS)
    b.append(blocks(f"""
    | Що міряємо | До | Після | Поріг |
    |---|---|---|---|
    {rows}
    """))
    for wid in ["week-1", "week-2", "week-3", "week-4"]:
        w = TXT[wid]
        b.append(h2(wid, w["title"], w["intro"], count=f"{wid}-list"))
        items = []
        for iid, title, why in w["items"]:
            more = ""
            if iid in MORE:
                more = '<span class="more">' + " · ".join(f'<a href="{u}">{t}</a>' for t, u in MORE[iid]) + "</span>"
            items.append(citem(iid, title, why, role=ROLE.get(iid, ""), more=more))
        b.append(checklist(wid, items))
    g = TXT["go"]
    b.append(h2("go", "Рішення", g["intro"]))
    yes = "".join(f"<li>{inl(x)}</li>" for x in g["yes"])
    no = "".join(f"<li>{inl(x)}</li>" for x in g["no"])
    b.append(f'<div class="go"><div class="yes"><h4>Продовжуємо, якщо</h4><ul>{yes}</ul></div><div class="no"><h4>Зупиняємось, якщо</h4><ul>{no}</ul></div></div>')
    b.append(blocks(f"Рішення: {F('g-decision', 'рішення', 12)} Хто ухвалив: {F('g-who', 'хто ухвалив', 22)}"))
    return page("30-days.html", "Перші 30 днів", TXT["lead"], "\n".join(b),
                desc="Пілот з агентами на 30 днів: чекліст по тижнях, цифри до і після, рішення продовжувати чи зупинитись.")
