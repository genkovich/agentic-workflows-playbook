from lib import blocks, h2, h3, page
from diagrams import seq

H = ("h", "Людина", "власник задачі", "human")
A = ("a", "Агент", "локально, свій worktree", "agent")
G = ("g", "GitHub", "PR, ruleset main", "sys")
C = ("c", "CI", "GitHub Actions", "sys")
R = ("r", "AI-ревʼюер", "Comment review", "sys")
P = ("p", "Прод", "деплой, моніторинг", "sys")

FEATURE = dict(
    id="dg-feature", title="нова фіча: специфікація → план → задачі → код", lw=176,
    lanes=[H, A, G, C, R],
    steps=[
        dict(frm="h", to="a", msg="/speckit-specify <ідея>", note="агент ставить питання до коду", what="Описує, що треба отримати, і відповідає на питання агента", inp="ідея, обмеження", out="`specs/NNN-feature/spec.md`"),
        dict(frm="a", to="g", msg="gh pr create --draft", note="гілка spec/NNN-feature", what="Відкриває PR тільки з документом, без коду", inp="`spec.md`", out="docs-PR"),
        dict(frm="h", gate="human", msg="approve spec.md", what="Читає специфікацію, перевіряє критерії приймання", inp="docs-PR", out="approve на коміті", gate_txt="без approve агент не переходить до плану"),
        dict(frm="a", msg="/speckit-plan → plan.md, contracts/", what="Пише технічний план: модель даних, контракти, ризики", inp="`spec.md`, `AGENTS.md`", out="`plan.md`, `data-model.md`, `contracts/`"),
        dict(frm="h", gate="human", msg="approve plan.md", what="Перевіряє архітектурні рішення і контракти", inp="новий коміт у docs-PR", out="approve", gate_txt="попередній approve знято новим комітом"),
        dict(frm="a", msg="/speckit-tasks → tasks.md", what="Розбиває план на підзадачі з командою перевірки в кожній", inp="`plan.md`", out="`tasks.md`"),
        dict(frm="h", gate="human", msg="approve tasks.md + merge", what="Перевіряє розмір і порядок підзадач, зливає docs-PR", inp="`tasks.md`", out="документи в `main`", gate_txt="код починається тільки після merge"),
        dict(frm="a", msg="test (red) → code → make verify", note="/speckit-implement, одна підзадача", what="Пише тест, що падає, окремим комітом, потім код до зеленого", inp="підзадача з `tasks.md`", out="2+ коміти в гілці", gate_txt="хук з лінтером після кожної правки"),
        dict(frm="a", to="g", msg="gh pr create --draft --fill", what="Відкриває PR на одну підзадачу", inp="гілка", out="draft PR"),
        dict(frm="g", to="c", msg="lint test build secret-scan pr-size", what="Запускає перевірки на кожен push", inp="код PR", out="статуси"),
        dict(frm="g", gate="auto", msg="required checks", what="Ruleset блокує merge до зелених чеків", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="r", to="g", msg="inline comments", style="ret", what="Тріаж: куди людині дивитись найперше", inp="diff, `spec.md`", out="коментарі", gate_txt="не блокує"),
        dict(frm="h", gate="human", msg="approve + merge", who="Людина (не автор)", what="Звіряє зміну з критеріями приймання і зливає", inp="PR, тріаж", out="коміт у `main`", gate_txt="CODEOWNERS, `require_last_push_approval`"),
    ],
    frames=[dict(a=7, b=11, kind="loop", label="на кожну підзадачу з tasks.md", lanes=(1, 4))],
)

BUG = dict(
    id="dg-bug", title="баг та інцидент: відкат → першопричина → тест → фікс", lw=176,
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
)

RELEASE = dict(
    id="dg-release", title="реліз: тексти → деплой → нагляд → рішення", lw=176,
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
)

LEGACY = dict(
    id="dg-legacy", title="рефакторинг або легасі: спайки → докази → план → тести → код", lw=176,
    lanes=[H, ("a", "Агент-розвідник", "read-only, plan mode", "agent"), ("b", "Агент-виконавець", "нова сесія, свій worktree", "agent"), G, C],
    steps=[
        dict(frm="h", to="a", msg="питання спайка", note="звідки дані, хто викликає, що без перевірки", what="Формулює 3-5 питань до модуля", inp="модуль, симптоми", out="список питань"),
        dict(frm="a", msg="docs/spikes/NNN-<питання>.md", note="висновок + доказ path:line", what="Досліджує код без правок, на кожен висновок дає доказ", inp="код, логи, `git log`", out="файл спайка на кожне питання"),
        dict(frm="h", gate="human", msg="перевірка 3 доказів", what="Відкриває три випадкові посилання і звіряє з кодом", inp="спайки", out="спайки прийнято", gate_txt="висновок без доказу повертається"),
        dict(frm="a", msg="docs/refactor/PLAN.md", note="що, порядок, чого не чіпаємо", what="Складає план змін малими кроками", inp="прийняті спайки", out="`PLAN.md`"),
        dict(frm="a", msg="звірка PLAN.md з кодом", note="чистий контекст", what="Окремим проходом шукає розбіжності плану з кодом", inp="`PLAN.md`, код", out="список розбіжностей або «збігається»"),
        dict(frm="h", gate="human", msg="approve PLAN.md", what="Читає план разом із доказами", inp="PR з `PLAN.md`", out="план у `main`", gate_txt="CODEOWNERS модуля"),
        dict(frm="a", to="g", msg="PR: characterization tests", note="поточна поведінка, гроші й права спершу", what="Фіксує тестами те, як модуль працює зараз", inp="`PLAN.md`", out="PR тільки з тестами"),
        dict(frm="c", gate="auto", msg="test + mutation score ≥ поріг", what="Тести зелені, мутації в модулі тести валять", inp="PR з тестами", out="тести на поточну поведінку в `main`", gate_txt="`stryker run --mutate` на модулі"),
        dict(frm="h", to="b", msg="PLAN.md + deny Read(./src/legacy/**)", what="Запускає нову сесію: план і тести є, старий код закрито", inp="план, тести", out="сесія виконавця"),
        dict(frm="b", msg="крок плану → make verify", what="Пише новий код за планом, старий не читає", inp="один крок `PLAN.md`", out="коміти"),
        dict(frm="b", to="g", msg="gh pr create --draft --fill", note="один крок плану = один PR", what="Відкриває малий PR", inp="гілка", out="draft PR"),
        dict(frm="g", gate="auto", msg="required checks", what="Тести на поточну поведінку лишаються зеленими", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="h", gate="human", msg="approve + merge", what="Звіряє PR з кроком плану", inp="PR, `PLAN.md`", out="крок плану закрито", gate_txt="CODEOWNERS, `require_last_push_approval`"),
    ],
    frames=[dict(a=9, b=12, kind="loop", label="на кожен крок PLAN.md", lanes=(0, 4))],
)


def build():
    b = []
    b.append(blocks("""
    | Workflow | Вхід | Вихід | Гейти людини |
    |---|---|---|---|
    | [Нова фіча](#wf-feature) | ідея або задача | PR на кожну підзадачу | spec, plan, tasks, merge |
    | [Баг та інцидент](#wf-bug) | алерт або тікет | злитий фікс або відкат | відкат, першопричина, merge |
    | [Реліз](#wf-release) | тег і список змін | реліз у проді з текстами | тексти, деплой, відкат або фікс |
    | [Рефакторинг або легасі](#wf-legacy) | старий модуль | зміни за планом під тестами | докази, план, merge |

    На діаграмах чорна плашка це рішення людини, зелена рамка це автоматичний гейт. Номери на діаграмі збігаються з номерами в таблиці під нею. Гейти репозиторію (ruleset, CODEOWNERS, required checks) налаштовуються один раз на [кроці 2](steps.html#s2-gates).
    """))

    # ---------------- feature
    b.append(h2("wf-feature", "Нова фіча", "Спершу документ, який перевірила людина, потім код. Сторінку специфікації прочитати швидше, ніж дві тисячі рядків diff."))
    b.append(seq(FEATURE))
    b.append(h3("wf-feature-tools", "Чим це запускається", toc=False))
    b.append(blocks("""
    | Інструмент | Встановлення | Команди | Що лягає в репозиторій |
    |---|---|---|---|
    | GitHub Spec Kit [[speckit]] | `uv tool install specify-cli`, далі `specify init <project> --integration copilot` | `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement`; у Codex те саме через `$speckit-...` | `specs/NNN-feature/spec.md`, `plan.md`, `data-model.md`, `contracts/`, `tasks.md` |
    | Kiro [[kiro]] | вбудовано в IDE | режим Specs | `.kiro/specs/<feature>/requirements.md`, `design.md`, `tasks.md` |
    | OpenSpec [[openspec]] | `npm install -g @fission-ai/openspec@latest`, далі `openspec init` | `/openspec-propose <зміна>`, `/openspec-apply-change`, `/openspec-archive-change` | `openspec/changes/<зміна>/proposal.md`, `specs/`, `design.md`, `tasks.md` |
    | genkovich/sdd [[sdd]] | плагін для Claude Code | `/sdd:specify`, `/sdd:design`, `/sdd:tasks`, `/sdd:implement`, `/sdd:review` | `docs/features/<slug>/spec.md`, `sad.md`, `tasks.json` |

    BMAD Method і Superpowers з ефіру побудовані за тією самою послідовністю фаз. Беріть той інструмент, який лягає на ваш процес і на агента, з яким команда вже працює.

    ```md AGENTS.md: фрагмент для цього workflow
    ## Нова фіча
    - Без злитого `specs/<feature>/tasks.md` код фічі не пиши. Якщо його немає, запропонуй почати зі специфікації.
    - Питання став на етапі специфікації. У коді не домислюй: якщо критерію приймання немає, зупинись і спитай.
    - Одна підзадача з `tasks.md` = одна гілка = один PR до 400 змінених рядків.
    - Спершу коміт з тестом, який падає, потім коміт з кодом. У PR дай посилання на обидва.
    - Перед `gh pr create` запусти `make verify`. Червоний PR не відкривай.
    ```
    """))
    b.append(blocks("""
    **Перевірка.** `git log --oneline -- specs/` показує, що коміт зі `spec.md` старший за перший коміт з кодом фічі. У кожному PR є коміт, на якому job `test` червоний, і наступний, на якому зелений.
    """))

    # ---------------- bug
    b.append(h2("wf-bug", "Баг та інцидент", "Правило одне: без знайденої першопричини жодного фікса. Якщо прод лежить, спершу відкат, розслідування потім."))
    b.append(seq(BUG))
    b.append(blocks("""
    **Контекст.** Давайте агенту тільки логи цього інциденту і модуль, де впало. Що довший вхід, то гірша відповідь: так поводяться всі 18 моделей у дослідженні Chroma [[chroma]].

    ```bash вирізка логів під інцидент: приклад для JSON-логів, підставте своє джерело
    $ jq -c 'select(.trace_id == "4bf92f3577b34da6")' app.log > incident.log
    $ wc -l incident.log        # має вийти кілька сотень рядків
    $ claude --permission-mode plan "Знайди першопричину. Логи: incident.log. Модуль: src/billing/. Код не змінюй."
    ```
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
    **Відкат.** Запишіть у runbook одну команду і хто має право її виконати. Для merge-коміту в `main`: `git revert -m 1 <sha>` і PR; для релізів за тегами: повторний деплой попереднього тега.

    **Перевірка.** У PR є посилання на run, де `test` червоний на коміті з тестом. Через 30 днів після інциденту той самий алерт не спрацьовував.
    """))

    # ---------------- release
    b.append(h2("wf-release", "Реліз", "Агент готує тексти і стежить за релізом. Викатувати, відкочувати чи лагодити вирішують люди, і технічно агент у прод писати не може."))
    b.append(seq(RELEASE))
    b.append(blocks("""
    **Що налаштувати до першого релізу з агентом:**

    - GitHub Environment `production`: Settings → Environments → New environment → Required reviewers (до 6 людей або команд) і Prevent self-review [[gh_env]]. У приватних репозиторіях на планах Free, Pro і Team required reviewers недоступні, потрібен Enterprise [[gh_envref]].
    - Деплой у хмару через OIDC: `permissions: id-token: write`, без постійних ключів у secrets [[gh_oidc]].
    - Доступ агента до моніторингу: окремий read-only токен, MCP-сервер у allowlist. Токена з правом деплою в середовищі агента немає.
    - Пороги зупинки записані в runbook до релізу: частка помилок, затримка p95, тривалість вікна спостереження.

    ```bash реліз руками власника
    $ gh release create v1.4.0 --draft --generate-notes --notes-start-tag v1.3.0
    $ gh workflow run deploy.yml --ref v1.4.0
    $ gh run watch
    $ gh release edit v1.4.0 --draft=false
    ```
    ```md AGENTS.md: фрагмент для цього workflow
    ## Реліз
    - Changelog пиши з `git log <prev-tag>..HEAD` і закритих задач. Кожен пункт: що змінилось для користувача, посилання на PR.
    - Зміни, які ламають сумісність, винось нагору окремим розділом.
    - Workflow у `.github/workflows/` міняй тільки через PR, який схвалює @org/platform.
    - Під час релізу ти тільки читаєш логи й метрики. Деплой і відкат запускає людина.
    - Відхилення від порогів з `docs/runbook/release.md`: одразу повідом власника релізу, додай причину, diff і два варіанти дій.
    ```
    **Перевірка.** Навчальний реліз у staging: агент без схвалення людини не може ні запустити `deploy.yml` у production, ні опублікувати реліз. Навчальний відкат вкладається в ціль відновлення.
    """))

    # ---------------- legacy
    b.append(h2("wf-legacy", "Рефакторинг або легасі", "Одразу переписати старий модуль агент погодиться охоче, і потім ніхто не скаже, що саме зламалось. Тому спершу розвідка з доказами, план і тести на поточну поведінку."))
    b.append(seq(LEGACY))
    b.append(blocks("""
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
    Deny-правило зупиняє файлові інструменти і команди, де шлях названо прямо. Рекурсивний пошук по теці воно не зупиняє, тому в завданні виконавцю теж напишіть, що старий код закрито [[cc_example]].

    ```md AGENTS.md: фрагмент для цього workflow
    ## Рефакторинг і легасі
    - У режимі розвідки нічого не змінюй. Результат: `docs/spikes/NNN-<питання>.md` за шаблоном.
    - Висновок без доказу (`path:line`, лог або тест) не записуй.
    - План у `docs/refactor/PLAN.md`: кроки, порядок, розділ «Не чіпаємо».
    - До першої зміни поведінки має бути злитий PR з тестами на поточну поведінку модуля.
    - Один крок плану = один PR. Знайшов розбіжність плану з кодом: зупинись і онови план окремим PR.
    ```
    **Перевірка.** Три випадкові посилання `path:line` зі спайків відкриваються і підтверджують висновок. Мутаційний прогін на модулі тримає вписаний поріг ([команди](steps.html#s3-mutation)). У PR виконавця diff не чіпає файли з розділу «Не чіпаємо».
    """))

    b.append(h2("wf-own", "Свій workflow за тим самим форматом"))
    b.append(blocks("""
    Для кожного процесу, який ви віддаєте агенту, запишіть у репозиторії таблицю з тими самими колонками: крок, хто, що робить, вхід, вихід, гейт. Потім перенесіть гейти з таблиці в налаштування:

    | Гейт у таблиці | Де він живе технічно |
    |---|---|
    | людина схвалює документ | approve у PR з документом, `dismiss_stale_reviews_on_push` |
    | людина схвалює код | ruleset `main`: required approvals, CODEOWNERS, `require_last_push_approval` |
    | автоматична перевірка | job у CI, назва в `required_status_checks` |
    | людина схвалює деплой | GitHub Environment з Required reviewers |
    | агент не чіпає X | deny-правило в налаштуваннях агента плюс CODEOWNERS на X |

    Гейт, якого немає в налаштуваннях, агент пропустить на третьому кроці, коли людини поруч уже не буде.
    """))

    lead = ("Чотири процеси від входу до результату: хто що робить, які файли й команди на кожному кроці і де робота зупиняється до рішення людини. "
            "Під кожною діаграмою таблиця тих самих кроків і текст для `AGENTS.md`.")
    return page("workflows.html", "4 workflow", lead, "\n".join(b),
                desc="Sequence-діаграми чотирьох процесів з агентом: нова фіча, баг та інцидент, реліз, рефакторинг легасі. Кроки, файли, команди і гейти.")
