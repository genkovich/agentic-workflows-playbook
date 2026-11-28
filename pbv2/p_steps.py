import json
import pathlib

from lib import blocks, checklist, citem, details, h2, howto, page, tech
from diagrams import block, seq
from steps_tech import TECH
from steps_diagrams import BG, S2, WT

TXT = json.loads((pathlib.Path(__file__).parent / "text_steps.json").read_text())

# пункт → технічні блоки під ним (id блоків лишились старі, на них є посилання з інших сторінок)
MAP = {
    "s0-owner": [], "s0-tool": ["s0-plan"], "s0-policy-doc": ["s0-policy-doc"], "s0-security": [],
    "s0-access": ["s0-sso", "s0-personal", "s0-owner"], "s0-budget": ["s0-budget"], "s0-baseline": ["s0-baseline"],
    "s1-agents": ["s1-agents", "s1-owner", "s1-skills"], "s1-plan": ["s1-plan"], "s1-verify": ["s1-verify", "s1-env", "s1-flaky"],
    "s1-hook": ["s1-hook"], "s1-guard": ["s0-managed", "s0-secrets-read", "s0-sandbox", "s0-prod", "s0-mcp", "s0-audit"],
    "s1-secrets": ["s0-secret-scan"], "s1-learn": ["s1-learn"],
    "s2-gates": ["s2-ci", "s2-ruleset", "s2-codeowners", "s2-prtemplate", "s2-nobot-merge"],
    "s2-worktree": ["s2-worktree", "s2-wt-env", "s2-wt-clean", "s2-wt-limits"], "s2-task": ["s2-task", "s2-contracts"],
    "s2-prsize": ["s2-prsize"], "s2-aireview": ["s2-aireview", "s2-rounds"], "s2-human": ["s2-human"],
    "s3-trigger": ["s3-runtime", "s3-trigger"], "s3-sandbox": ["s3-runner", "s3-egress", "s3-token"], "s3-limits": ["s3-limits"],
    "s3-mutation": ["s3-mutation"], "s3-judge": ["s3-judge", "s3-evals"], "s3-ciguard": ["s3-ciguard", "s3-red", "s3-noself"],
    "s3-prod": ["s3-prod"], "s4-spec": [], "s4-verif": [], "s4-arch": [],
}
ROLE = {
    "s0-owner": "Керівництво", "s0-tool": "Власник", "s0-policy-doc": "Власник", "s0-security": "Власник, Security", "s0-access": "IT",
    "s0-budget": "Власник", "s0-baseline": "Tech lead", "s1-guard": "Platform", "s1-secrets": "Platform", "s2-gates": "Platform",
    "s2-prsize": "Platform", "s3-sandbox": "Platform", "s3-limits": "Platform", "s3-judge": "Platform",
}
# схеми, які лежать під конкретним пунктом
FIG = {"s2-worktree": lambda: block(WT), "s2-gates": lambda: seq(S2), "s3-sandbox": lambda: block(BG)}
# прості назви технічних блоків
LABEL = {
    "s0-plan": "Який план закриває які вимоги", "s0-policy-doc": "Шаблон правил", "s0-sso": "Вхід через робочий акаунт (SSO)",
    "s0-personal": "Як закрити особисті акаунти", "s0-owner": "Які адмін-права потрібні", "s0-budget": "Де ставляться ліміти",
    "s0-baseline": "Команди для цифр «до»", "s1-agents": "Що писати в `AGENTS.md` і хто його читає", "s1-owner": "Власники файлів з інструкціями",
    "s1-skills": "Типові задачі як скіли", "s1-plan": "Plan mode за замовчуванням", "s1-verify": "Приклад команди перевірки",
    "s1-env": "Однакове середовище (devcontainer)", "s1-flaky": "Нестабільні тести", "s1-hook": "Хук після кожної правки",
    "s0-managed": "Налаштування, які розробник не може змінити", "s0-secrets-read": "Заборона читати файли з секретами",
    "s0-sandbox": "Пісочниця і список дозволених адрес", "s0-prod": "Без доступів до проду", "s0-mcp": "Список дозволених MCP-серверів",
    "s0-audit": "Журнал дій агента", "s0-secret-scan": "Перевірка перед комітом, у CI і на push", "s1-learn": "Як вести помилки агента",
    "s2-ci": "Перевірки на кожен PR", "s2-ruleset": "Правила для `main` (ruleset)", "s2-codeowners": "Власники самих перевірок (CODEOWNERS)",
    "s2-prtemplate": "Шаблон PR", "s2-nobot-merge": "Автоматика не схвалює і не зливає", "s2-worktree": "Команди і підтримка в інструментах",
    "s2-wt-env": "Паролі, залежності, порти, база", "s2-wt-clean": "Прибирання", "s2-wt-limits": "Обмеження",
    "s2-task": "Формат підзадачі", "s2-contracts": "Контракти першим PR", "s2-prsize": "Перевірка розміру в CI",
    "s2-aireview": "Який ревʼюер і як увімкнути", "s2-rounds": "Не більше двох кіл", "s2-human": "Чекліст ревʼюера",
    "s3-runtime": "Де працює фоновий агент", "s3-trigger": "Запуск і приклад workflow", "s3-runner": "Одноразові машини",
    "s3-egress": "Мережа тільки за списком", "s3-token": "Мінімум прав для токена", "s3-limits": "Ліміти запуску і вимикач",
    "s3-mutation": "Мутаційні тести: команди", "s3-judge": "Агент-суддя", "s3-evals": "Приклади для перевірки судді",
    "s3-ciguard": "Захист перевірок", "s3-red": "Кожну перевірку побачити червоною", "s3-noself": "Автор задачі не схвалює сам",
    "s3-prod": "Нагляд за продом",
}
EXTRA = {
    "step-3": lambda: details("Де це вже працює: Ramp, Cursor, Spotify, Stripe", blocks("""
    | Хто | Що працює | Цифра |
    |---|---|---|
    | Ramp, Inspect | сесія в окремій VM, запуск зі Slack, вебу, PR-коментарів | 74% злитих PR [[ramp]] |
    | Cursor, cloud agents | окрема VM на сесію | понад 60% злитих внутрішніх PR [[cursor_blog]] |
    | Spotify, Honk | міграції в контейнері з мінімумом прав, агент-суддя перед PR | понад 1 500 злитих PR; суддя завертає близько чверті сесій [[spotify1, spotify3]] |
    | Stripe, Minions | середовище без інтернету, максимум 2 прогони CI, ревʼю іншого інженера | понад 1 300 PR на тиждень [[stripe2]] |
    """)),
    "step-4": lambda: details("Як це зібрав Stripe і чим відтворити у себе", blocks("""
    Понад 1 300 PR на тиждень, код повністю від агентів, кожен PR ревʼюїть людина [[stripe2]].

    | Що зробив Stripe | Чим це відтворюється у вас |
    |---|---|
    | запуск тегом у Slack, весь тред іде як контекст | запуск з кроку 3 плюс інтеграція Slack вашого інструмента |
    | середовище, ізольоване від проду й інтернету, готове за ~10 с | одноразова машина з готовим образом, мережа тільки за списком |
    | понад 400 MCP-інструментів через один сервер | один внутрішній MCP-шлюз і список дозволених серверів |
    | лінт і push окремими кроками, агент на них не впливає | workflow, де лінт, тести і push це окремі кроки job-а |
    | максимум 2 прогони CI, далі людина | мітка `needs-human` з кроку 3 |
    | ревʼю просить інженер, який запустив, в іншого інженера | `require_last_push_approval` і CODEOWNERS |
    """)),
}


def build():
    b = []
    for sid in ["step-0", "step-1", "step-2", "step-3", "step-4"]:
        st = TXT[sid]
        b.append(h2(sid, st["title"], st["intro"], count=f"{sid}-list"))
        items = []
        for iid, title, why in st["items"]:
            ex = []
            for tid in MAP[iid]:
                t = TECH[tid]
                ex.append(tech(tid if tid not in MAP else f"{tid}-how", LABEL[tid], t["how"], t["check"]))
            if iid in FIG:
                ex.append(FIG[iid]())
            items.append(citem(iid, title, why, role=ROLE.get(iid, ""), extra=howto(ex)))
        b.append(checklist(sid, items))
        if sid in EXTRA:
            b.append(EXTRA[sid]())
    return page("steps.html", "Кроки 0-4: чекліст", TXT["lead"] + " Карта кроків: Boris Cherny [[cherny]].", "\n".join(b),
                desc="Чекліст впровадження агентів для коду по кроках 0-4 простою мовою, з технічними деталями під кожним пунктом.")
