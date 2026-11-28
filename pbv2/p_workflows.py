from lib import blocks, details, esc, h2, inl, page
from diagrams import pipeline, seq, steps_table
from visuals import access, canary, filetree, gitgraph, prmock, wfmap

H = ("h", "Людина", "власник задачі", "human")
A = ("a", "Агент", "локально, свій worktree", "agent")
G = ("g", "GitHub", "PR, ruleset main", "sys")
C = ("c", "CI", "GitHub Actions", "sys")
R = ("r", "AI-ревʼюер", "Comment review", "sys")
P = ("p", "Прод", "деплой, моніторинг", "sys")

FEATURE = dict(
    id="dg-feature", title="нова фіча через SDD: кожен етап читає файл попереднього",
    lanes=[H, A, G, C, R],
    steps=[
        dict(frm="h", to="a", msg="/sdd:specify <slug>", note="інтервʼю: агент питає, ви відповідаєте", what="Описує ідею і відповідає на питання агента; агент пише специфікацію з критеріями приймання", inp="ідея, `docs/architecture-map.md`", out="`docs/features/<slug>/spec.md`"),
        dict(frm="a", msg="/sdd:clarify <slug>", note="шукає двозначності", what="Проходить специфікацію як адвокат диявола, кожну двозначність закриває або відкладає з власником", inp="`spec.md`", out="уточнений `spec.md`"),
        dict(frm="h", gate="human", msg="spec.md прочитано", what="Читає те, що етап назвав у блоці Review, і сам запускає наступну команду", inp="`spec.md`: цілі, user stories, критерії приймання", out="рішення йти далі", gate_txt="без `spec.md` `/sdd:design` відмовляється стартувати"),
        dict(frm="a", msg="/sdd:design + /sdd:sequences", what="Вписує фічу в наявну архітектуру: SAD за Arc42, C4, ADR на незворотні рішення, sequence-діаграми потоків", inp="`spec.md`", out="`sad.md`, `adr/*`"),
        dict(frm="a", msg="/sdd:data-model + /sdd:api", what="Проєктує схему з міграціями вперед і назад та виводить з неї контракт OpenAPI", inp="`spec.md`, `sad.md`", out="`data-model.md`, `migrations/*`, `contracts/openapi.yaml`"),
        dict(frm="h", gate="human", msg="дизайн і контракт прочитано", what="Перевіряє архітектурні рішення, схему і контракт", inp="`sad.md`, `adr/*`, `openapi.yaml`", out="рішення йти далі", gate_txt="без `sad.md` і прийнятих ADR `/sdd:tasks` відмовляється"),
        dict(frm="a", msg="/sdd:tasks + /sdd:plan-tests", what="Ріже роботу на задачі до одного дня з графом залежностей і привʼязує кожен критерій приймання до тесту", inp="усе попереднє", out="`tasks.json`, `tasks/*`, `test-plan.md`"),
        dict(frm="h", gate="human", msg="задачі прочитано", what="Перевіряє розмір і порядок задач", inp="`tasks.json`, `test-plan.md`", out="рішення писати код", gate_txt="без `tasks.json` `/sdd:implement` відмовляється"),
        dict(frm="a", msg="/sdd:implement <slug>", note="RED, GREEN, REFACTOR, GATE, COMMIT", what="На кожну задачу: тест, що падає, код до зеленого, гейт (unit, integration, lint), коміт", inp="`tasks.json`", out="коміти з трейлерами `SDD-Task`, `SDD-AC`", gate_txt="гейт на кожну задачу; хук з лінтером"),
        dict(frm="a", gate="auto", msg="/sdd:review: PASS", who="Агент (чистий контекст)", what="Незалежне ревʼю всієї зміни проти специфікації і критеріїв приймання", inp="diff, `spec.md`", out="`_review/review-<дата>.md`", gate_txt="`CHANGES REQUESTED` повертає в `/sdd:implement`"),
        dict(frm="a", to="g", msg="/sdd:ship <slug>", note="запуск фічі, changelog, PR", what="Перевіряє, що фіча працює насправді, пише changelog і готує PR: команду `gh pr create` пропонує, запускаєте ви. Сам не зливає", inp="зміна з вердиктом `PASS`", out="changelog, PR"),
        dict(frm="g", to="c", msg="lint test build secret-scan pr-size", what="Запускає перевірки на кожен push", inp="код PR", out="статуси"),
        dict(frm="g", gate="auto", msg="required checks", what="Ruleset блокує merge до зелених чеків", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="r", to="g", msg="AI-ревʼю: коментарі", style="ret", what="Тріаж: куди людині дивитись найперше", inp="diff", out="коментарі", gate_txt="merge від нього не залежить"),
        dict(frm="h", gate="human", msg="approve + merge", who="Людина (не автор)", what="Звіряє зміну з критеріями приймання і зливає", inp="PR, тріаж", out="коміт у `main`", gate_txt="CODEOWNERS, `require_last_push_approval`"),
    ],
    stages=[
        dict(t="Специфікація", kind="agent", steps=[0, 1, 2], out=["spec.md"]),
        dict(t="Дизайн", kind="agent", steps=[3, 4, 5], out=["sad.md", "adr/*", "data-model.md", "contracts/openapi.yaml"]),
        dict(t="Задачі", kind="agent", steps=[6, 7], out=["tasks.json", "test-plan.md"]),
        dict(t="Код і ревʼю", kind="agent", steps=[8, 9], loop="на кожну задачу з tasks.json", out=["коміти SDD-Task", "_review/*.md"]),
        dict(t="PR і merge", kind="sys", steps=[10, 11, 12, 13, 14], out=["changelog", "коміт у main"]),
    ],
    backs=[dict(frm=4, to=3, label="червоний чек або зауваження ревʼю: назад у /sdd:implement", style="err")],
)

BUG = dict(
    id="dg-bug", fig_id="dg-bug-seq", title="баг та інцидент: відкат, першопричина, тест, фікс", lw=176,
    lanes=[("h", "Людина", "on-call", "human"), A, G, C, P],
    steps=[
        dict(frm="p", to="h", msg="alert: SLO burn", style="err", what="Моніторинг піднімає чергового", inp="поріг алерта", out="інцидент у трекері"),
        dict(frm="h", to="p", msg="redeploy <prev-tag>", style="err", note="без розслідування", what="Відкочує на попередній реліз", inp="тег попереднього релізу", out="прод працює", gate_txt="рішення чергового, записане в runbook"),
        dict(frm="h", to="a", msg="incident.log + src/<module>/", note="тільки цей інцидент і цей модуль", what="Дає агенту вирізку логів і шлях до модуля", inp="логи за trace id або проміжком часу", out="сесія агента в plan mode"),
        dict(frm="a", msg="docs/incidents/NNN.md", note="коду не чіпає", what="Шукає першопричину, записує ланцюжок з посиланнями `path:line`", inp="логи, код модуля, `git log`", out="опис першопричини"),
        dict(frm="h", gate="human", msg="confirm root cause", what="Перевіряє, що причина пояснює симптом", inp="`docs/incidents/NNN.md`", out="дозвіл лагодити", gate_txt="без підтвердженої причини фікс не починається"),
        dict(frm="a", to="g", msg="git push: test only", note="коміт 1", what="Додає тест, який відтворює баг", inp="першопричина", out="коміт з тестом"),
        dict(frm="c", to="a", msg="test: FAILED", style="err", note="доказ, що тест ловить саме цей баг", what="CI показує червоний `test` на коміті без фікса", inp="коміт 1", out="посилання на червоний run"),
        dict(frm="a", to="g", msg="git push: fix", note="коміт 2, make verify зелений", what="Править код, поки той самий тест не пройде", inp="червоний тест", out="коміт з фіксом, PR"),
        dict(frm="g", gate="auto", msg="required checks", what="Усі чеки зелені на останньому коміті", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="h", gate="human", msg="merge або revert", what="Зливає фікс. Якщо фікс ризиковий, лишає відкат і планує окрему задачу", inp="PR: причина, червоний run, зелений run", out="рішення", gate_txt="CODEOWNERS модуля"),
        dict(frm="g", to="p", msg="deploy", note="environment: production", what="Викочує фікс так само, як звичайний реліз", inp="`main`", out="реліз"),
        dict(frm="p", to="h", msg="метрика в нормі N хв", style="ret", what="Черговий закриває інцидент після вікна спостереження", inp="дашборд", out="інцидент закрито, постмортем"),
    ],
    frames=[dict(a=1, b=1, kind="opt", label="прод лежить або SLO горить", lanes=(0, 4)),
            dict(a=5, b=7, kind="loop", label="до зеленого, максимум 2 прогони CI", lanes=(1, 3))],
    stages=[
        dict(t="Стабілізація", kind="human", steps=[0, 1], cond="якщо прод лежить: спершу відкат", out=["прод працює"]),
        dict(t="Першопричина", kind="agent", steps=[2, 3, 4], out=["docs/incidents/NNN.md"]),
        dict(t="Відтворення", kind="agent", steps=[5, 6], out=["червоний run CI"]),
        dict(t="Фікс", kind="agent", steps=[7, 8], loop="до зеленого, максимум 2 прогони CI", out=["PR: тест + фікс"]),
        dict(t="Merge і деплой", kind="human", steps=[9, 10, 11], out=["реліз", "постмортем"]),
    ],
)

RELEASE = dict(
    id="dg-release", fig_id="dg-release-seq", title="реліз: тексти, деплой, нагляд, рішення", lw=176,
    lanes=[("h", "Людина", "власник релізу", "human"), A, G, ("c", "CI/CD", "workflow deploy", "sys"), P],
    steps=[
        dict(frm="a", msg="git log v1.3.0..HEAD", note="+ закриті задачі релізу", what="Збирає зміни і пише changelog, release notes, правки документації", inp="коміти, задачі", out="`CHANGELOG.md`, `docs/`"),
        dict(frm="a", to="g", msg="gh release create v1.4.0 --draft --generate-notes", what="Створює чернетку релізу і PR з текстами", inp="тег, тексти", out="draft release"),
        dict(frm="h", gate="human", msg="edit + approve notes", what="Перечитує тексти і дописує те, чого не видно з коду", inp="draft release, PR", out="схвалені тексти", gate_txt="approve PR з `CHANGELOG.md`"),
        dict(frm="h", to="c", msg="gh workflow run deploy.yml --ref v1.4.0", what="Запускає деплой", inp="тег", out="run, що чекає схвалення"),
        dict(frm="c", gate="human", msg="environment: required reviewers", note="не той, хто запустив", who="Людина (другий)", what="Схвалює деплой у production", inp="run", out="деплой стартує", gate_txt="Required reviewers, Prevent self-review"),
        dict(frm="c", to="p", msg="deploy: canary", what="Викочує на частину трафіку", inp="збірка", out="нова версія в проді"),
        dict(frm="a", to="p", msg="read-only: logs, metrics", note="MCP до моніторингу, без права деплою", what="Стежить за помилками і затримкою, порівнює з порогами", inp="пороги з runbook", out="звіт кожні N хв"),
        dict(frm="p", to="a", msg="error rate > поріг", style="err", what="Моніторинг фіксує відхилення", inp="метрики", out="сигнал"),
        dict(frm="a", to="h", msg="причина + diff + варіанти", style="ret", what="Шукає причину і готує фікс, поки команда реагує", inp="логи, diff релізу", out="звіт, чернетка PR"),
        dict(frm="h", gate="human", msg="rollback або fix-forward", what="Вирішує: відкат чи фікс", inp="звіт агента, стан проду", out="рішення", gate_txt="агент у прод не пише"),
        dict(frm="h", to="c", msg="gh workflow run deploy.yml --ref v1.3.0", style="err", what="Відкочує на попередній тег", inp="попередній тег", out="попередня версія в проді"),
        dict(frm="c", to="p", msg="deploy: 100%", what="Розширює на весь трафік", inp="canary без відхилень", out="реліз у проді"),
        dict(frm="h", to="g", msg="gh release edit v1.4.0 --draft=false", what="Публікує реліз і нотатки", inp="draft release", out="опублікований реліз"),
    ],
    frames=[dict(a=7, b=11, kind="alt", label="поріг перевищено", lanes=(0, 4), else_at=11, else_label="вікно спостереження минуло без відхилень")],
    stages=[
        dict(t="Тексти", kind="agent", steps=[0, 1, 2], out=["CHANGELOG.md", "draft release"]),
        dict(t="Деплой", kind="human", steps=[3, 4, 5], out=["canary у проді"]),
        dict(t="Нагляд", kind="agent", steps=[6], loop="кожні N хв до кінця вікна", out=["звіт"]),
        dict(t="Збій", kind="human", steps=[7, 8, 9, 10], cond="тільки якщо поріг перевищено", out=["v1.3.0 у проді"]),
        dict(t="Публікація", kind="human", steps=[11, 12], out=["реліз v1.4.0"]),
    ],
)

LEGACY = dict(
    id="dg-legacy", title="рефакторинг або легасі: спайки, докази, план, тести, код",
    lanes=[H, ("a", "Агент-розвідник", "read-only, plan mode", "agent"), ("b", "Агент-виконавець", "нова сесія, свій worktree", "agent"), G, C],
    steps=[
        dict(frm="h", to="a", msg="питання спайка", note="звідки дані, хто викликає, що без перевірки", what="Формулює 3-5 питань до модуля", inp="модуль, симптоми", out="список питань"),
        dict(frm="a", msg="docs/spikes/NNN.md", note="висновок + доказ path:line", what="Досліджує код без правок, на кожен висновок дає доказ", inp="код, логи, `git log`", out="файл спайка на кожне питання"),
        dict(frm="h", gate="human", msg="перевірка 3 доказів", what="Відкриває три випадкові посилання і звіряє з кодом", inp="спайки", out="спайки прийнято", gate_txt="висновок без доказу повертається"),
        dict(frm="a", msg="docs/refactor/PLAN.md", note="що, порядок, чого не чіпаємо", what="Складає план змін малими кроками", inp="прийняті спайки", out="`PLAN.md`"),
        dict(frm="a", msg="звірка PLAN.md з кодом", note="чистий контекст", what="Окремим проходом шукає розбіжності плану з кодом", inp="`PLAN.md`, код", out="список розбіжностей або «збігається»"),
        dict(frm="h", gate="human", msg="approve PLAN.md", what="Читає план разом із доказами", inp="PR з `PLAN.md`", out="план у `main`", gate_txt="CODEOWNERS модуля"),
        dict(frm="a", to="g", msg="PR: characterization tests", note="поточна поведінка, гроші й права спершу", what="Фіксує тестами те, як модуль працює зараз", inp="`PLAN.md`", out="PR тільки з тестами"),
        dict(frm="c", gate="auto", msg="test + mutation score ≥ поріг", what="Тести зелені, мутації в модулі тести валять", inp="PR з тестами", out="тести на поточну поведінку в `main`", gate_txt="`stryker run --mutate` на модулі"),
        dict(frm="h", to="b", msg="PLAN.md + deny Read на src/legacy/", who="Людина", what="Запускає нову сесію: план і тести є, старий код закрито", inp="план, тести", out="сесія виконавця"),
        dict(frm="b", msg="крок плану, потім make verify", what="Пише новий код за планом, старий не читає", inp="один крок `PLAN.md`", out="коміти"),
        dict(frm="b", to="g", msg="gh pr create --draft --fill", note="один крок плану = один PR", what="Відкриває малий PR", inp="гілка", out="draft PR"),
        dict(frm="g", gate="auto", msg="required checks", what="Тести на поточну поведінку лишаються зеленими", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="h", gate="human", msg="approve + merge", what="Звіряє PR з кроком плану", inp="PR, `PLAN.md`", out="крок плану закрито", gate_txt="CODEOWNERS, `require_last_push_approval`"),
    ],
    stages=[
        dict(t="Спайки", kind="agent", steps=[0, 1, 2], out=["docs/spikes/*.md"]),
        dict(t="План", kind="agent", steps=[3, 4, 5], out=["docs/refactor/PLAN.md"]),
        dict(t="Тести", kind="agent", steps=[6, 7], out=["PR тільки з тестами"]),
        dict(t="Код за планом", kind="agent", steps=[8, 9, 10, 11], loop="на кожен крок PLAN.md", out=["малі PR"]),
        dict(t="Merge", kind="human", steps=[12], out=["коміт у main"]),
    ],
    backs=[dict(frm=4, to=3, label="наступний крок плану", style="")],
)

NAV = [
    ("wf-feature", "Нова фіча", "ідея → PR з кодом, тестами і changelog", "гейти людини: spec, дизайн, задачі, merge"),
    ("wf-bug", "Баг та інцидент", "алерт → злитий фікс або відкат", "гейти людини: відкат, першопричина, merge"),
    ("wf-release", "Реліз", "тег → реліз у проді з текстами", "гейти людини: тексти, деплой, відкат або фікс"),
    ("wf-legacy", "Рефакторинг або легасі", "старий модуль → зміни під тестами", "гейти людини: докази, план, merge"),
]


def section(i, title, sub, spec, cmds, agents, check, with_seq=False, vis=""):
    """Однакова структура: pipeline → команди → перевірка; таблиця кроків, sequence і AGENTS.md згорнуті."""
    n = len(spec["steps"])
    o = [h2(i, title, sub), pipeline(spec), vis, blocks(cmds),
         f'<p class="wf-check"><b>перевірка</b>{inl(check)}</p>',
         details(f"Кроки таблицею: хто, вхід, вихід, гейт ({n})", steps_table(spec))]
    if with_seq:
        o.append(details("Те саме як sequence-діаграма: хто з ким говорить", seq(spec, table=False)))
    o.append(details("Фрагмент для `AGENTS.md`", blocks(agents)))
    return "\n".join(o)


def build():
    b = []
    specs = {"wf-feature": FEATURE, "wf-bug": BUG, "wf-release": RELEASE, "wf-legacy": LEGACY}
    b.append(wfmap([(i, t, io, specs[i]) for i, t, io, _g in NAV]))
    b.append(blocks("""
    Номери кроків однакові на схемі і в таблиці під нею. Гейти репозиторію (ruleset, CODEOWNERS, required checks) налаштовуються один раз на [кроці 2](steps.html#s2-gates).
    """))

    b.append(section("wf-feature", "Нова фіча", "Спершу документ, який прочитала людина, потім код. Основний шлях тут: плагін SDD [[sdd]]. Кожен його етап пише файл у `docs/features/<slug>/`, а наступний без цього файла не стартує.", FEATURE, """
    ```text Claude Code: встановлення і повний прохід; команди з README плагіна [[sdd]]
    /plugin marketplace add genkovich/sdd
    /plugin install sdd@sdd

    /sdd:survey                             # раз на репозиторій: карта архітектури
    /sdd:specify       checkout-discounts   # slug вигадуєте один раз, далі той самий
    /sdd:clarify       checkout-discounts
    /sdd:design        checkout-discounts
    /sdd:sequences     checkout-discounts
    /sdd:data-model    checkout-discounts
    /sdd:api           checkout-discounts
    /sdd:tasks         checkout-discounts
    /sdd:plan-tests    checkout-discounts
    /sdd:implement     checkout-discounts
    /sdd:review        checkout-discounts
    /sdd:ship          checkout-discounts
    ```
    - Кожен етап закінчується блоком: що зроблено, що прочитати перед продовженням, яку команду запускати далі. Перед наступною командою робите `/clear`: етап перечитує вхідні файли з диска [[sdd]].
    - Для UI-фіч між ними стають `/sdd:ux-flows` і `/sdd:screens`, для бекенду вони пропускаються самі. Окремий `test-plan.md` пишеться для фіч розміру M і більше, для менших план тестів лежить у `spec.md` [[sdd]].
    - SDD готує один PR на фічу, а ліміт [`pr-size`](steps.html#s2-prsize) рахує весь PR. Тримайте фічу малою (`/sdd:classify-size`), більшу ріжте на кроки через `/sdd:roadmap`. Ревʼю йде коміт за комітом: один коміт на задачу.
    - Codex і Cursor: той самий набір ставить `install.sh` з репозиторію плагіна, команди там звуться `$sdd-specify` і `sdd-specify` [[sdd]].

    **Те саме, інший інструмент.** Ті самі фази закривають GitHub Spec Kit (`uv tool install specify-cli`, далі `specify init <project> --integration copilot`) [[speckit]] і скіли Matt Pocock (`claude plugin install mattpocock-skills@claude-plugins-official`, далі `/setup-matt-pocock-skills`) [[mp]].

    | Фаза | SDD | GitHub Spec Kit | Скіли Matt Pocock |
    |---|---|---|---|
    | Специфікація | `/sdd:specify`, `/sdd:clarify` → `spec.md` | `/speckit-specify`, `/speckit-clarify` → `spec.md` | `/grill-with-docs` (інтервʼю, глосарій, ADR), далі `/to-spec`: специфікація йде в трекер задач |
    | Дизайн | `/sdd:design`, `/sdd:sequences`, `/sdd:data-model`, `/sdd:api` → `sad.md`, `openapi.yaml` | `/speckit-plan` → `plan.md`, `contracts/` | окремої команди немає, рішення лягають в ADR під час `/grill-with-docs` |
    | Задачі | `/sdd:tasks`, `/sdd:plan-tests` → `tasks.json` | `/speckit-tasks`, `/speckit-analyze` → `tasks.md` | `/to-tickets`: тікети із залежностями в трекері або у файлах |
    | Код | `/sdd:implement` | `/speckit-implement` | `/implement` або `/implement-spec`, усередині `/tdd` |
    | Ревʼю | `/sdd:review` | немає | `/code-review` |
    | PR | `/sdd:ship` | немає | `/pr` задає форму опису PR |

    Документи SDD лежать у `docs/features/<slug>/`, Spec Kit у `specs/NNN-feature/`. Pipeline і гейти від вибору інструмента не залежать.
    """, """
    ```md AGENTS.md: фрагмент для цього workflow
    ## Нова фіча
    - Без `docs/features/<slug>/tasks.json` код фічі не пиши. Якщо його немає, запропонуй почати з `/sdd:specify`.
    - Питання став на етапі специфікації. У коді не домислюй: якщо критерію приймання немає, зупинись і спитай.
    - Тест пиши першим і перевір, що він падає з очікуваної причини. Потім код.
    - Один коміт на задачу з `tasks.json`, з трейлерами `SDD-Task` і `SDD-AC`.
    - PR відкривай тільки після вердикту `PASS` від `/sdd:review`. Merge робить людина.
    ```
    """, "`ls docs/features/<slug>/` показує `spec.md`, `sad.md`, `tasks.json`. Команда `git log --oneline --grep='SDD-Task:' main..HEAD | wc -l` дає стільки комітів, скільки задач у `tasks.json`. У теці `_review/` лежить запис із вердиктом `PASS`.", vis='<div class="vis-row">' + filetree("vis-tree", "що лягає на диск і яка команда це пише", "docs/features/checkout-discounts/", [
        (1, "spec.md", "/sdd:specify", "f"), (1, "sad.md", "/sdd:design", "f"), (1, "adr/", "/sdd:design", "d"),
        (1, "data-model.md", "/sdd:data-model", "f"), (1, "migrations/", "/sdd:data-model", "d"),
        (1, "contracts/", "", "d"), (2, "openapi.yaml", "/sdd:api", "f"),
        (1, "tasks/", "/sdd:tasks", "d"), (1, "tasks.json", "/sdd:tasks", "f"),
        (1, "test-plan.md", "/sdd:plan-tests", "f"), (1, "_review/", "/sdd:review", "d"),
    ]) + prmock("vis-pr") + "</div>"))

    b.append(section("wf-bug", "Баг та інцидент", "Правило одне: без знайденої першопричини жодного фікса. Якщо прод лежить, спершу відкат, розслідування потім.", BUG, """
    Давайте агенту тільки логи цього інциденту і модуль, де впало. Що довший вхід, то гірша відповідь: так поводяться всі 18 моделей у дослідженні Chroma [[chroma]].

    ```bash вирізка логів під інцидент: приклад для JSON-логів, підставте своє джерело
    $ jq -c 'select(.trace_id == "4bf92f3577b34da6")' app.log > incident.log
    $ wc -l incident.log        # має вийти кілька сотень рядків
    $ claude --permission-mode plan "Знайди першопричину. Логи: incident.log. Модуль: src/billing/. Код не змінюй."
    ```
    - Відкат: одна команда в runbook і хто має право її виконати. Для merge-коміту в `main` це `git revert -m 1 <sha>` і PR, для релізів за тегами повторний деплой попереднього тега.
    - У SDD той самий шлях закриває `/sdd:fix`: відтворення, тест, що падає, мінімальний фікс через гейт, правка специфікації [[sdd]].
    """, """
    ```md AGENTS.md: фрагмент для цього workflow
    ## Баг та інцидент
    - Спершу першопричина в `docs/incidents/NNN.md`: симптом, ланцюжок викликів з `path:line`, чому тести це пропустили.
    - До підтвердження причини людиною код не змінюй.
    - Перший коміт: тільки тест, який відтворює баг і падає. Другий коміт: фікс.
    - Не лагодь нічого поза причиною інциденту. Знайшов суміжну проблему: запиши в `docs/incidents/NNN.md` розділ «Суміжне».
    - Рішення про відкат і про merge ухвалює черговий. Сам не відкочуй і не зливай.
    ```
    ```md .github/pull_request_template.md: додаткові поля для фікса
    ## Першопричина
    <!-- посилання на docs/incidents/NNN.md -->
    ## Доказ відтворення
    <!-- посилання на червоний run CI на коміті з тестом -->
    ## Відкат
    <!-- як відкотити цю зміну: команда або тег -->
    ```
    """, "У PR є посилання на run, де `test` червоний на коміті з тестом. Через 30 днів після інциденту той самий алерт не спрацьовував.", with_seq=True, vis=gitgraph("vis-git")))

    b.append(section("wf-release", "Реліз", "Агент готує тексти і стежить за релізом. Викатувати, відкочувати чи лагодити вирішують люди, і технічно агент у прод писати не може.", RELEASE, """
    ```bash реліз руками власника
    $ gh release create v1.4.0 --draft --generate-notes --notes-start-tag v1.3.0
    $ gh workflow run deploy.yml --ref v1.4.0
    $ gh run watch
    $ gh release edit v1.4.0 --draft=false
    ```
    До першого релізу з агентом:

    - GitHub Environment `production`: Settings → Environments → New environment → Required reviewers (до 6 людей або команд) і Prevent self-review [[gh_env]]. У приватних репозиторіях на планах Free, Pro і Team required reviewers недоступні, потрібен Enterprise [[gh_envref]].
    - Деплой у хмару через OIDC: `permissions: id-token: write`, без постійних ключів у secrets [[gh_oidc]].
    - Агенту окремий read-only токен до моніторингу, MCP-сервер у allowlist. Токена з правом деплою в його середовищі немає.
    - Пороги зупинки записані в runbook до релізу: частка помилок, затримка p95, тривалість вікна спостереження.
    """, """
    ```md AGENTS.md: фрагмент для цього workflow
    ## Реліз
    - Changelog пиши з `git log <prev-tag>..HEAD` і закритих задач. Кожен пункт: що змінилось для користувача, посилання на PR.
    - Зміни, які ламають сумісність, винось нагору окремим розділом.
    - Workflow у `.github/workflows/` міняй тільки через PR, який схвалює @org/platform.
    - Під час релізу ти тільки читаєш логи й метрики. Деплой і відкат запускає людина.
    - Відхилення від порогів з `docs/runbook/release.md`: одразу повідом власника релізу, додай причину, diff і два варіанти дій.
    ```
    """, "Навчальний реліз у staging: агент без схвалення людини не може ні запустити `deploy.yml` у production, ні опублікувати реліз. Навчальний відкат вкладається в ціль відновлення.", with_seq=True, vis=canary("vis-canary")))

    b.append(section("wf-legacy", "Рефакторинг або легасі", "Одразу переписати старий модуль агент погодиться охоче, і потім ніхто не скаже, що саме зламалось. Тому спершу розвідка з доказами, план і тести на поточну поведінку.", LEGACY, """
    ```md docs/spikes/001-звідки-приходять-дані.md: формат спайка
    # Питання
    Звідки `InvoiceBuilder` бере ставку податку?
    # Висновок
    З таблиці `tax_rates` через `TaxRepo.current()`, з кешем на 24 години.
    # Докази
    - src/billing/invoice_builder.ts:142  виклик `TaxRepo.current()`
    - src/billing/tax_repo.ts:31          TTL кешу 86400
    - лог prod 2026-11-20, trace 4bf92f35: ставка не змінилась після оновлення таблиці
    # Чого не знаю
    Чи читає цю таблицю ще хтось, крім billing.
    ```
    ```json .claude/settings.local.json: сесія виконавця не читає старий модуль [[cc_perm]]
    {
      "permissions": {
        "deny": ["Read(./src/legacy/**)"]
      }
    }
    ```
    Deny-правило зупиняє файлові інструменти і команди, де шлях названо прямо. Рекурсивний пошук по теці воно не зупиняє, тому в завданні виконавцю теж напишіть, що старий код закрито [[cc_example]]. Мутаційний прогін для гейта 8: [команди](steps.html#s3-mutation).
    """, """
    ```md AGENTS.md: фрагмент для цього workflow
    ## Рефакторинг і легасі
    - У режимі розвідки нічого не змінюй. Результат: `docs/spikes/NNN-<питання>.md` за шаблоном.
    - Висновок без доказу (`path:line`, лог або тест) не записуй.
    - План у `docs/refactor/PLAN.md`: кроки, порядок, розділ «Не чіпаємо».
    - До першої зміни поведінки має бути злитий PR з тестами на поточну поведінку модуля.
    - Один крок плану = один PR. Знайшов розбіжність плану з кодом: зупинись і онови план окремим PR.
    ```
    """, "Три випадкові посилання `path:line` зі спайків відкриваються і підтверджують висновок. Мутаційний прогін на модулі тримає вписаний поріг. У PR виконавця diff не чіпає файли з розділу «Не чіпаємо».", vis=access("vis-acc")))

    b.append(h2("wf-own", "Свій workflow за тим самим форматом"))
    b.append(blocks("""
    Для кожного процесу, який ви віддаєте агенту, запишіть у репозиторії таблицю з тими самими колонками: крок, хто, що робить, вхід, вихід, гейт. Потім перенесіть гейти з таблиці в налаштування:

    | Гейт у таблиці | Де він живе технічно |
    |---|---|
    | людина читає документ перед наступним етапом | інструмент не стартує без файла попереднього етапу; або approve у PR з документом |
    | людина схвалює код | ruleset `main`: required approvals, CODEOWNERS, `require_last_push_approval` |
    | автоматична перевірка | job у CI, назва в `required_status_checks` |
    | людина схвалює деплой | GitHub Environment з Required reviewers |
    | агент не чіпає X | deny-правило в налаштуваннях агента плюс CODEOWNERS на X |

    Гейт, якого немає в налаштуваннях, агент пропустить на третьому кроці, коли людини поруч уже не буде.
    """))

    lead = ("Чотири процеси від входу до результату як pipeline: етапи, команди, файли на виході і місця, де робота зупиняється до рішення людини. "
            "Під кожним команди для копіювання, перевірка і згорнуті деталі: таблиця кроків та текст для `AGENTS.md`.")
    return page("workflows.html", "4 workflow", lead, "\n".join(b),
                desc="Pipeline чотирьох процесів з агентом: нова фіча через SDD, баг та інцидент, реліз, рефакторинг легасі. Етапи, команди, файли і гейти.")
