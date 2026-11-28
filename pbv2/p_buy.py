from lib import CHECKED, blocks, h2, h3, page


def build():
    b = []
    b.append(h2("plans", "Що в якому плані", f"Перевірено {CHECKED} за сторінками pricing і документацією. Цін тут немає навмисно: вони міняються частіше за набір функцій, дивіться за посиланнями."))
    b.append(blocks("""
    У Claude, ChatGPT і Cursor правило вибору однакове. Молодший бізнес-план дає SSO, заборону тренування на ваших даних, базові політики і ліміт витрат. Enterprise потрібен, коли Security вимагає хоча б одне з: автоматичний offboarding через SCIM, audit log, різні політики для різних груп, керування строком зберігання даних. У GitHub рішення складається з двох частин: адмін-функції Copilot однакові в Business і Enterprise, а SSO і SCIM залежать від плану самого GitHub.
    """))

    b.append(h3("plan-claude", "Claude: Team і Enterprise"))
    b.append(blocks("""
    | Можливість | Team | Enterprise | Де вмикається або деталі |
    |---|---|---|---|
    | SSO (SAML) | так | так | Organization settings → Authentication → Setup SSO [[cl_sso]] |
    | Верифікація домену, заборона нових організацій на домені | так | так | [[cl_pricing]] |
    | JIT provisioning: акаунт створюється при першому вході через SSO | так | так | [[cl_scim]] |
    | SCIM | ні | так | [[cl_scim]] |
    | Domain capture: перенести наявні акаунти з вашого домену | ні | так | на Team можна тільки заборонити нові особисті акаунти [[cl_domain]] |
    | Кастомні ролі, групи | ні | так | Organization settings → Roles, Groups; групи синхронізуються через SCIM [[cl_groups]] |
    | Audit log, Compliance API | ні | так | Organization settings → Data and Privacy → Export logs, історія 180 днів [[cl_audit]] |
    | Дані не йдуть на тренування | так | так | за замовчуванням для комерційних планів [[cc_data]] |
    | Zero Data Retention | ні | окремо | у стандартний Enterprise не входить, вмикає Anthropic для кваліфікованих акаунтів [[cc_zdr]] |
    | Керовані налаштування Claude Code із сервера | так | так | Team: одна конфігурація на організацію; Enterprise: окрема на групу [[cc_server]] |
    | Ліміт витрат | частково | так | Team: на організацію, на людину є не всюди; Enterprise: організація, група, людина [[cl_spend, cl_groups]] |
    | Аналітика Claude Code | так | так | дашборд в обох; Analytics API тільки в Enterprise [[cc_analytics]] |
    | Керований Code Review для PR | так | так | Organization settings → Claude Ship [[cc_review]] |

    Claude Code входить у кожен seat Team (Standard і Premium відрізняються обсягом використання). У новому Enterprise seat один, а використання рахується окремо за API-тарифами [[cl_seats]]. У довідці Anthropic є розбіжність: сторінка про план Team згадує domain capture і рольові права, а pricing і стаття про domain claiming відносять їх до Enterprise. Плануйте за pricing.
    """))

    b.append(h3("plan-openai", "ChatGPT і Codex: Business і Enterprise"))
    b.append(blocks("""
    | Можливість | Business | Enterprise | Де вмикається або деталі |
    |---|---|---|---|
    | SAML SSO | так | так | [[oa_pricing]] |
    | SCIM | ні | так | [[oa_pricing, cx_life]] |
    | Верифікація домену | частково | так | джерела OpenAI розходяться: pricing каже «так» для Business, таблиця функцій Codex каже «ні». Уточнюйте до закупівлі [[oa_pricing, cx_pricing]] |
    | RBAC, кастомні ролі | ні | так | [[cx_life]] |
    | Compliance API, audit log | ні | так | [[cx_pricing]] |
    | Дані не йдуть на тренування | так | так | за замовчуванням [[oa_privacy]] |
    | Керування строком зберігання | ні | так | [[oa_privacy]] |
    | Керовані вимоги Codex із хмари | так | так | Admin Console → Agent security → Requirements [[cx_managed]] |
    | Codex Cloud | так | так | в Enterprise вимкнено, доки адмін не ввімкне [[oa_plan]] |
    | Аналітика Codex, Analytics API | ні | так | [[cx_pricing]] |
    | Ліміт витрат | так | так | Business: ліміт кредитів на тип seat і на людину; Enterprise: workspace, група, людина [[oa_spend_b, oa_spend_e]] |

    Zero Data Retention в OpenAI це контроль API-платформи, який дають за погодженням. На вхід через ChatGPT він не поширюється: там діють налаштування зберігання workspace [[oa_data, cx_auth]]. Тому рішення «Codex через вхід ChatGPT чи через API-ключ» це ще й рішення про режим зберігання даних.
    """))

    b.append(h3("plan-github", "GitHub і Copilot"))
    b.append(blocks("""
    У документації GitHub набір адмін-функцій Copilot Business і Copilot Enterprise однаковий. Різниця в обсязі включених кредитів і пріоритеті доступу до моделей, і Enterprise розрахований на GitHub Enterprise Cloud [[gh_plans]]. Більшість того, що питає Security, залежить від плану самого GitHub.

    | Можливість | Що для цього потрібно |
    |---|---|
    | Політики Copilot, content exclusion, вибір моделей, MCP-політика | Copilot Business або Enterprise; вкладка AI controls або налаштування організації [[gh_policies, gh_excl]] |
    | Audit log дій Copilot і агентів | Copilot Business або Enterprise; 180 днів, далі стрім у SIEM [[gh_audit]] |
    | Метрики використання: дашборд і REST API | Copilot Business або Enterprise; політика «Copilot usage metrics» увімкнена [[gh_metrics]] |
    | Бюджети: на людину, організацію, cost center | Copilot Business або Enterprise; Billing & Licensing → Budgets and alerts [[gh_budgets, gh_budget_how]] |
    | Cloud agent, code review | усі платні плани Copilot [[gh_plans]] |
    | Дані не йдуть на тренування | Copilot Business і Enterprise. На особистих планах GitHub може використовувати дані взаємодії [[gh_train]] |
    | SAML SSO, SCIM | GitHub Enterprise Cloud, до плану Copilot не входить [[gh_ghplans, gh_saml]] |
    | Акаунти під повним керуванням IdP | Enterprise Managed Users у GitHub Enterprise Cloud [[gh_emu]] |
    | Push protection і secret scanning у приватних репозиторіях | продукт GitHub Secret Protection, план Team або Enterprise [[gh_ghas]] |
    | Dependency review у приватних репозиторіях | продукт GitHub Code Security [[gh_depreview]] |
    | Rulesets у приватних репозиторіях | GitHub Team або Enterprise [[gh_rules]] |
    | Required reviewers на environment у приватних репозиторіях | GitHub Enterprise [[gh_envref]] |

    Copilot рахує використання в AI credits. Автодоповнення коду кредитів не витрачає і працює навіть при бюджеті 0 [[gh_billing]].
    """))

    b.append(h3("plan-cursor", "Cursor: Teams і Enterprise"))
    b.append(blocks("""
    | Можливість | Teams | Enterprise | Де вмикається або деталі |
    |---|---|---|---|
    | SSO (SAML 2.0) | так | так | дашборд → Single Sign-On (SSO); на pricing позначено як SAML/OIDC, кроки в документації є тільки для SAML [[cu_sso, cu_pricing]] |
    | Верифікація домену | так | так | Domain Verification Settings [[cu_sso]] |
    | SCIM | ні | так | потребує активного SSO [[cu_scim]] |
    | Privacy Mode на всю команду | так | так | Enterprise: увімкнено за замовчуванням; адмін може заборонити вимикати [[cu_privacy]] |
    | Audit log | ні | так | дашборд → Audit Log, експорт у CSV [[cu_dash]] |
    | Usage analytics | так | так | Analytics API тільки в Enterprise [[cu_analytics]] |
    | Ліміт витрат на команду | так | так | Additional usage credits → Monthly additional usage limit [[cu_teams_pricing]] |
    | Ліміти по групах | ні | так | [[cu_pricing]] |
    | Керування моделями, repository blocklist, MCP allowlist | ні | так | [[cu_models]] |
    | Політики Run Mode, браузера і мережі | ні | так | [[cu_pricing, cu_safety]] |
    | Cloud agents, Bugbot | так | так | [[cu_pricing]] |

    Про ліміт на окрему людину в плані Teams документація Cursor суперечить сама собі: одна сторінка описує ліміт на учасника і винятки, інша тільки один ліміт на команду. Перевірте у своєму дашборді до старту. MDM-політика `AllowedTeamId` описана як можливість Enterprise [[cu_iam]].
    """))

    b.append(h2("identity", "Доступ через групи IdP"))
    b.append(blocks("""
    | Група в IdP | Що дає | До чого привʼязана |
    |---|---|---|
    | `ai-agents-pilot` | seat в AI-інструменті | Claude і Cursor Enterprise: група через SCIM; GitHub: команда організації, на яку призначено seat Copilot; на молодших планах: SSO плюс JIT |
    | `ai-agents-admins` | адмін-ролі з [кроку 0](steps.html#s0-owner) | Owner у Claude, workspace admin у ChatGPT, organization owner у GitHub, team admin у Cursor |
    | `ai-agents-background` | право запускати фонових агентів | команда GitHub з write-доступом тільки до репозиторіїв з пілота: і Copilot, і Claude Code Action запускаються лише користувачами з write-доступом [[gh_risks, cl_action]] |

    - З Enterprise-планами групи з IdP можна використати далі: окремі керовані налаштування Claude Code на групу [[cc_server]], ліміти витрат на групу в Claude, ChatGPT і Cursor [[cl_groups, oa_spend_e, cu_scim]].
    - Без SCIM offboarding ручний. Поставте щомісячну звірку: список seat в адмінці проти складу групи в IdP.
    - SAML SSO в GitHub не замінює особистий акаунт: людина й далі входить своїм акаунтом, привʼязаним до IdP. Повний контроль дає тільки Enterprise Managed Users [[gh_saml]].
    """))
    b.append(blocks("**Перевірка.** Видаліть тестового користувача з `ai-agents-pilot`. Зафіксуйте, через скільки хвилин він втрачає доступ у кожному інструменті, і запишіть це число в політику."))

    b.append(h2("personal", "Особисті акаунти на робочих машинах"))
    b.append(blocks("""
    | Інструмент | Механізм | Що потрібно |
    |---|---|---|
    | Claude Code | `forceLoginMethod` і `forceLoginOrgUUID` у керованих налаштуваннях [[cc_example, cc_setref]] | MDM або файл політики |
    | Codex | `allowed_login_methods`, `allowed_chatgpt_workspaces` у `requirements.toml`; з хмарної політики ці ключі ігноруються [[cx_managed]] | локальний файл або MDM |
    | Copilot | firewall: дозволити `*.business.githubcopilot.com` або `*.enterprise.githubcopilot.com`, заблокувати `*.individual.githubcopilot.com` [[gh_net]] | корпоративний firewall або proxy |
    | GitHub загалом | заголовок `sec-GitHub-allowed-enterprise` на proxy [[gh_proxy]] | Enterprise Managed Users |
    | Cursor | MDM-політика `AllowedTeamId` [[cu_iam, cu_deploy]] | MDM; описано для Enterprise |

    Готові фрагменти конфігів: [крок 0](steps.html#s0-personal).
    """))

    b.append(h2("data", "Дані: тренування і зберігання"))
    b.append(blocks("""
    | Вендор | Тренування на ваших даних | Зберігання | Нуль зберігання |
    |---|---|---|---|
    | Claude Team, Enterprise, API | ні, якщо ви самі не ввімкнули [[cc_data]] | стандартно 30 днів; локальні транскрипти в `~/.claude/projects/`, строк задає `cleanupPeriodDays` [[cc_data]] | ZDR для кваліфікованих Enterprise-акаунтів, окреме підключення; вимикає cloud sessions і Code Review [[cc_zdr]] |
    | ChatGPT Business, Enterprise, API | ні за замовчуванням [[oa_privacy]] | керування строком тільки в Enterprise; API: журнали моніторингу зловживань до 30 днів [[oa_data]] | ZDR тільки для API, за погодженням OpenAI [[oa_data]] |
    | Copilot Business, Enterprise | ні [[gh_train]] | у audit log немає локальних промптів [[gh_audit]] | у переглянутій документації окремий режим не описаний, уточнюйте в GitHub |
    | Cursor з Privacy Mode | ні; з провайдерами моделей угоди про нуль зберігання [[cu_datause]] | cloud agents зберігають код на час роботи [[cu_privacy]] | частина моделей поза ZDR-угодами, список у документації [[cu_privacy]] |

    **Перевірка.** У політиці записано для кожного інструмента: чи тренується вендор, скільки зберігає і хто з вашого боку це перевірив за сторінкою вендора, з датою.
    """))

    b.append(h2("budget", "Бюджет"))
    b.append(blocks("""
    Де ставляться ліміти: таблиця в [кроці 0](steps.html#s0-budget). Тут про те, як порахувати цифру.

    **Який ліміт жорсткий.** Перевірте це до старту, бо частина «бюджетів» тільки шле лист:

    - Copilot: бюджет на людину завжди зупиняє. Бюджет організації зупиняє тільки з прапорцем «Stop usage when budget limit is reached», без нього приходить сповіщення і витрати йдуть далі [[gh_budget_how]]. Бюджет не обмежує плату за ліцензії [[gh_budgets]].
    - OpenAI API: ліміт проєкту або організації зупиняє запити тільки з перемикачем «Enforce a hard limit» [[oa_api_spend]].
    - Claude API: місячний ліміт workspace у Console. Ліміт на окремого користувача підтримує тільки workspace Claude Code [[cl_ws]].
    - Cursor: коли ліміт команди вичерпано, платне додаткове використання зупиняється до наступного місяця або до зміни ліміту адміном [[cu_teams_pricing]].

    **Як порахувати вартість на людину.** Не беріть цифру з презентації вендора, виміряйте на своєму коді:

    1. На два тижні пілота ввімкніть телеметрію ([крок 0](steps.html#s0-audit)).
    2. Зніміть `claude_code.cost.usage` (USD) і `claude_code.active_time.total` у розрізі користувача [[cc_otel]]. За замовчуванням вартість рахується за цінами з прайсу; свою ставку задає налаштування `modelPricing` [[cc_costs]].
    3. Місячна оцінка на людину = середня денна вартість × 21 робочий день × коефіцієнт паралельності. Для кроку 1 коефіцієнт 1. Для кроку 2 множте на типову кількість одночасних сесій: кілька сесій кратно збільшують витрату токенів [[cc_agents]].
    4. Стеля організації = оцінка × кількість людей × запас (для старту 1,3). Ліміт на людину = найбільша з виміряних × 1,5. Коефіцієнти це орієнтир для першого місяця: переглядайте після кожного тижня пілота.
    5. Для фонових агентів рахуйте вартість на задачу: `--max-budget-usd` на запуск × очікувана кількість запусків на місяць ([крок 3](steps.html#s3-limits)).

    **Що бачить адмін без власної телеметрії.**

    | Інструмент | Де | Що показує |
    |---|---|---|
    | Claude Code | `claude.ai/analytics/claude-code` [[cc_analytics]] | прийняті рядки коду, частка прийнятих пропозицій, активні користувачі й сесії; внесок у PR (beta, потрібен GitHub App) |
    | Claude, організація | Settings → Analytics, звіт про витрати у CSV [[cl_analytics]] | запити, токени, витрати |
    | Codex | Admin Console → Analytics → Insights; окремий дашборд Codex тільки в Enterprise [[cx_insights, cx_pricing]] | повідомлення, кредити, активні користувачі |
    | Copilot | Insights → Copilot usage; REST API метрик [[gh_metrics]] | adoption, згенерований код, PR: створено, злито, медіана часу до merge |
    | Cursor | дашборд → Analytics; Admin API [[cu_analytics]] | використання по учасниках, витрати |

    **Перевірка.** Є таблиця: людина, виміряна денна вартість, місячна оцінка, ліміт. Сума оцінок не перевищує стелю організації. Тестовий користувач з лімітом 0 отримує відмову.
    """))

    b.append(h2("buy-list", "Список закупівлі"))
    b.append(blocks("""
    | Ситуація | AI-інструмент | GitHub | Власними силами |
    |---|---|---|---|
    | Пілот на 2-5 людей, вимоги: SSO в AI-інструмент, без тренування, ліміт | Claude Team, ChatGPT Business або Cursor Teams. Якщо обрали Copilot Business, SSO для нього означає GitHub Enterprise Cloud | GitHub Team плюс Secret Protection для приватних репозиторіїв. SAML для самого GitHub на цьому плані недоступний | файл керованих налаштувань через MDM, OTel collector, gitleaks у pre-commit |
    | Розкатка на відділ, вимоги: offboarding, audit log, політики по групах | Enterprise-план того самого інструмента | GitHub Enterprise Cloud: SAML, SCIM, required reviewers на environment | стрім audit log у SIEM, щомісячна звірка seat |
    | Фонові агенти (крок 3) | той самий план плюс бюджет на використання понад seat | Code Security для dependency review; одноразові раннери | LLM-суддя, evals, мутаційні тести |

    Один інструмент на пілот. Два інструменти це подвійна робота з політиками, і порівняння цифр «до» і «після» стає нечесним.
    """))

    lead = ("Які плани дають SSO, SCIM, audit log, заборону тренування і політики, що розробник не обійде. "
            "Як розкласти доступ по групах IdP, закрити особисті акаунти і порахувати бюджет на людину.")
    return page("buy.html", "Плани і доступ", lead, "\n".join(b),
                desc="Що входить у Team і Enterprise плани Claude, ChatGPT, GitHub Copilot і Cursor: SSO, SCIM, audit log, дані, ліміти витрат. Перевірено 28.11.2026.")
