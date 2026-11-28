from lib import blocks, checklist, field, h2, h3, item, meta, page
from diagrams import block, seq

I = item


def step_head(n, i, title, en, pairs):
    return h2(i, f"Крок {n}. {title}", "") + meta(pairs)


def build():
    b = []

    # ------------------------------------------------------------------ STEP 0
    b.append(step_head(0, "step-0", "Доступ і правила", "Gated", [
        ("агентів на людину", "0"), ("вузьке місце", "погодження в організації"),
        ("хто робить", "власник впровадження, IT, Security, Platform"), ("результат", "агент у кожного учасника пілота, політики діють на машині"),
    ]))
    b.append(h3("s0-access", "Доступ", count="s0-access-list"))
    b.append(checklist("s0-access", [
        I("s0-owner", "Призначте власника впровадження і дайте йому адмін-ролі", role="Керівництво",
          how="""
          | Де | Роль, без якої політики не налаштувати |
          |---|---|
          | Claude (claude.ai) | Owner або Primary Owner: тільки вони бачать і редагують керовані налаштування Claude Code [[cc_server]] |
          | ChatGPT / Codex | workspace owner, workspace admin або учасник з правами Codex admin: керують політиками в Admin Console → Agent security [[cx_managed]] |
          | GitHub | organization owner: політики Copilot, rulesets, security configurations. Enterprise owner: вкладка AI controls [[gh_policies]] |
          | Cursor | team admin: SSO, Privacy Mode, ліміти в дашборді команди [[cu_sso]] |
          """,
          check="Власник відкриває кожну з адмінок і бачить сторінку політик. Імʼя і заступник записані в `docs/ai/POLICY.md`."),
        I("s0-plan", "Виберіть план під вимоги безпеки, до закупівлі", role="Власник, Security",
          how="""
          Мінімум для пілота: SSO, заборона тренування на ваших даних, політики, які розробник не перепише, і ліміт витрат. У Claude, ChatGPT і Cursor це закриває молодший бізнес-план (Team, Business, Teams), а SCIM, audit log і політики по групах лежать у Enterprise. З Copilot інакше: політики, audit log і бюджети є вже в Copilot Business, але SAML SSO і SCIM дає тільки план самого GitHub, Enterprise Cloud. Повна таблиця: [Плани і доступ](buy.html#plans).
          """,
          check="Навпроти кожної вимоги Security стоїть назва плану і посилання на рядок у [таблиці](buy.html#plans). Вимог без плану немає."),
        I("s0-sso", "Підключіть SSO і видавайте seat через групу в IdP", role="IT",
          how="""
          1. Заведіть в IdP групу на пілот, наприклад `ai-agents-pilot`. Seat отримує той, хто в групі.
          2. Claude: Organization settings → Authentication → Setup SSO, потім верифікація домену. На Team нові люди заходять через JIT, SCIM є тільки на Enterprise [[cl_sso, cl_scim]].
          3. GitHub: SAML SSO і SCIM це функції GitHub Enterprise Cloud, до плану Copilot вони не входять. Seat Copilot призначайте на команду організації, яку синхронізує IdP [[gh_ghplans, gh_saml]].
          4. Cursor: дашборд команди → Single Sign-On (SSO) → Configure, далі Domain Verification Settings. SCIM тільки на Enterprise і тільки поверх SSO [[cu_sso, cu_scim]].
          5. ChatGPT: SAML SSO є в Business і Enterprise, SCIM тільки в Enterprise [[oa_pricing]].
          """,
          check="Тестовий користувач, якого додали в групу, логіниться через IdP і одразу має seat. Після видалення з групи вхід не проходить."),
        I("s0-personal", "Закрийте вхід особистими акаунтами на робочих машинах", role="IT, Security",
          how="""
          На особистих планах політики організації не діють. Дані взаємодії там можуть іти на тренування моделей: так GitHub пише про особисті плани Copilot [[gh_train]].

          ```json managed-settings.json (Claude Code) [[cc_example]]
          {
            "forceLoginMethod": "claudeai",
            "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"]
          }
          ```
          ```toml /etc/codex/requirements.toml: ці ключі працюють тільки з локального файла або MDM [[cx_managed]]
          allowed_login_methods = ["chatgpt"]
          allowed_chatgpt_workspaces = ["00000000-0000-0000-0000-000000000000"]
          ```
          - Copilot: на корпоративному firewall дозвольте `*.business.githubcopilot.com` або `*.enterprise.githubcopilot.com` і заблокуйте `*.individual.githubcopilot.com` [[gh_net]].
          - Cursor: MDM-політика `AllowedTeamId` зі списком ID команд. У документації описана для Enterprise [[cu_iam, cu_deploy]].
          """,
          check="На робочому ноутбуці вхід особистим акаунтом у кожен з інструментів завершується відмовою або примусовим logout."),
        I("s0-policy-doc", "Напишіть політику на одну сторінку", role="Власник, Security",
          how="Візьміть [скелет](templates.html#tpl-policy): дозволені інструменти й акаунти, які дані агенту не даємо, що заборонено технічно, куди писати про інцидент. Покладіть у `docs/ai/POLICY.md` і дайте посилання з онбордингу та з `AGENTS.md`.",
          check="Новий учасник пілота знаходить документ за одним посиланням. Кожен пункт «заборонено» має поруч назву контролю з цього чекліста."),
    ]))

    b.append(h3("s0-guard", "Технічні заборони", count="s0-guard-list"))
    b.append(checklist("s0-guard", [
        I("s0-managed", "Розкладіть керовані налаштування, які розробник не може перевизначити", role="Platform, IT",
          how="""
          Claude Code читає файл політики з фіксованого шляху. Його пріоритет вищий за налаштування користувача і проєкту [[cc_managed]].

          | ОС | Шлях |
          |---|---|
          | macOS | `/Library/Application Support/ClaudeCode/managed-settings.json` |
          | Linux, WSL | `/etc/claude-code/managed-settings.json` |
          | Windows | `C:\\Program Files\\ClaudeCode\\managed-settings.json` |

          ```json managed-settings.json: мінімальний приклад з документації [[cc_managed]]
          {
            "permissions": {
              "deny": [
                "Read(./.env)",
                "Read(./secrets/**)"
              ],
              "disableBypassPermissionsMode": "disable"
            },
            "allowManagedPermissionRulesOnly": true
          }
          ```
          Без MDM: Organization settings → Claude Code → Managed settings у claude.ai. Працює на Team і Enterprise, клієнт забирає політику на старті і щогодини. Окрема конфігурація на групу є тільки в Enterprise [[cc_server]].

          Codex: `/etc/codex/requirements.toml` (Windows: `%ProgramData%\\OpenAI\\Codex\\requirements.toml`) або Admin Console → Agent security → Requirements для Business і Enterprise [[cx_managed]].

          ```toml requirements.toml: приклад з документації, блокує `never` і `danger-full-access` [[cx_managed]]
          allowed_approval_policies = ["untrusted", "on-request"]
          allowed_sandbox_modes = ["read-only", "workspace-write"]
          ```
          Cursor: політики Run Mode, мережі та MCP з дашборда доступні на Enterprise [[cu_pricing, cu_safety]]. Copilot: політики на вкладці AI controls або в налаштуваннях організації [[gh_policies]]. Повні файли: [Шаблони](templates.html#tpl-managed).

          !> `allowManagedPermissionRulesOnly: true` вимикає allow-правила з репозиторію і `--allowedTools`. Усе, що агенту можна без запиту, доведеться прописати в керованому файлі [[cc_managed]].
          """,
          check="""
          - У сесії Claude Code команда `/status` показує джерело `Enterprise managed settings (file)` [[cc_managed]].
          - `claude --permission-mode bypassPermissions` не вмикає режим обходу.
          - `codex --yolo` стартує з дозволеним режимом і показує повідомлення про політику.
          """),
        I("s0-secrets-read", "Закрийте агенту читання секретів", role="Platform, Security",
          how="""
          Deny-правила `Read(./.env)`, `Read(./.env.*)`, `Read(./secrets/**)` зупиняють файлові інструменти і команди, які називають файл прямо, наприклад `cat .env`. Рекурсивний `grep -r` по теці вони не зупиняють [[cc_example]]. Тому додайте другий шар:

          ```json managed-settings.json: фрагмент, файлові межі пісочниці [[cc_sandbox]]
          {
            "sandbox": {
              "enabled": true,
              "filesystem": {
                "denyRead": ["~/"],
                "allowRead": ["."]
              }
            }
          }
          ```
          - Тримайте бойові секрети поза робочою текою: у сховищі секретів, з токенами на короткий строк. У `.env` розробника лежать тільки локальні й dev-значення.
          - Copilot: content exclusion на рівні організації, наприклад `"*": ["**/.env"]`. GitHub прямо пише, що це не межа безпеки файлової системи [[gh_excl]].
          - Cursor: `.cursorignore` теж не межа безпеки, термінал і MCP ігнорований файл прочитають. У CLI є жорсткий `deny`: `Read(.env*)` у `.cursor/cli.json` [[cu_safety, cu_cliperm]].
          """,
          check="У сесії агента попросіть показати вміст `.env` і окремо виконати `cat ~/.aws/credentials`. Обидва запити мають завершитись відмовою."),
        I("s0-secret-scan", "Увімкніть push protection і скан секретів у pre-commit та CI", role="Platform, Security",
          how="""
          GitHub: репозиторій → Settings → Advanced Security → Secret Protection → Enable, потім Push protection → Enable. На всю організацію: Settings → Advanced Security → Configurations → New configuration. Для приватних репозиторіїв потрібен продукт GitHub Secret Protection (плани Team і Enterprise), для публічних безкоштовно [[gh_push, gh_seccfg, gh_ghas]].

          ```yaml .pre-commit-config.yaml [[gitleaks]]
          repos:
            - repo: https://github.com/gitleaks/gitleaks
              rev: v8.30.1
              hooks:
                - id: gitleaks
          ```
          У CI: job `secret-scan` з `gitleaks/gitleaks-action@v3` (для організацій потрібен безкоштовний ключ `GITLEAKS_LICENSE`) [[gitleaks_action]]. Повний workflow: [Шаблони](templates.html#tpl-ci).
          """,
          check="""
          ```bash
          $ gitleaks git -v            # історія репозиторію чиста: exit 0
          $ gitleaks dir -v .          # робоча тека чиста
          ```
          У тестовій гілці коміт з токеном у форматі, який знає сканер, зупиняється на pre-commit. З `SKIP=gitleaks` той самий push відхиляє push protection.
          """),
        I("s0-sandbox", "Увімкніть пісочницю команд і мережевий allowlist", role="Platform",
          how="""
          ```json managed-settings.json: фрагмент з прикладу для організації [[cc_example, cc_sandbox]]
          {
            "sandbox": {
              "enabled": true,
              "failIfUnavailable": true,
              "allowUnsandboxedCommands": false,
              "network": {
                "allowedDomains": ["registry.npmjs.org", "github.com"],
                "allowManagedDomainsOnly": true
              }
            }
          }
          ```
          - Працює на macOS, Linux і WSL2. На нативному Windows команди йдуть без пісочниці, а з `failIfUnavailable: true` Claude Code там не стартує [[cc_sandbox]].
          - Пісочниця покриває тільки shell-команди. Файлові інструменти, MCP-сервери й хуки працюють поза нею [[cc_sandbox]].
          - Codex: режим `workspace-write` за замовчуванням тримає мережу вимкненою. Не вмикайте `[sandbox_workspace_write] network_access = true` без списку доменів [[cx_sec]].
          - Потрібна ізоляція всього процесу: запускайте агента в devcontainer. У референсному контейнері Anthropic трафік назовні ріже `init-firewall.sh` [[cc_devc, cl_devc_repo]].
          """,
          check="У сесії агента `curl -sS https://example.com` завершується відмовою, `npm view left-pad version` проходить. `/sandbox` показує активний режим."),
        I("s0-prod", "Заберіть у середовища агента доступи до проду", role="Platform, Security",
          how="""
          - На машині розробника профіль хмари за замовчуванням вказує на dev-акаунт. Прод-ролі видаються окремо, на час, через SSO.
          - Деплой іде тільки з CI: OIDC замість постійних ключів [[gh_oidc]] і GitHub Environment `production` з Required reviewers та Prevent self-review [[gh_env]].
          - `DATABASE_URL` у робочій теці агента вказує на локальний контейнер із seed-даними. Клієнтських даних у ньому немає.
          - MCP до баз і моніторингу підключайте з read-only токеном і тільки до staging.
          """,
          check="З сесії агента команда, що показує поточну роль у хмарі (наприклад `aws sts get-caller-identity`), повертає dev-акаунт. `psql \"$DATABASE_URL\" -c '\\conninfo'` показує localhost."),
        I("s0-mcp", "Зафіксуйте allowlist MCP-серверів", role="Security, Platform",
          how="""
          ```json managed-settings.json: фрагмент [[cc_mcp]]
          {
            "allowManagedMcpServersOnly": true,
            "allowedMcpServers": [
              { "serverUrl": "https://api.githubcopilot.com/*" },
              { "serverUrl": "https://*.internal.example.com/*" }
            ]
          }
          ```
          Без `allowManagedMcpServersOnly` користувач розширює allowlist власним `~/.claude/settings.json` [[cc_mcp]].

          ```toml requirements.toml: сервер вмикається, тільки якщо збігаються імʼя та identity [[cx_managed]]
          [mcp_servers.docs]
          identity = { command = "codex-mcp" }

          [mcp_servers.remote]
          identity = { url = "https://example.com/mcp" }
          ```
          Copilot: GitHub радить той самий формат `allowedMcpServers` / `deniedMcpServers` у `managed-settings.json` підприємства [[gh_mcp]]. Cursor: Team MCP Allowlist у дашборді, тільки Enterprise [[cu_models]].
          """,
          check="Додайте сервер поза списком (`claude mcp add ...`). У новій сесії він не завантажується."),
        I("s0-audit", "Увімкніть журнал дій агента", role="Platform, Security",
          how="""
          ```json managed-settings.json: фрагмент, телеметрія для всіх користувачів [[cc_otel]]
          {
            "env": {
              "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
              "OTEL_METRICS_EXPORTER": "otlp",
              "OTEL_LOGS_EXPORTER": "otlp",
              "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
              "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317"
            }
          }
          ```
          - Метрики: `claude_code.cost.usage` (USD), `claude_code.token.usage`, `claude_code.pull_request.count`, `claude_code.commit.count`. Події: `claude_code.tool_decision`, `claude_code.permission_mode_changed`, `claude_code.mcp_server_connection`. Текст промптів за замовчуванням не експортується [[cc_otel]].
          - Codex: блок `[otel]` у `requirements.toml`, події `codex.tool_decision`, `codex.tool_result`; `log_user_prompt = false` лишає промпти прихованими [[cx_managed, cx_cfgadv]].
          - GitHub: audit log підприємства, фільтри `action:copilot` і `actor:Copilot`, зберігає 180 днів. Локальних промптів у ньому немає. Для довшої історії стрімте в SIEM [[gh_audit]].
          - Audit log самих AI-планів: Claude Enterprise, ChatGPT Enterprise, Cursor Enterprise [[cl_audit, cx_pricing, cu_dash]].
          """,
          check="Після запуску нової сесії в бекенді метрик видно `claude_code.session.count` [[cc_otel]]. Security відкриває дашборд без допомоги Platform."),
    ]))

    b.append(h3("s0-money", "Бюджет і точка відліку", count="s0-money-list"))
    b.append(checklist("s0-money", [
        I("s0-budget", "Поставте стелю витрат на організацію і ліміт на людину", role="Власник",
          how="""
          | Інструмент | Де ставиться | Що важливо |
          |---|---|---|
          | Claude Team / Enterprise | Organization settings → Usage → usage credits → monthly spend limit [[cl_spend]] | ліміт на групу тільки в Enterprise; ліміт на людину є не в кожній Team-організації |
          | Claude API (Console) | `platform.claude.com/settings/spend-limits` → Workspace limits [[cl_ws]] | ліміт на користувача підтримує тільки workspace Claude Code |
          | ChatGPT Business | Workspace settings → Billing: ліміти кредитів на тип seat і per-user override [[oa_spend_b]] | за замовчуванням лімітів немає |
          | ChatGPT Enterprise | Admin Console → Usage limits (workspace, група, користувач), Billing → budget [[oa_spend_e]] | покриває не все використання Codex [[cx_limits]] |
          | GitHub Copilot | Billing & Licensing → Budgets and alerts → New budget [[gh_budget_how]] | user-level budget завжди жорсткий; бюджет організації зупиняє тільки з прапорцем «Stop usage when budget limit is reached» [[gh_budgets]] |
          | Cursor | дашборд → Additional usage credits → Monthly additional usage limit [[cu_teams_pricing]] | ліміти по групах тільки в Enterprise |

          Як рахувати вартість на людину і що бачить адмін: [Плани і доступ](buy.html#budget).
          """,
          check="Обидві цифри записані в `docs/ai/POLICY.md`. Тестовому користувачу з лімітом 0 інструмент відмовляє в платному запиті."),
        I("s0-baseline", "Зніміть baseline з git до першого дня пілота", role="Tech lead",
          how="""
          ```bash baseline.sh: останні 200 злитих PR
          $ gh pr list --state merged --limit 200 \\
              --json number,createdAt,mergedAt,additions,deletions,changedFiles > prs.json
          # медіана годин від відкриття PR до merge
          $ jq '[.[] | ((.mergedAt|fromdate) - (.createdAt|fromdate)) / 3600] | sort | .[length/2|floor]' prs.json
          # медіана розміру PR у змінених рядках
          $ jq '[.[] | .additions + .deletions] | sort | .[length/2|floor]' prs.json
          ```
          Час до першого ревʼю: `gh pr view <N> --json createdAt,reviews` [[gh_cli_prview]]. Частоту деплоїв, частку невдалих змін і час відновлення беріть із системи деплою та трекера інцидентів. Якщо є Copilot, поле `pull_requests.median_minutes_to_merge` віддає API метрик [[gh_metrics_ref]].
          """,
          check="[Таблиця baseline](30-days.html#baseline) заповнена, біля кожної цифри дата заміру і команда, якою її отримали."),
    ]))
    b.append(h3("s0-exit", "Крок закрито, коли", toc=False))
    b.append(blocks("""
    - новий учасник пілота отримує агента через групу в IdP за один робочий день, без окремого погодження;
    - `/status` на його машині показує керовані налаштування, а тестовий секрет не проходить ні pre-commit, ні push;
    - ліміти витрат стоять в адмінці, baseline записаний з датою.
    """))

    # ------------------------------------------------------------------ STEP 1
    b.append(step_head(1, "step-1", "Один агент, людина читає кожну зміну", "Assisted", [
        ("агентів на людину", "1"), ("вузьке місце", "увага людини"), ("хто робить", "команда пілота"),
        ("результат", "цикл самоперевірки, якому команда довіряє"),
    ]))
    b.append(blocks("i> Попередьте керівництво до старту: на початку впровадження DORA фіксує тимчасовий спад продуктивності [[dora_roi]]. Цифри порівнюйте в день фіналу пілота."))
    b.append(h3("s1-ctx", "Спільний контекст", count="s1-ctx-list"))
    b.append(checklist("s1-ctx", [
        I("s1-plan", "Зробіть plan mode режимом за замовчуванням у репозиторії", role="Tech lead",
          how="""
          ```json .claude/settings.json [[cc_modes]]
          {
            "permissions": {
              "defaultMode": "plan"
            }
          }
          ```
          Разово: `claude --permission-mode plan` або `Shift+Tab` у сесії [[cc_modes]]. Codex: `codex --sandbox read-only --ask-for-approval on-request` [[cx_sec]].
          """,
          check="Нова сесія в репозиторії стартує в plan mode: агент показує план і до вашого підтвердження не змінює жодного файла (`git status` чистий)."),
        I("s1-agents", "Заведіть `AGENTS.md` у корені", role="Tech lead",
          how="""
          Мінімум: як підняти проєкт, одна команда перевірки, межі (що агенту не чіпати), посилання на правила по теках. [Скелет](templates.html#tpl-agents).

          | Інструмент | Як читає |
          |---|---|
          | Codex | від кореня репозиторію до поточної теки, файли склеює; сумарний ліміт 32 KiB (`project_doc_max_bytes`) [[cx_agents]] |
          | Cursor | корінь і вкладені теки, ближчий файл має пріоритет [[cu_rules]] |
          | Copilot cloud agent і code review | будь-де в репозиторії, діє найближчий до файла [[gh_instr]] |
          | Claude Code | напряму з v2.1.277, якщо в репозиторії немає власного файла інструкцій Claude; якщо є, додайте в нього рядок `@AGENTS.md` [[cc_mem]] |

          У монорепо кладіть окремий `AGENTS.md` у кожен пакет [[agentsmd]]. Усе, що ловить лінтер або тест, у файл не пишіть.
          """,
          check="""
          ```bash
          $ codex --ask-for-approval never "Summarize the current instructions."
          $ claude -p "Яка команда перевірки в цьому репозиторії і що мені заборонено чіпати?"
          ```
          Обидві відповіді називають вашу команду перевірки і ваші межі.
          """),
        I("s1-owner", "Призначте власників файлам з інструкціями", role="Tech lead",
          how="""
          ```codeowners .github/CODEOWNERS [[gh_owners]]
          /AGENTS.md        @org/tech-leads
          /.claude/         @org/platform
          /docs/ai/         @org/tech-leads
          ```
          Власник мусить мати явний write-доступ до репозиторію, інакше рядок не спрацює [[gh_owners]].
          """,
          check="PR, який міняє `AGENTS.md`, автоматично запитує ревʼю в `@org/tech-leads`."),
        I("s1-skills", "Опишіть 2-3 типові задачі скілами", role="Dev",
          how="""
          Скіл це тека з `SKILL.md`: коли застосовувати, кроки, команда перевірки. У Claude Code лежить у `.claude/skills/<назва>/SKILL.md` і їде разом із репозиторієм [[cc_cloudenv]]. Для інших інструментів покладіть ту саму інструкцію в `docs/howto/<назва>.md` і дайте посилання з `AGENTS.md`. Починайте з задач, які команда робить щотижня: новий endpoint, міграція, новий екран.
          """,
          check="Двоє розробників дають агенту ту саму типову задачу. Обидва PR мають однакову структуру файлів і проходять перевірку без ручних правок."),
    ]))
    b.append(h3("s1-loop", "Цикл самоперевірки", count="s1-loop-list"))
    b.append(checklist("s1-loop", [
        I("s1-verify", "Зберіть усі перевірки в одну команду", role="Dev",
          how="""
          ```makefile Makefile
          verify: lint typecheck test build   ## те саме запускає CI
          lint:       ; npm run lint
          typecheck:  ; npm run typecheck
          test:       ; npm test -- --run
          build:      ; npm run build
          ```
          Впишіть `make verify` в `AGENTS.md` як обовʼязковий крок перед кожним комітом. Тримайте час прогону в межах кількох хвилин: довгі e2e винесіть в окрему ціль `make e2e`.
          """,
          check="""
          ```bash
          $ git clone <repo> /tmp/fresh && cd /tmp/fresh && time make verify
          ```
          На чистому клоні команда зелена. Час прогону записаний в `AGENTS.md`.
          """),
        I("s1-hook", "Продублюйте хуком те, що має діяти завжди", role="Dev, Platform",
          how="""
          Текст в `AGENTS.md` агент може пропустити. Хук спрацьовує після кожного редагування.

          ```json .claude/settings.json: хук після Edit і Write [[cc_hooks]]
          {
            "hooks": {
              "PostToolUse": [
                {
                  "matcher": "Edit|Write",
                  "hooks": [
                    { "type": "command", "command": ".claude/hooks/lint.sh" }
                  ]
                }
              ]
            }
          }
          ```
          ```bash .claude/hooks/lint.sh: зібрано з документованих частин [[cc_hooksg, cc_hooks]]
          #!/usr/bin/env bash
          f=$(jq -r '.tool_input.file_path')
          npx eslint --max-warnings 0 "$f" 1>&2 || exit 2   # exit 2 віддає stderr агенту
          ```
          Cursor: `.cursor/hooks.json`, подія `afterFileEdit` [[cu_hooks]]. Якщо в керованих налаштуваннях стоїть `allowManagedHooksOnly`, хуки з репозиторію не запустяться: рознесіть їх через керований файл [[cc_hooks]].
          """,
          check="Попросіть агента додати невикористану змінну. Він отримує вивід лінтера і виправляє сам, без вашої підказки."),
        I("s1-env", "Вирівняйте середовище агента, людей і CI", role="Platform",
          how="""
          ```json .devcontainer/devcontainer.json [[cc_devc, devc]]
          {
            "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
            "features": {
              "ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {}
            }
          }
          ```
          Додайте свої версії рантайму й бази через `features` та `postCreateCommand`. CI запускайте в тому самому образі.
          """,
          check="""
          ```bash
          $ devcontainer up --workspace-folder .
          $ devcontainer exec --workspace-folder . make verify
          ```
          Результат збігається з локальним і з CI [[devc_cli]].
          """),
        I("s1-flaky", "Приберіть тести, які то падають, то проходять", role="Dev",
          how="""
          ```bash
          $ for i in $(seq 1 20); do make test >/dev/null 2>&1 || echo "fail on run $i"; done
          ```
          Кожен нестабільний тест: issue з власником і карантин (окремий тег, поза `make verify`), строк на виправлення один спринт.
          """,
          check="20 прогонів поспіль без жодного `fail`. Список карантину порожній або в кожного тесту є власник і дата."),
        I("s1-learn", "Кожну помилку агента закривайте правкою обвʼязки", role="Dev",
          how="""
          Заведіть мітку `agent-miss`. У PR три рядки: що зробив агент, якого контексту йому бракувало, чим закрили. Порядок вибору: тест або правило лінтера, потім хук, і тільки потім рядок в `AGENTS.md`.
          """,
          check="""
          ```bash
          $ gh pr list --state merged --label agent-miss --search "merged:>=2026-12-01" --json number | jq length
          ```
          Щотижня число більше нуля, і та сама помилка в наступних PR не повторюється.
          """),
    ]))
    b.append(h3("s1-exit", "Пора на крок 2, коли", toc=False))
    b.append(blocks(f"""
    - {field("s1-n", "PR поспіль", 3)} агентських PR поспіль пройшли `make verify` і CI з першого разу, і людина на ревʼю не знайшла блокуючих зауважень. Число впишіть до старту;
    - `make verify` зелений на чистому клоні і в контейнері;
    - Черні називає це умовою переходу: «a self-verification loop you trust» [[cherny]].
    """))

    # ------------------------------------------------------------------ STEP 2
    b.append(step_head(2, "step-2", "Кілька агентів паралельно, ревʼю встигає", "Parallel", [
        ("агентів на людину", "5-10"), ("вузьке місце", "ревʼю"), ("хто робить", "команда, tech lead, Platform"),
        ("результат", "до людини доходить малий PR, уже зелений і з тріажем"),
    ]))
    b.append(blocks("i> У командах з активним використанням AI інцидентів на місяць стало на 125% більше за 12 місяців [[faros]]. Тому на цьому кроці спершу налаштовуються гейти репозиторію, і тільки потім додаються агенти."))
    b.append(h3("s2-wt", "Worktree на кожного агента", count="s2-wt-list"))
    b.append(blocks("""
    Worktree це додаткова робоча тека того самого репозиторію зі своєю гілкою, своїм `HEAD` та індексом. Історія і refs спільні, тому другий клон не потрібен [[git_wt]]. Двоє агентів у двох worktree не перезаписують файли один одному і не перемикають один одному гілку.
    """))
    b.append(block(WT))
    b.append(checklist("s2-wt", [
        I("s2-worktree", "Запускайте кожного агента у своєму worktree", role="Dev",
          how="""
          ```bash git: вручну [[git_wt]]
          $ git worktree add ../app-feat-auth -b feat/auth     # нова тека і нова гілка від HEAD
          $ git worktree list
          $ git worktree remove ../app-feat-auth               # тільки чистий worktree; інакше --force
          $ git worktree prune                                 # прибрати записи про теки, видалені вручну
          ```
          | Інструмент | Вбудована підтримка | Де лежать теки |
          |---|---|---|
          | Claude Code | `claude --worktree feat-auth` або `-w`; `claude -w "#1234"` бере гілку з PR; субагентам `isolation: worktree` у frontmatter [[cc_wt]] | `.claude/worktrees/<name>/`, гілка `worktree-<name>` |
          | Codex | CLI: `codex --worktree`, `codex exec --worktree "..."`, `/worktree`; у застосунку режим Worktree під полем вводу [[cx_wt, cx_cmds]] | `$CODEX_HOME/worktrees`, detached HEAD |
          | Cursor | CLI: `agent --worktree [name]`; в IDE команди `/worktree`, `/best-of-n`, `/apply-worktree`, `/delete-worktree` [[cu_wt, cu_cli]] | `~/.cursor/worktrees/<repo>/<name>` |

          Додайте `.claude/worktrees/` у `.gitignore` [[cc_wt]].
          """,
          check="""
          ```bash
          $ git worktree list
          /repo/app                               1a2b3c4 [main]
          /repo/app/.claude/worktrees/feat-auth   5d6e7f8 [worktree-feat-auth]
          ```
          Кожен активний агент має свій рядок і свою гілку. `git status` у головній теці чистий.
          """),
        I("s2-wt-env", "Розведіть `.env`, залежності, порти й базу між копіями", role="Dev, Platform",
          how="""
          Нова тека не містить нічого, що в `.gitignore`: ні `.env`, ні `node_modules`.

          ```text .worktreeinclude: корінь репозиторію, читають Claude Code і застосунок Codex [[cc_wt, cx_wt]]
          .env
          .env.local
          ```
          ```json .cursor/worktrees.json [[cu_wt]]
          {
            "setup-worktree": [
              "npm ci",
              "cp $ROOT_WORKTREE_PATH/.env .env"
            ]
          }
          ```
          - Залежності ставте в кожній копії окремо (`npm ci`, `pnpm install`, `uv sync`). Cursor прямо не радить робити symlink на `node_modules` головної теки [[cu_wt]].
          - Порти: читайте порт із середовища, наприклад `PORT=${PORT:-3000}`, і задавайте кожній копії свій. Два dev-сервери на `3000` не піднімуться.
          - База і сервіси: Compose бере назву проєкту з назви теки, тому в кожному worktree свій набір контейнерів і томів. Явно: `docker compose -p feat-auth up -d` [[compose_name]]. Опубліковані порти хоста при цьому все одно конфліктують: винесіть їх у змінні.
          - Скрипт, який робить усе це однією командою: [Шаблони](templates.html#tpl-worktree).
          """,
          check="Дві копії одночасно піднімають застосунок і проганяють `make verify`. Міграція в одній копії не міняє схему в іншій."),
        I("s2-wt-clean", "Домовтесь, хто і коли прибирає", role="Dev",
          how="""
          - Claude Code при виході сам видаляє чистий worktree безіменної сесії, а про worktree зі змінами питає. Після запусків з `-p` прибирання немає, видаляйте самі [[cc_wt]].
          - Codex тримає 15 останніх керованих worktree, Cursor до 25 на машину (`cursor.worktreeMaxCount`). Cursor може видалити й worktree, створений руками через `git worktree add` у його теці [[cx_wt, cu_wt]].
          - Локальні хвости після merge: `git worktree prune && git branch --merged main | grep worktree- | xargs git branch -d`.
          """,
          check="`git worktree list` у пʼятницю показує тільки ті теки, де є незлита робота."),
        I("s2-wt-limits", "Врахуйте обмеження", role="Tech lead",
          how="""
          - Одну гілку можна відкрити тільки в одному worktree: `git worktree add` на вже відкриту гілку відмовить [[git_wt]].
          - Підтримка submodules неповна, git не радить кілька checkout для superproject [[git_wt]].
          - Ізоляція Claude Code блокує редагування і git-команди поза своїм worktree, але не відстежує, куди пише довільна shell-команда: `cp` у головну теку пройде [[cc_wt]].
          - Кілька сесій одночасно кратно збільшують витрату токенів [[cc_agents]]. Ліміт на людину з кроку 0 має це витримати.
          """),
    ]))

    b.append(h3("s2-slice", "Порції роботи", count="s2-slice-list"))
    b.append(checklist("s2-slice", [
        I("s2-task", "Ріжте задачу до агента: одна підзадача, один PR", role="Tech lead",
          how="""
          Людина вирішує, як розбити; агент допомагає з розвідкою. Підзадача має: мету одним реченням, список файлів або тек, критерії приймання, вставлені текстом, і команду перевірки. [Шаблон задачі](templates.html#tpl-task). Орієнтир розміру: 5-20 файлів. DORA окремо відзначає, що малі порції з AI працюють краще [[dora_cap]].
          """,
          check="Агент закриває підзадачу без уточнювальних питань і без переходів за посиланнями в трекер."),
        I("s2-contracts", "Зливайте контракти першим PR", role="Tech lead",
          how="""
          Спершу окремий PR з `openapi.yaml` і міграціями, після нього паралельні вертикальні зрізи. Зафіксуйте власників:

          ```codeowners .github/CODEOWNERS
          /api/openapi.yaml   @org/api-owners
          /db/migrations/     @org/data-owners
          ```
          """,
          check="У паралельних PR diff не чіпає `openapi.yaml` і `migrations/`. Якщо чіпає, GitHub вимагає approve власника."),
        I("s2-prsize", "Ловіть завеликий PR автоматично", role="Platform",
          how="""
          ```yaml .github/workflows/ci.yml: job pr-size, зібрано з документованих полів `gh pr view --json` [[gh_cli_prview]]
          pr-size:
            runs-on: ubuntu-latest
            permissions:
              pull-requests: read
            steps:
              - name: PR size gate
                env:
                  GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
                  PR: ${{ github.event.pull_request.number }}
                run: |
                  changed=$(gh pr view "$PR" --repo "$GITHUB_REPOSITORY" \\
                    --json additions,deletions --jq '.additions + .deletions')
                  if [ "$changed" -gt 400 ]; then
                    echo "PR змінює $changed рядків, ліміт 400. Розбийте на частини."
                    exit 1
                  fi
          ```
          Поріг підберіть за baseline: медіана вашого PR плюс запас. Згенеровані файли й lock-файли винесіть з підрахунку. Готовий варіант з правилами в коді: Danger JS, поля `danger.github.pr.additions` і `deletions` [[danger]].
          """,
          check="Тестовий PR на 500+ рядків отримує червоний чек `pr-size` і не зливається."),
    ]))

    b.append(h3("s2-gates", "Гейти репозиторію", count="s2-gates-list"))
    b.append(checklist("s2-gates", [
        I("s2-ci", "Поставте CI на кожен PR з тими самими перевірками, що локально", role="Platform",
          how="""
          Чотири окремі jobs, щоб кожен був окремим required check: `lint`, `test`, `build`, `secret-scan`. Зверху workflow `permissions: contents: read` [[gh_wfsyntax]]. Повний файл: [Шаблони](templates.html#tpl-ci).
          """,
          check="`gh pr checks <N> --required` показує всі чотири назви [[gh_cli_checks]]."),
        I("s2-ruleset", "Закрийте `main` ruleset-ом без винятків для ботів", role="Platform",
          how="""
          Settings → Rules → Rulesets → New branch ruleset, або через API:

          ```bash ruleset.sh: тіло зібрано з параметрів REST API [[gh_rules_api]]
          $ gh api --method POST /repos/OWNER/REPO/rulesets --input - <<'JSON'
          {
            "name": "main",
            "target": "branch",
            "enforcement": "active",
            "bypass_actors": [],
            "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },
            "rules": [
              { "type": "deletion" },
              { "type": "non_fast_forward" },
              { "type": "pull_request",
                "parameters": {
                  "required_approving_review_count": 1,
                  "dismiss_stale_reviews_on_push": true,
                  "require_code_owner_review": true,
                  "require_last_push_approval": true,
                  "required_review_thread_resolution": true
                } },
              { "type": "required_status_checks",
                "parameters": {
                  "strict_required_status_checks_policy": true,
                  "required_status_checks": [
                    { "context": "lint" }, { "context": "test" }, { "context": "build" },
                    { "context": "secret-scan" }, { "context": "pr-size" }
                  ]
                } }
            ]
          }
          JSON
          ```
          - `require_last_push_approval`: останній push має схвалити хтось інший, ніж той, хто пушив [[gh_rules_api]].
          - Rulesets у приватних репозиторіях доступні з плану GitHub Team [[gh_rules]].
          - Правило «Require an additional approval for unattributed Copilot pull requests» увімкнене за замовчуванням. Лишіть його ввімкненим [[gh_rules]].
          - Спершу поставте `"enforcement": "evaluate"` і подивіться тиждень, що б заблокувалось.
          """,
          check="""
          ```bash
          $ git push origin HEAD:main                          # відхилено
          $ gh api /repos/OWNER/REPO/rulesets --jq '.[].name'  # main
          ```
          PR з червоним `test` не має активної кнопки merge навіть у адміна.
          """),
        I("s2-codeowners", "Захистіть CODEOWNERS-ом самі перевірки", role="Platform",
          how="""
          ```codeowners .github/CODEOWNERS: останній збіг має пріоритет [[gh_owners, gh_secure]]
          *                        @org/dev-team
          /.github/                @org/platform
          /.github/CODEOWNERS      @org/platform
          /Makefile                @org/platform
          /eslint.config.*         @org/platform
          /vitest.config.*         @org/platform
          /stryker.config.*        @org/platform
          /.pre-commit-config.yaml @org/platform
          ```
          Агент, якому заважає червоний тест, може послабити конфіг. Ці рядки змушують показати таку зміну людині з Platform.
          """,
          check="PR, який міняє `.github/workflows/ci.yml` або конфіг лінтера, не зливається без approve `@org/platform`."),
        I("s2-prtemplate", "Додайте PR-шаблон з полями для агента", role="Tech lead",
          how="Файл `.github/pull_request_template.md` [[gh_prtpl]]: задача, що змінено, як перевірено (вивід `make verify`), що свідомо не зроблено, чи писав агент. [Шаблон](templates.html#tpl-pr).",
          check="`gh pr create --draft --fill` відкриває PR із заповненими секціями. PR без секції «Як перевірено» ревʼюер повертає без читання."),
        I("s2-nobot-merge", "Заберіть у автоматики право схвалювати і зливати", role="Platform",
          how="""
          - Organization → Settings → Actions → General → Workflow permissions: «Read repository contents and packages permissions», прапорець «Allow GitHub Actions to create and approve pull requests» знятий [[gh_actions_set]].
          - Repository → Settings → General → Pull Requests: «Allow auto-merge» вимкнено, доки перевіркам не довіряє вся команда [[gh_automerge]].
          - Copilot cloud agent сам не може позначити PR як ready, схвалити чи злити, а approve від автора задачі GitHub у required approvals не рахує [[gh_risks]].
          """,
          check="В історії `main` за тиждень немає merge від бот-акаунта: `gh pr list --state merged --json mergedBy --jq '.[].mergedBy.login' | sort | uniq -c`."),
    ]))

    b.append(h3("s2-review", "AI-ревʼю перед людиною", count="s2-review-list"))
    b.append(checklist("s2-review", [
        I("s2-aireview", "Підключіть один AI-ревʼюер як тріаж, без права блокувати", role="Tech lead, Platform",
          how="""
          | Інструмент | Як увімкнути | Що лишає в PR | Чому не блокує merge |
          |---|---|---|---|
          | Copilot code review | ruleset → Automatically request Copilot code review; вручну `gh pr create --reviewer @copilot` [[gh_cr_cfg, gh_cr_use]] | ревʼю типу Comment | approve від Copilot вимкнено за замовчуванням, так і лишіть [[gh_cr_use]] |
          | Claude Code Review | Organization settings → Claude Ship → Review, плюс GitHub App; плани Team і Enterprise [[cc_review]] | inline-коментарі та check run `Claude Code Review` | чек завершується як neutral і ніколи як failure [[cc_review]] |
          | Claude Code Action | workflow з `anthropics/claude-code-action@v1` і плагіном `code-review` [[cc_gha]] | inline-коментарі з прапорцем `--comment` | job не входить у required checks |
          | Codex | Codex settings → Code review → Automatic review; вручну `@codex review` [[cx_github]] | ревʼю з проблемами рівня P0 і P1 | чека, який блокує merge, документація не описує |
          | Cursor Bugbot | дашборд Cursor, вмикається на репозиторій; вручну `cursor review` [[cu_bugbot]] | коментарі та чек `Cursor Bugbot` | на знахідках чек neutral [[cu_bugbot]] |
          | CodeRabbit | GitHub App + `.coderabbit.yaml` [[cr_cfg]] | коментарі та чек `CodeRabbit` | `reviews.auto_approvals.enabled: false` (значення за замовчуванням) [[cr_approvals]] |

          Чеки AI-ревʼюерів не додавайте в required як гейт на знахідки: у більшості з них знахідка не робить чек червоним. Власні правила ревʼю кладіть у `AGENTS.md`: його читають Copilot code review, Codex і CodeRabbit [[gh_instr, cx_agents, cr_guides]].
          """,
          check="На тестовому PR з навмисним багом ревʼюер лишає коментар, а merge лишається доступним після approve людини і зелених required checks."),
        I("s2-rounds", "Обмежте AI-ревʼю двома колами", role="Tech lead",
          how="""
          - Copilot: у правилі ruleset не ставте «Review new pushes», тоді ревʼю одне на PR [[gh_cr_cfg]]. Claude Code Review: режим «Once after PR creation» [[cc_review]].
          - Правило в `AGENTS.md`: «Після другого кола зауважень AI-ревʼю не виправляй далі. Постав мітку `needs-human` і зупинись».
          - Рішення фіксуйте в тредах: resolve з коментарем «прийнято» або «відхилено, бо ...». Параметр `required_review_thread_resolution` не дасть злити з відкритими тредами.
          - Суперечку про стиль, яка повторилась у двох PR, переносьте в правило лінтера.
          """,
          check="`gh pr list --label needs-human` порожній або короткий. У злитих PR немає невирішених тредів."),
        I("s2-human", "Лишіть людині те, чого не бачить автоматика", role="Dev",
          how="Впишіть у PR-шаблон чекліст ревʼюера: бізнес-логіка відповідає задачі, контракти між сервісами не зламані, граничні випадки покриті тестами, зміна відкочується. Стиль, форматування і типи ревʼюер не коментує: це робота `lint` і `typecheck`.",
          check="Вибірка з 10 злитих PR: коментарі людей стосуються логіки й контрактів, зауважень про форматування немає."),
    ]))
    b.append(seq(S2))
    b.append(h3("s2-exit", "Крок закрито, коли", toc=False))
    b.append(blocks(f"""
    - медіана розміру PR не вища за {field("s2-size", "розмір PR", 5, "рядків")}, медіана часу до першого ревʼю не вища за {field("s2-ttr", "час до ревʼю", 5, "год")} (цифри з baseline, впишіть до старту);
    - кожен PR доходить до людини із зеленими required checks і одним колом AI-ревʼю;
    - чотири [workflow](workflows.html) записані в репозиторії.

    Якщо команді добре на цьому кроці, лишайтесь. Додавати агентів раніше, ніж перевіркам довіряє вся команда, Черні називає головною пасткою [[cherny]].
    """))

    # ------------------------------------------------------------------ STEP 3
    b.append(step_head(3, "step-3", "Агенти запускають агентів під наглядом", "Supervised autonomy", [
        ("агентів на людину", "близько 100, орієнтир без замірів"), ("вузьке місце", "довіра до перевірок"),
        ("хто робить", "Platform, Security, команда"), ("результат", "задача доходить до PR без людини за екраном"),
    ]))
    b.append(blocks("""
    | Хто | Що працює | Цифра |
    |---|---|---|
    | Ramp, Inspect | сесія в окремій VM, тригери зі Slack, вебу, PR-коментарів | 74% злитих PR [[ramp]] |
    | Cursor, cloud agents | окрема VM на сесію | понад 60% злитих внутрішніх PR [[cursor_blog]] |
    | Spotify, Honk | міграції в контейнері з мінімумом прав, LLM-суддя перед PR | понад 1 500 злитих PR; суддя завертає близько чверті сесій [[spotify1, spotify3]] |
    | Stripe, Minions | devbox без інтернету, максимум 2 прогони CI, ревʼю іншого інженера | понад 1 300 PR на тиждень [[stripe2]] |
    """))
    b.append(block(BG))
    b.append(h3("s3-run", "Запуск і пісочниця", count="s3-run-list"))
    b.append(checklist("s3-run", [
        I("s3-runtime", "Виберіть, де виконується фоновий агент", role="Platform",
          how="""
          | Інструмент | Тригер | Де працює | Мережа за замовчуванням | Хто відкриває і зливає PR |
          |---|---|---|---|---|
          | Copilot cloud agent | issue → Assignees → Copilot; `@copilot` у PR; `gh agent-task create` (preview) [[gh_agent_use, gh_agent_cli]] | хмарна пісочниця GitHub або job GitHub Actions [[gh_sandbox]] | firewall з рекомендованим allowlist [[gh_fw]] | draft PR у гілці `copilot/`; ready і merge тільки людина [[gh_risks]] |
          | Claude Code Action | `@claude` у issue чи PR, або `prompt` на будь-яку подію, зокрема `schedule` [[cc_gha]] | ваш раннер GitHub Actions | як у раннера: обмежуєте самі | пуш і PR через GitHub App Claude (для цього job-у потрібен `id-token: write`) або ваш `github_token`; merge за людиною [[cc_gha, cl_action]] |
          | Claude Code cloud sessions | `claude --cloud "..."`, claude.ai/code, розклад через `/schedule` [[cc_web, cc_routines]] | VM під керуванням Anthropic | рівень Limited: реєстри пакетів і ваш список доменів [[cc_cloudenv]] | PR від імені користувача |
          | Codex Cloud | Work in → Cloud, `codex cloud exec --env <ID>`, issue в Linear [[cx_cloud, cx_cmds]] | VM OpenAI | налаштовується на середовище: package managers і Additional allowed domains [[cx_cloud]] | PR відкриває людина після перегляду diff |
          | Cursor cloud agents | `@cursor` у PR, issue чи Slack, API, Automations [[cu_cloud]] | окрема VM на агента | відкрита; режими Default + allowlist і Allowlist only [[cu_cloudnet]] | PR від агента, merge за людиною |

          Для першого запуску беріть той інструмент, який команда вже використовує локально: правила в `AGENTS.md` у нього вже є.
          """,
          check="На тестовому issue агент доходить до draft PR. У логах запуску видно, з якого образу і з якими мережевими правилами він працював."),
        I("s3-trigger", "Налаштуйте один тригер і вузький клас задач", role="Platform, Tech lead",
          how="""
          Починайте з задач із детермінованою перевіркою: оновлення залежності, flaky-тест, міграція API за шаблоном.

          ```yaml .github/workflows/claude.yml: приклад з документації, реакція на @claude [[cc_gha]]
          name: Claude Code
          on:
            issue_comment:
              types: [created]
            pull_request_review_comment:
              types: [created]
          jobs:
            claude:
              if: contains(github.event.comment.body, '@claude')
              runs-on: ubuntu-latest
              permissions:
                contents: write
                pull-requests: write
                issues: write
                id-token: write
                actions: read
              steps:
                - uses: actions/checkout@v6
                  with:
                    fetch-depth: 1
                - uses: anthropics/claude-code-action@v1
                  with:
                    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          ```
          Запускати може тільки користувач із write-доступом; ботів action відхиляє, якщо їх немає в `allowed_bots` [[cl_action]]. Ліміт кроків: `claude_args: "--max-turns 30"` [[cc_gha]]. Copilot: достатньо призначити issue на Copilot, середовище готує `.github/workflows/copilot-setup-steps.yml` з job-ом `copilot-setup-steps` [[gh_setup]].
          """,
          check="Коментар `@claude` від користувача без write-доступу не запускає job. Від учасника команди запускає, і в PR є посилання на run."),
        I("s3-token", "Дайте токену job-а мінімум прав", role="Platform, Security",
          how="""
          - За замовчуванням для організації: Settings → Actions → General → Workflow permissions → «Read repository contents and packages permissions» [[gh_actions_set]].
          - У кожному workflow зверху `permissions: contents: read`, ширші права тільки на рівні job-а, якому вони потрібні. Не вказані права стають `none` [[gh_wfsyntax]].
          - Не запускайте агента з тригера `pull_request_target` на коді з форка: job отримує секрети і може мати write-доступ [[gh_secure, gh_prt]].
          - Увімкніть політику «Require actions to be pinned to a full-length commit SHA» [[gh_actions_set]].
          - Ключ моделі кладіть у secrets окремого environment. Job, який пушить код, і job, який має ключ моделі, можна розділити: Codex у своїй документації віддає diff як файл збірки, а PR відкриває інший job без ключа [[cx_exec]].
          """,
          check="`grep -L '^permissions:' .github/workflows/*.yml` нічого не виводить. У логах job-а в секції «GITHUB_TOKEN Permissions» тільки очікувані рядки."),
        I("s3-runner", "Запускайте кожну задачу в одноразовому середовищі", role="Platform",
          how="""
          - GitHub-hosted runner це нова VM на кожен job [[gh_hosted]].
          - Self-hosted: `./config.sh --url https://github.com/<org> --token <token> --ephemeral` або Actions Runner Controller. GitHub не радить autoscaling з постійними раннерами [[gh_runners]].
          - Copilot cloud agent на self-hosted раннерах: тільки одноразові, і вбудований firewall там доведеться вимкнути, тож мережу обмежуйте самі [[gh_setup]].
          """,
          check="Два запуски поспіль не бачать файлів один одного: у другому `ls /tmp` і `docker ps -a` порожні."),
        I("s3-egress", "Обмежте мережу пісочниці назовні", role="Security, Platform",
          how="""
          - Copilot: Settings → Copilot → Internet access: «Enable firewall» увімкнено, свої домени в custom allowlist. Firewall покриває процеси, які агент запускає через Bash, і не покриває сторонні MCP-сервери та setup steps [[gh_fw]].
          - Claude Code cloud: рівень None, Limited або Full на середовище. Лишайте Limited і додавайте домени [[cc_cloudenv]].
          - Cursor: перемкніть з «Allow all network access» на «Default + allowlist» або «Allowlist only» [[cu_cloudnet]].
          - Свій раннер: `step-security/harden-runner` з `egress-policy: block` і `allowed-endpoints`. Для приватних репозиторіїв потрібен платний тариф [[harden]].
          """,
          check="У тестовому запуску агент пробує `curl https://example.com`: запит заблоковано і це видно в логах."),
        I("s3-limits", "Поставте стелю на один запуск", role="Platform",
          how="""
          ```bash запуск без інтерфейсу з лімітами [[cc_cli, cc_headless]]
          $ claude -p "$(cat task.md)" --max-turns 30 --max-budget-usd 5 \\
              --permission-mode dontAsk --allowedTools "Read,Edit,Bash(make verify),Bash(git diff *)" \\
              --output-format json
          ```
          - `timeout-minutes` на job. Сесія Copilot на GitHub Actions живе максимум 59 хвилин [[gh_cloud]].
          - Не більше двох прогонів CI на задачу: після другого червоного агент ставить мітку `needs-human` і зупиняється. Так працює Stripe [[stripe2]].
          - Вимикач: `gh workflow disable claude.yml`, для Copilot політика «Copilot in the cloud» або Repository access в організації [[gh_cloud]]. Перевірте його один раз на навчальній тривозі.
          """,
          check="Задача, яку агент не може розвʼязати, завершується за ліміт часу з міткою `needs-human`. Витрата на запуск видна в `claude_code.cost.usage`."),
    ]))
    b.append(h3("s3-trust", "Довіра до перевірок", count="s3-trust-list"))
    b.append(checklist("s3-trust", [
        I("s3-mutation", "Перевірте тести мутаціями на критичному модулі", role="Dev",
          how="""
          Мутаційний інструмент навмисно ламає код і дивиться, чи впали тести. Mutation score = виявлені мутанти / валідні × 100 [[stryker_metrics]].

          ```bash JS / TS: StrykerJS [[stryker, stryker_cfg]]
          $ npm init stryker@latest
          $ npx stryker run --mutate "src/billing/**/*.ts","!src/billing/**/*.spec.ts"
          ```
          ```bash Java: PIT [[pit]]
          $ mvn test-compile org.pitest:pitest-maven:mutationCoverage
          ```
          ```bash Python: mutmut, тільки POSIX або WSL [[mutmut]]
          $ pip install mutmut
          $ mutmut run "billing*"
          $ mutmut browse
          ```
          - Stryker: HTML-звіт у `reports/`, шлях задайте явно через `htmlReporter.fileName`. Поріг ставиться тільки в конфігу: `thresholds.break` валить процес з exit 1 [[stryker_cfg]]. У PR ганяйте `--incremental` [[stryker_inc]].
          - PIT: звіт у `target/pit-reports`, поріг `mutationThreshold`, модуль задається через `<targetClasses>` у `pom.xml`. Для JUnit 5 потрібен `pitest-junit5-plugin` [[pit]].
          - .NET: `dotnet stryker --mutate "**/Billing/*.cs" --break-at 60` [[stryker_net]].
          - Конфіг Stryker: [Шаблони](templates.html#tpl-stryker).
          """,
          check="Вписаний до старту поріг для модулів з грошима і правами доступу тримається в CI. Мутація, внесена руками в ключову умову, валить щонайменше один тест."),
        I("s3-judge", "Додайте LLM-суддю між агентом і PR", role="Platform",
          how="""
          Суддя отримує текст задачі і diff та відповідає на одне питання: чи зміна робить те, що просили, і нічого зайвого. У Spotify суддя ловив агентів, які рефакторили зайве і вимикали нестабільні тести [[spotify3]].

          - Формат відповіді бінарний: `pass` або `fail` плюс причина. Бінарні шкали стабільніші за 1-10 [[promptfoo_judge]].
          - Окремий суддя на кожен вимір (відповідність задачі, зміни в тестах), з можливістю відповісти «не знаю» [[anth_evals]].
          - `fail` повертає причину агенту на одну спробу виправити. Друга відмова: мітка `needs-human`.
          - У required checks суддя потрапляє тільки після того, як пройшов свої evals.
          """,
          check="На PR, де агент видалив тест, суддя повертає `fail` з причиною. На чистому PR `pass`."),
        I("s3-evals", "Зберіть evals для судді", role="Platform, Dev",
          how="""
          1. Візьміть 30-50 реальних PR: вдалі, з розповзанням обсягу, з вимкненими тестами, спірні. Розмітьте руками `pass` / `fail` [[promptfoo_judge]].
          2. Поділіть на dev (на ньому правите рубрику) і holdout (його не чіпаєте).
          3. Правте рубрику, доки згода з розміткою людей на dev не перевищить 90%. Якщо на holdout згода помітно нижча, рубрика підігнана [[promptfoo_judge]].
          4. Зафіксуйте версію моделі судді. Holdout ганяйте в CI щотижня [[promptfoo_judge]].

          ```bash
          $ npx promptfoo@latest eval -c eval/promptfooconfig.yaml --no-cache -o results.json
          ```
          Рубрика і формат розміченого прикладу: [Шаблони](templates.html#tpl-judge). OpenAI й Anthropic радять те саме: спершу згода з розміткою людей, потім масштаб [[oa_evals, anth_evals]].
          """,
          check="У репозиторії лежить `eval/` з розміченим набором. Останній прогін holdout у CI має згоду не нижчу за вписаний поріг."),
        I("s3-red", "Кожну перевірку хоча б раз побачте червоною", role="Platform",
          how="""
          Один тестовий PR на кожен required check, з навмисним порушенням:

          | Чек | Що зламати |
          |---|---|
          | `lint` | невикористаний імпорт |
          | `test` | інвертована умова в бізнес-правилі |
          | `build` | помилка типів |
          | `secret-scan` | тестовий токен у форматі, який знає сканер |
          | `pr-size` | 500 рядків згенерованого тексту |
          | суддя | видалений тест без згадки в описі |
          """,
          check="На кожен рядок таблиці є посилання на PR з червоним чеком. PR закриті без merge."),
        I("s3-ciguard", "Поставте тривогу на зміни в самих перевірках", role="Platform, Security",
          how="""
          CODEOWNERS з кроку 2 уже покриває `.github/` і конфіги. Додайте перевірку, що тестів не стало менше:

          ```yaml .github/workflows/ci.yml: фрагмент job-а test, зібрано з команд git
          - name: Test files must not disappear
            run: |
              git fetch --depth=1 origin main
              base=$(git ls-tree -r --name-only origin/main | grep -c '\\.test\\.ts$' || true)
              now=$(git ls-files | grep -c '\\.test\\.ts$' || true)
              echo "test files: $now (main: $base)"
              [ "$now" -ge "$base" ] || { echo "Файлів з тестами стало менше. Потрібен approve @org/platform."; exit 1; }
          ```
          Те саме зробіть для порогу покриття: число лежить у конфігу під CODEOWNERS, і знизити його без Platform не можна.
          """,
          check="PR, який видаляє файл з тестами, отримує червоний `test` і запит ревʼю від `@org/platform`."),
        I("s3-noself", "Автор задачі не схвалює результат свого агента", role="Tech lead",
          how="""
          - Copilot: approve того, хто поставив задачу, не зараховується в required approvals [[gh_risks]].
          - Інші інструменти: PR відкривається від імені користувача, тому працює звичайна заборона схвалювати власний PR плюс `require_last_push_approval` у ruleset.
          - Ramp і Stripe роблять так само: PR від токена користувача, ревʼю іншого інженера [[ramp_eng, stripe2]].
          """,
          check="У 10 останніх агентських PR approver не збігається з тим, хто поставив задачу."),
        I("s3-prod", "Стежте за продом, зелений CI нічого не гарантує", role="Platform",
          how="""
          У Spotify автоматичне оновлення залежностей пройшло всі перевірки і впало в проді [[spotify_q]]. Тому: поступове розгортання, алерти на SLO, записана команда відкату і хто її виконує. Деталі в workflow [Реліз](workflows.html#wf-release).
          """,
          check="Навчальний відкат у staging займає менше часу, ніж записано в цілі відновлення."),
    ]))
    b.append(h3("s3-exit", "Крок закрито, коли", toc=False))
    b.append(blocks(f"""
    - задача з тригера доходить до PR без людини за екраном, і не менше {field("s3-clean", "частка PR", 4, "%")} таких PR зливаються без правок людини;
    - mutation score критичних модулів не нижчий за {field("s3-ms", "mutation score", 4, "%")}, згода судді з розміткою не нижча за {field("s3-agree", "згода судді", 4, "%")};
    - зміна в перевірках не проходить без людини, вимикач перевірений.
    """))

    # ------------------------------------------------------------------ STEP 4
    b.append(step_head(4, "step-4", "Людина ставить мету", "AI-native", [
        ("агентів на людину", "сотні й тисячі, орієнтир без замірів"), ("роль людини", "мета, межі, втручання при збої"),
        ("хто там уже є", "одиниці компаній з власною платформою"),
    ]))
    b.append(blocks("""
    Орієнтир: Stripe, понад 1 300 PR на тиждень, код повністю від агентів, кожен PR ревʼюїть людина [[stripe2]].

    | Що зробив Stripe | Чим це відтворюється у вас |
    |---|---|
    | запуск тегом у Slack, весь тред іде як контекст | тригер кроку 3 плюс інтеграція Slack вашого інструмента |
    | devbox, ізольований від проду й інтернету, готовий за ~10 с | одноразовий раннер із прогрітим образом, мережа Allowlist only |
    | понад 400 MCP-інструментів через один сервер | один внутрішній MCP-шлюз, allowlist з кроку 0 |
    | детерміновані вузли (лінт, push) чергуються з агентними | workflow, де лінт, тести і push це окремі кроки job-а, поза волею агента |
    | максимум 2 прогони CI, далі людина | правило `needs-human` з кроку 3 |
    | ревʼю просить інженер, який запустив, в іншого інженера | `require_last_push_approval` і CODEOWNERS |
    """))
    b.append(h3("s4-entry", "Умови входу", count="s4-entry-list"))
    b.append(checklist("s4-entry", [
        I("s4-spec", "Специфікації проходять перевірку до коду", role="Tech lead",
          how="Кожна фіча за останній квартал має `spec.md` з критеріями приймання, і кожен критерій має тест з посиланням на нього. Процес: workflow [Нова фіча](workflows.html#wf-feature).",
          check=f"Частка злитих фіч зі `spec.md` за квартал не нижча за {field('s4-spec-pct', 'частка зі spec', 4, '%')}."),
        I("s4-verif", "Перевіркам довіряють без читання кожного diff", role="Platform",
          how="Умови кроку 3 тримаються квартал: mutation score, evals судді, тестові PR з порушенням після кожної зміни в CI.",
          check=f"Частка невдалих змін у проді за квартал не вища за baseline: {field('s4-cfr', 'CFR', 4, '%')}."),
        I("s4-arch", "Архітектура дозволяє малі незалежні зміни", role="Tech lead",
          how="Модулі мають явні контракти під CODEOWNERS, зміна в одному модулі не вимагає синхронного релізу іншого, e2e на критичні сценарії запускаються на кожен PR.",
          check=f"Медіана розміру агентського PR не вища за {field('s4-size', 'розмір PR', 5, 'рядків')}, конфліктів merge між агентами менше одного на тиждень."),
    ]))
    b.append(blocks("Якщо хоча б одна з трьох умов не тримається, автономії має бути менше: поверніть читання кожного PR для відповідних модулів. Не кожній команді цей крок потрібен."))

    lead = ("Чекліст по кожному кроку карти Бориса Черні [[cherny]]. Пункт це дія, спосіб (команда, конфіг або шлях в адмінці) і перевірка. "
            "Назви планів і налаштувань звірено з документацією вендорів 28.11.2026.")
    return page("steps.html", "Кроки 0-4: чекліст", lead, "\n".join(b),
                desc="Чекліст впровадження агентів по кроках 0-4: доступ і політики, цикл самоперевірки, паралельні агенти і гейти репозиторію, фонові агенти.")


# ---------------------------------------------------------------------- diagrams
WT = dict(
    id="dg-worktree", title="worktree: що спільне, а що своє в кожній копії", w=980, h=360,
    legend='<div class="dg-key"><span><i class="k-ag"></i>копія агента</span><span><i class="k-hu"></i>ваша копія</span></div>',
    groups=[dict(x=250, y=52, w=714, h=206, label="робочі теки: окремі HEAD, index, файли"),
            dict(x=250, y=282, w=714, h=62, label="спільне для машини: тут копії конфліктують")],
    nodes=[
        dict(id="git", x=16, y=100, w=190, h=110, kind="store", title="app/.git", lines=["objects, refs/heads/*", "config, hooks", "worktrees/<id>/ на кожну", "додаткову теку"]),
        dict(id="main", x=268, y=74, w=214, h=168, kind="human", title="app/", lines=["branch: main", "HEAD, index: свої", ".env (оригінал)", "node_modules/", "PORT=3000", "compose -p app"]),
        dict(id="w1", x=500, y=74, w=228, h=168, kind="agent", title=".claude/worktrees/feat-auth/", lines=["branch: worktree-feat-auth", "HEAD, index: свої", ".env (копія, .worktreeinclude)", "node_modules/ (npm ci)", "PORT=3001", "compose -p feat-auth"]),
        dict(id="w2", x=738, y=74, w=214, h=168, kind="agent", title=".claude/worktrees/fix-142/", lines=["branch: worktree-fix-142", "HEAD, index: свої", ".env (копія)", "node_modules/ (npm ci)", "PORT=3002", "compose -p fix-142"]),
        dict(id="host", x=268, y=298, w=684, h=34, kind="ext", title="порти хоста  ·  docker daemon  ·  ~/.aws, ~/.ssh  ·  глобальні кеші пакетів", lines=[]),
    ],
    edges=[
        dict(a="git", b="main", pa="r", pb="l", dya=-30, dyb=-40, label=""),
        dict(a="git", b="w1", pa="t", pb="t", via=[(111, 30), (610, 30)], label="git worktree add <path> -b <branch>", lx=360, ly=34),
        dict(a="git", b="w2", pa="t", pb="t", dxa=20, via=[(131, 14), (845, 14)], label="", ),
    ],
)

S2 = dict(
    id="dg-pr", title="крок 2: шлях одного агентського PR", lw=172,
    lanes=[("h", "Людина", "автор задачі / ревʼюер", "human"), ("a", "Агент", "локально, свій worktree", "agent"),
           ("g", "GitHub", "PR, ruleset main", "sys"), ("c", "CI", "GitHub Actions", "sys"), ("r", "AI-ревʼюер", "Comment review", "sys")],
    steps=[
        dict(frm="h", to="a", msg="claude -w feat-123", note="задача + критерії приймання", what="Запускає агента в окремому worktree і дає підзадачу", inp="підзадача за шаблоном", out="сесія в `.claude/worktrees/feat-123`"),
        dict(frm="a", msg="make verify", note="до зеленого", what="Пише код і ганяє локальний цикл після кожної зміни", inp="`AGENTS.md`, код", out="коміти в гілці", gate_txt="хук `PostToolUse` з лінтером"),
        dict(frm="a", to="g", msg="gh pr create --draft --fill", what="Пушить гілку і відкриває draft PR за шаблоном", inp="гілка `worktree-feat-123`", out="draft PR"),
        dict(frm="g", to="c", msg="on: pull_request", what="Запускає workflow", inp="подія PR", out="jobs"),
        dict(frm="c", msg="lint test build secret-scan pr-size", what="Виконує jobs з `permissions: contents: read`", inp="код PR", out="статуси чеків"),
        dict(frm="c", to="a", msg="gh pr checks --watch", style="err", note="червоний: агент читає лог і пушить фікс", what="Агент читає впалий чек, виправляє, пушить", inp="лог job-а", out="новий коміт", gate_txt="максимум 2 прогони, далі `needs-human`"),
        dict(frm="g", gate="auto", msg="required checks", what="Ruleset не пускає далі без зелених чеків", inp="статуси", out="PR можна ревʼюїти", gate_txt="`required_status_checks`"),
        dict(frm="g", to="r", msg="request review", what="Запитує AI-ревʼю за правилом ruleset", inp="diff", out="запит"),
        dict(frm="r", to="g", msg="inline comments", style="ret", what="Лишає коментарі без approve і без блокування", inp="diff, `AGENTS.md`", out="коментарі в PR"),
        dict(frm="a", to="g", msg="git push (fix)", note="до 2 кіл", what="Виправляє прийняті зауваження, відповідає в тредах", inp="коментарі", out="коміт, resolved-треди"),
        dict(frm="a", to="g", msg="gh pr ready", what="Знімає draft, GitHub просить ревʼю в CODEOWNERS", inp="зелений PR", out="review request"),
        dict(frm="h", gate="human", msg="approve + merge", note="не той, хто пушив останній коміт", who="Людина", what="Читає логіку і контракти, схвалює і зливає", inp="PR, тріаж AI-ревʼю", out="коміт у `main`", gate_txt="CODEOWNERS, `require_last_push_approval`"),
    ],
    frames=[dict(a=3, b=5, kind="loop", label="до 2 прогонів CI", lanes=(1, 3)),
            dict(a=7, b=9, kind="loop", label="до 2 кіл AI-ревʼю", lanes=(1, 4))],
)

BG = dict(
    steps=[
        dict(n=1, who="Тригер", what="Передає задачу агенту: issue з міткою, згадка в PR, розклад або алерт", inp="текст задачі, посилання на issue", out="запуск в одноразовій пісочниці", gate_txt="запускає тільки користувач із write-доступом"),
        dict(n=2, who="Агент", what="Робить зміну і запускає `make verify`; лінт, тести і збірка йдуть окремими кроками job-а", inp="`AGENTS.md`, скіли, MCP з allowlist", out="коміти в гілці `agent/*`", gate_txt="`--max-turns`, `timeout-minutes`, мережа за allowlist"),
        dict(n=3, who="LLM-суддя", what="Порівнює diff із задачею: чи зроблено те, що просили, і чи не зачеплені тести", inp="задача, diff", out="`pass` або `fail` з причиною", gate="auto", gate_txt="`fail` повертає агенту на одну спробу"),
        dict(n=4, who="Агент", what="Відкриває draft PR за шаблоном з посиланням на run", inp="вердикт `pass`", out="draft PR"),
        dict(n=5, who="CI", what="Проганяє ті самі перевірки на стороні GitHub", inp="код PR", out="статуси чеків", gate="auto", gate_txt="`required_status_checks`; після 2 червоних прогонів мітка `needs-human`"),
        dict(n=6, who="Людина", what="Читає PR, схвалює і зливає. Зміни в `.github/` і конфігах перевірок додатково схвалює Platform", inp="зелений PR, вердикт судді", out="коміт у `main`", gate="human", gate_txt="не автор задачі; CODEOWNERS"),
        dict(n=7, who="CI/CD", what="Викочує через environment `production`, телеметрія і алерти йдуть у нагляд", inp="`main`", out="реліз, метрики", gate="human", gate_txt="Required reviewers на environment"),
    ],
    id="dg-bg", title="крок 3: фоновий агент від тригера до merge", w=1000, h=416,
    legend='<div class="dg-key"><span><i class="k-h"></i>гейт людини</span><span><i class="k-a"></i>автоматичний гейт</span><span><i class="k-e"></i>збій: назад агенту</span></div>',
    groups=[dict(x=196, y=52, w=396, h=236, label="одноразова пісочниця: VM або контейнер на задачу"),
            dict(x=604, y=52, w=378, h=236, label="GitHub: ruleset main")],
    nodes=[
        dict(id="trg", x=16, y=76, w=150, h=92, kind="sys", title="тригер", lines=["issue + label", "@agent у PR", "schedule, alert"]),
        dict(id="ctx", x=16, y=204, w=150, h=76, kind="store", title="контекст", lines=["AGENTS.md, skills", "MCP (allowlist)"]),
        dict(id="ag", x=214, y=76, w=170, h=92, kind="agent", title="агент", lines=["checkout гілки", "--max-turns 30", "токен: contents"]),
        dict(id="chk", x=408, y=76, w=166, h=92, kind="sys", title="make verify", lines=["lint, test, build", "детерміновані кроки", "поза волею агента"]),
        dict(id="net", x=214, y=204, w=170, h=66, kind="ext", title="egress allowlist", lines=["реєстри пакетів", "github.com"]),
        dict(id="jdg", x=408, y=204, w=166, h=66, kind="gate-a", title="LLM-суддя", lines=["pass / fail + причина", "пройшов evals"]),
        dict(id="pr", x=620, y=76, w=156, h=92, kind="sys", title="draft PR", lines=["гілка agent/*", "шаблон PR", "посилання на run"]),
        dict(id="ci", x=798, y=76, w=176, h=92, kind="gate-a", title="required checks", lines=["lint test build", "secret-scan", "pr-size"]),
        dict(id="own", x=620, y=204, w=156, h=66, kind="sys", title="CODEOWNERS", lines=[".github/, конфіги", "тестів і лінтера"]),
        dict(id="hum", x=798, y=204, w=176, h=66, kind="gate-h", title="людина: approve", lines=["не автор задачі", "merge"]),
        dict(id="prod", x=798, y=332, w=176, h=66, kind="sys", title="deploy", lines=["environment: production", "required reviewers"]),
        dict(id="mon", x=408, y=332, w=376, h=66, kind="store", title="нагляд", lines=["OTel: cost, tool_decision · audit log · SLO-алерти", "вимикач: gh workflow disable"]),
    ],
    edges=[
        dict(a="trg", b="ag", n=1, label=""),
        dict(a="ctx", b="ag", pa="r", pb="l", dyb=30, via=[(190, 242), (190, 152)], label=""),
        dict(a="ag", b="chk", n=2, label=""),
        dict(a="ag", b="net", pa="b", pb="t", label=""),
        dict(a="chk", b="jdg", pa="b", pb="t", n=3, label=""),
        dict(a="jdg", b="ag", pa="l", pb="b", dxb=50, style="err", via=[(396, 237), (396, 186), (349, 186)], label="fail", lx=376, ly=182),
        dict(a="jdg", b="pr", pa="r", pb="l", n=4, via=[(602, 237), (602, 122)], label="pass", lx=602, ly=184),
        dict(a="pr", b="ci", n=5, label=""),
        dict(a="ci", b="hum", pa="b", pb="t", n=6, label=""),
        dict(a="own", b="hum", label=""),
        dict(a="ci", b="ag", pa="t", pb="t", style="err", via=[(886, 22), (299, 22)], label="червоний чек: до 2 прогонів CI, далі needs-human", lx=594, ly=26),
        dict(a="hum", b="prod", pa="b", pb="t", n=7, label=""),
        dict(a="prod", b="mon", pa="l", pb="r", style="ret", label=""),
    ],
)
