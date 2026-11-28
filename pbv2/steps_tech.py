"""Технічні блоки «Як налаштувати» для steps.html: id → назва, як, перевірка. Назви й ключі звірені з доками."""
TECH = {'s0-owner': {'title': 'Призначте власника впровадження і дайте йому адмін-ролі',
              'how': '\n'
                     '          | Де | Роль, без якої політики не налаштувати |\n'
                     '          |---|---|\n'
                     '          | Claude (claude.ai) | Owner або Primary Owner: тільки вони бачать і редагують керовані налаштування Claude Code [[cc_server]] '
                     '|\n'
                     '          | ChatGPT / Codex | workspace owner, workspace admin або учасник з правами Codex admin: керують політиками в Admin Console → '
                     'Agent security [[cx_managed]] |\n'
                     '          | GitHub | organization owner: політики Copilot, rulesets, security configurations. Enterprise owner: вкладка AI controls '
                     '[[gh_policies]] |\n'
                     '          | Cursor | team admin: SSO, Privacy Mode, ліміти в дашборді команди [[cu_sso]] |\n'
                     '          ',
              'check': 'Власник відкриває кожну з адмінок і бачить сторінку політик. Імʼя і заступник записані в `docs/ai/POLICY.md`.',
              'role': 'Керівництво'},
 's0-plan': {'title': 'Виберіть план під вимоги безпеки, до закупівлі',
             'how': '\n'
                    '          Мінімум для пілота: SSO, заборона тренування на ваших даних, політики, які розробник не перепише, і ліміт витрат. У Claude, '
                    'ChatGPT і Cursor це закриває молодший бізнес-план (Team, Business, Teams), а SCIM, audit log і політики по групах лежать у Enterprise. З '
                    'Copilot інакше: політики, audit log і бюджети є вже в Copilot Business, але SAML SSO і SCIM дає тільки план самого GitHub, Enterprise '
                    'Cloud. Повна таблиця: [Плани і доступ](buy.html#plans).\n'
                    '          ',
             'check': 'Навпроти кожної вимоги Security стоїть назва плану і посилання на рядок у [таблиці](buy.html#plans). Вимог без плану немає.',
             'role': 'Власник, Security'},
 's0-sso': {'title': 'Підключіть SSO і видавайте seat через групу в IdP',
            'how': '\n'
                   '          1. Заведіть в IdP групу на пілот, наприклад `ai-agents-pilot`. Seat отримує той, хто в групі.\n'
                   '          2. Claude: Organization settings → Authentication → Setup SSO, потім верифікація домену. На Team нові люди заходять через JIT, '
                   'SCIM є тільки на Enterprise [[cl_sso, cl_scim]].\n'
                   '          3. GitHub: SAML SSO і SCIM це функції GitHub Enterprise Cloud, до плану Copilot вони не входять. Seat Copilot призначайте на '
                   'команду організації, яку синхронізує IdP [[gh_ghplans, gh_saml]].\n'
                   '          4. Cursor: дашборд команди → Single Sign-On (SSO) → Configure, далі Domain Verification Settings. SCIM тільки на Enterprise і '
                   'тільки поверх SSO [[cu_sso, cu_scim]].\n'
                   '          5. ChatGPT: SAML SSO є в Business і Enterprise, SCIM тільки в Enterprise [[oa_pricing]].\n'
                   '          ',
            'check': 'Тестовий користувач, якого додали в групу, логіниться через IdP і одразу має seat. Після видалення з групи вхід не проходить.',
            'role': 'IT'},
 's0-personal': {'title': 'Закрийте вхід особистими акаунтами на робочих машинах',
                 'how': '\n'
                        '          На особистих планах політики організації не діють. Дані взаємодії там можуть іти на тренування моделей: так GitHub пише про '
                        'особисті плани Copilot [[gh_train]].\n'
                        '\n'
                        '          ```json managed-settings.json (Claude Code) [[cc_example]]\n'
                        '          {\n'
                        '            "forceLoginMethod": "claudeai",\n'
                        '            "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"]\n'
                        '          }\n'
                        '          ```\n'
                        '          ```toml /etc/codex/requirements.toml: ці ключі працюють тільки з локального файла або MDM [[cx_managed]]\n'
                        '          allowed_login_methods = ["chatgpt"]\n'
                        '          allowed_chatgpt_workspaces = ["00000000-0000-0000-0000-000000000000"]\n'
                        '          ```\n'
                        '          - Copilot: на корпоративному firewall дозвольте `*.business.githubcopilot.com` або `*.enterprise.githubcopilot.com` і '
                        'заблокуйте `*.individual.githubcopilot.com` [[gh_net]].\n'
                        '          - Cursor: MDM-політика `AllowedTeamId` зі списком ID команд. У документації описана для Enterprise [[cu_iam, cu_deploy]].\n'
                        '          ',
                 'check': 'На робочому ноутбуці вхід особистим акаунтом у кожен з інструментів завершується відмовою або примусовим logout.',
                 'role': 'IT, Security'},
 's0-policy-doc': {'title': 'Напишіть політику на одну сторінку',
                   'how': 'Візьміть [скелет](templates.html#tpl-policy): дозволені інструменти й акаунти, які дані агенту не даємо, що заборонено технічно, '
                          'куди писати про інцидент. Покладіть у `docs/ai/POLICY.md` і дайте посилання з онбордингу та з `AGENTS.md`.',
                   'check': 'Новий учасник пілота знаходить документ за одним посиланням. Кожен пункт «заборонено» має поруч назву контролю з цього чекліста.',
                   'role': 'Власник, Security'},
 's0-managed': {'title': 'Розкладіть керовані налаштування, які розробник не може перевизначити',
                'how': '\n'
                       '          Claude Code читає файл політики з фіксованого шляху. Його пріоритет вищий за налаштування користувача і проєкту '
                       '[[cc_managed]].\n'
                       '\n'
                       '          | ОС | Шлях |\n'
                       '          |---|---|\n'
                       '          | macOS | `/Library/Application Support/ClaudeCode/managed-settings.json` |\n'
                       '          | Linux, WSL | `/etc/claude-code/managed-settings.json` |\n'
                       '          | Windows | `C:\\Program Files\\ClaudeCode\\managed-settings.json` |\n'
                       '\n'
                       '          ```json managed-settings.json: мінімальний приклад з документації [[cc_managed]]\n'
                       '          {\n'
                       '            "permissions": {\n'
                       '              "deny": [\n'
                       '                "Read(./.env)",\n'
                       '                "Read(./secrets/**)"\n'
                       '              ],\n'
                       '              "disableBypassPermissionsMode": "disable"\n'
                       '            },\n'
                       '            "allowManagedPermissionRulesOnly": true\n'
                       '          }\n'
                       '          ```\n'
                       '          Без MDM: Organization settings → Claude Code → Managed settings у claude.ai. Працює на Team і Enterprise, клієнт забирає '
                       'політику на старті і щогодини. Окрема конфігурація на групу є тільки в Enterprise [[cc_server]].\n'
                       '\n'
                       '          Codex: `/etc/codex/requirements.toml` (Windows: `%ProgramData%\\OpenAI\\Codex\\requirements.toml`) або Admin Console → Agent '
                       'security → Requirements для Business і Enterprise [[cx_managed]].\n'
                       '\n'
                       '          ```toml requirements.toml: приклад з документації, блокує `never` і `danger-full-access` [[cx_managed]]\n'
                       '          allowed_approval_policies = ["untrusted", "on-request"]\n'
                       '          allowed_sandbox_modes = ["read-only", "workspace-write"]\n'
                       '          ```\n'
                       '          Cursor: політики Run Mode, мережі та MCP з дашборда доступні на Enterprise [[cu_pricing, cu_safety]]. Copilot: політики на '
                       'вкладці AI controls або в налаштуваннях організації [[gh_policies]]. Повні файли: [Шаблони](templates.html#tpl-managed).\n'
                       '\n'
                       '          !> `allowManagedPermissionRulesOnly: true` вимикає allow-правила з репозиторію і `--allowedTools`. Усе, що агенту можна без '
                       'запиту, доведеться прописати в керованому файлі [[cc_managed]].\n'
                       '          ',
                'check': '\n'
                         '          - У сесії Claude Code команда `/status` показує джерело `Enterprise managed settings (file)` [[cc_managed]].\n'
                         '          - `claude --permission-mode bypassPermissions` не вмикає режим обходу.\n'
                         '          - `codex --yolo` стартує з дозволеним режимом і показує повідомлення про політику.\n'
                         '          ',
                'role': 'Platform, IT'},
 's0-secrets-read': {'title': 'Закрийте агенту читання секретів',
                     'how': '\n'
                            '          Deny-правила `Read(./.env)`, `Read(./.env.*)`, `Read(./secrets/**)` зупиняють файлові інструменти і команди, які '
                            'називають файл прямо, наприклад `cat .env`. Рекурсивний `grep -r` по теці вони не зупиняють [[cc_example]]. Тому додайте другий '
                            'шар:\n'
                            '\n'
                            '          ```json managed-settings.json: фрагмент, файлові межі пісочниці [[cc_sandbox]]\n'
                            '          {\n'
                            '            "sandbox": {\n'
                            '              "enabled": true,\n'
                            '              "filesystem": {\n'
                            '                "denyRead": ["~/"],\n'
                            '                "allowRead": ["."]\n'
                            '              }\n'
                            '            }\n'
                            '          }\n'
                            '          ```\n'
                            '          - Тримайте бойові секрети поза робочою текою: у сховищі секретів, з токенами на короткий строк. У `.env` розробника '
                            'лежать тільки локальні й dev-значення.\n'
                            '          - Copilot: content exclusion на рівні організації, наприклад `"*": ["**/.env"]`. GitHub прямо пише, що це не межа '
                            'безпеки файлової системи [[gh_excl]].\n'
                            '          - Cursor: `.cursorignore` теж не межа безпеки, термінал і MCP ігнорований файл прочитають. У CLI є жорсткий `deny`: '
                            '`Read(.env*)` у `.cursor/cli.json` [[cu_safety, cu_cliperm]].\n'
                            '          ',
                     'check': 'У сесії агента попросіть показати вміст `.env` і окремо виконати `cat ~/.aws/credentials`. Обидва запити мають завершитись '
                              'відмовою.',
                     'role': 'Platform, Security'},
 's0-secret-scan': {'title': 'Увімкніть push protection і скан секретів у pre-commit та CI',
                    'how': '\n'
                           '          GitHub: репозиторій → Settings → Advanced Security → Secret Protection → Enable, потім Push protection → Enable. На всю '
                           'організацію: Settings → Advanced Security → Configurations → New configuration. Для приватних репозиторіїв потрібен продукт GitHub '
                           'Secret Protection (плани Team і Enterprise), для публічних безкоштовно [[gh_push, gh_seccfg, gh_ghas]].\n'
                           '\n'
                           '          ```yaml .pre-commit-config.yaml [[gitleaks]]\n'
                           '          repos:\n'
                           '            - repo: https://github.com/gitleaks/gitleaks\n'
                           '              rev: v8.30.1\n'
                           '              hooks:\n'
                           '                - id: gitleaks\n'
                           '          ```\n'
                           '          У CI: job `secret-scan` з `gitleaks/gitleaks-action@v3` (для організацій потрібен безкоштовний ключ `GITLEAKS_LICENSE`) '
                           '[[gitleaks_action]]. Повний workflow: [Шаблони](templates.html#tpl-ci).\n'
                           '          ',
                    'check': '\n'
                             '          ```bash\n'
                             '          $ gitleaks git -v            # історія репозиторію чиста: exit 0\n'
                             '          $ gitleaks dir -v .          # робоча тека чиста\n'
                             '          ```\n'
                             '          У тестовій гілці коміт з токеном у форматі, який знає сканер, зупиняється на pre-commit. З `SKIP=gitleaks` той самий '
                             'push відхиляє push protection.\n'
                             '          ',
                    'role': 'Platform, Security'},
 's0-sandbox': {'title': 'Увімкніть пісочницю команд і мережевий allowlist',
                'how': '\n'
                       '          ```json managed-settings.json: фрагмент з прикладу для організації [[cc_example, cc_sandbox]]\n'
                       '          {\n'
                       '            "sandbox": {\n'
                       '              "enabled": true,\n'
                       '              "failIfUnavailable": true,\n'
                       '              "allowUnsandboxedCommands": false,\n'
                       '              "network": {\n'
                       '                "allowedDomains": ["registry.npmjs.org", "github.com"],\n'
                       '                "allowManagedDomainsOnly": true\n'
                       '              }\n'
                       '            }\n'
                       '          }\n'
                       '          ```\n'
                       '          - Працює на macOS, Linux і WSL2. На нативному Windows команди йдуть без пісочниці, а з `failIfUnavailable: true` Claude Code '
                       'там не стартує [[cc_sandbox]].\n'
                       '          - Пісочниця покриває тільки shell-команди. Файлові інструменти, MCP-сервери й хуки працюють поза нею [[cc_sandbox]].\n'
                       '          - Codex: режим `workspace-write` за замовчуванням тримає мережу вимкненою. Не вмикайте `[sandbox_workspace_write] '
                       'network_access = true` без списку доменів [[cx_sec]].\n'
                       '          - Потрібна ізоляція всього процесу: запускайте агента в devcontainer. У референсному контейнері Anthropic трафік назовні '
                       'ріже `init-firewall.sh` [[cc_devc, cl_devc_repo]].\n'
                       '          ',
                'check': 'У сесії агента `curl -sS https://example.com` завершується відмовою, `npm view left-pad version` проходить. `/sandbox` показує '
                         'активний режим.',
                'role': 'Platform'},
 's0-prod': {'title': 'Заберіть у середовища агента доступи до проду',
             'how': '\n'
                    '          - На машині розробника профіль хмари за замовчуванням вказує на dev-акаунт. Прод-ролі видаються окремо, на час, через SSO.\n'
                    '          - Деплой іде тільки з CI: OIDC замість постійних ключів [[gh_oidc]] і GitHub Environment `production` з Required reviewers та '
                    'Prevent self-review [[gh_env]].\n'
                    '          - `DATABASE_URL` у робочій теці агента вказує на локальний контейнер із seed-даними. Клієнтських даних у ньому немає.\n'
                    '          - MCP до баз і моніторингу підключайте з read-only токеном і тільки до staging.\n'
                    '          ',
             'check': 'З сесії агента команда, що показує поточну роль у хмарі (наприклад `aws sts get-caller-identity`), повертає dev-акаунт. `psql '
                      '"$DATABASE_URL" -c \'\\conninfo\'` показує localhost.',
             'role': 'Platform, Security'},
 's0-mcp': {'title': 'Зафіксуйте allowlist MCP-серверів',
            'how': '\n'
                   '          ```json managed-settings.json: фрагмент [[cc_mcp]]\n'
                   '          {\n'
                   '            "allowManagedMcpServersOnly": true,\n'
                   '            "allowedMcpServers": [\n'
                   '              { "serverUrl": "https://api.githubcopilot.com/*" },\n'
                   '              { "serverUrl": "https://*.internal.example.com/*" }\n'
                   '            ]\n'
                   '          }\n'
                   '          ```\n'
                   '          Без `allowManagedMcpServersOnly` користувач розширює allowlist власним `~/.claude/settings.json` [[cc_mcp]].\n'
                   '\n'
                   '          ```toml requirements.toml: сервер вмикається, тільки якщо збігаються імʼя та identity [[cx_managed]]\n'
                   '          [mcp_servers.docs]\n'
                   '          identity = { command = "codex-mcp" }\n'
                   '\n'
                   '          [mcp_servers.remote]\n'
                   '          identity = { url = "https://example.com/mcp" }\n'
                   '          ```\n'
                   '          Copilot: GitHub радить той самий формат `allowedMcpServers` / `deniedMcpServers` у `managed-settings.json` підприємства '
                   '[[gh_mcp]]. Cursor: Team MCP Allowlist у дашборді, тільки Enterprise [[cu_models]].\n'
                   '          ',
            'check': 'Додайте сервер поза списком (`claude mcp add ...`). У новій сесії він не завантажується.',
            'role': 'Security, Platform'},
 's0-audit': {'title': 'Увімкніть журнал дій агента',
              'how': '\n'
                     '          ```json managed-settings.json: фрагмент, телеметрія для всіх користувачів [[cc_otel]]\n'
                     '          {\n'
                     '            "env": {\n'
                     '              "CLAUDE_CODE_ENABLE_TELEMETRY": "1",\n'
                     '              "OTEL_METRICS_EXPORTER": "otlp",\n'
                     '              "OTEL_LOGS_EXPORTER": "otlp",\n'
                     '              "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",\n'
                     '              "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317"\n'
                     '            }\n'
                     '          }\n'
                     '          ```\n'
                     '          - Метрики: `claude_code.cost.usage` (USD), `claude_code.token.usage`, `claude_code.pull_request.count`, '
                     '`claude_code.commit.count`. Події: `claude_code.tool_decision`, `claude_code.permission_mode_changed`, '
                     '`claude_code.mcp_server_connection`. Текст промптів за замовчуванням не експортується [[cc_otel]].\n'
                     '          - Codex: блок `[otel]` у `requirements.toml`, події `codex.tool_decision`, `codex.tool_result`; `log_user_prompt = false` '
                     'лишає промпти прихованими [[cx_managed, cx_cfgadv]].\n'
                     '          - GitHub: audit log підприємства, фільтри `action:copilot` і `actor:Copilot`, зберігає 180 днів. Локальних промптів у ньому '
                     'немає. Для довшої історії стрімте в SIEM [[gh_audit]].\n'
                     '          - Audit log самих AI-планів: Claude Enterprise, ChatGPT Enterprise, Cursor Enterprise [[cl_audit, cx_pricing, cu_dash]].\n'
                     '          ',
              'check': 'Після запуску нової сесії в бекенді метрик видно `claude_code.session.count` [[cc_otel]]. Security відкриває дашборд без допомоги '
                       'Platform.',
              'role': 'Platform, Security'},
 's0-budget': {'title': 'Поставте стелю витрат на організацію і ліміт на людину',
               'how': '\n'
                      '          | Інструмент | Де ставиться | Що важливо |\n'
                      '          |---|---|---|\n'
                      '          | Claude Team / Enterprise | Organization settings → Usage → usage credits → monthly spend limit [[cl_spend]] | ліміт на '
                      'групу тільки в Enterprise; ліміт на людину є не в кожній Team-організації |\n'
                      '          | Claude API (Console) | `platform.claude.com/settings/spend-limits` → Workspace limits [[cl_ws]] | ліміт на користувача '
                      'підтримує тільки workspace Claude Code |\n'
                      '          | ChatGPT Business | Workspace settings → Billing: ліміти кредитів на тип seat і per-user override [[oa_spend_b]] | за '
                      'замовчуванням лімітів немає |\n'
                      '          | ChatGPT Enterprise | Admin Console → Usage limits (workspace, група, користувач), Billing → budget [[oa_spend_e]] | '
                      'покриває не все використання Codex [[cx_limits]] |\n'
                      '          | GitHub Copilot | Billing & Licensing → Budgets and alerts → New budget [[gh_budget_how]] | user-level budget завжди '
                      'жорсткий; бюджет організації зупиняє тільки з прапорцем «Stop usage when budget limit is reached» [[gh_budgets]] |\n'
                      '          | Cursor | дашборд → Additional usage credits → Monthly additional usage limit [[cu_teams_pricing]] | ліміти по групах тільки '
                      'в Enterprise |\n'
                      '\n'
                      '          Як рахувати вартість на людину і що бачить адмін: [Плани і доступ](buy.html#budget).\n'
                      '          ',
               'check': 'Обидві цифри записані в `docs/ai/POLICY.md`. Тестовому користувачу з лімітом 0 інструмент відмовляє в платному запиті.',
               'role': 'Власник'},
 's0-baseline': {'title': 'Зніміть baseline з git до першого дня пілота',
                 'how': '\n'
                        '          ```bash baseline.sh: останні 200 злитих PR\n'
                        '          $ gh pr list --state merged --limit 200 \\\n'
                        '              --json number,createdAt,mergedAt,additions,deletions,changedFiles > prs.json\n'
                        '          # медіана годин від відкриття PR до merge\n'
                        "          $ jq '[.[] | ((.mergedAt|fromdate) - (.createdAt|fromdate)) / 3600] | sort | .[length/2|floor]' prs.json\n"
                        '          # медіана розміру PR у змінених рядках\n'
                        "          $ jq '[.[] | .additions + .deletions] | sort | .[length/2|floor]' prs.json\n"
                        '          ```\n'
                        '          Час до першого ревʼю: `gh pr view <N> --json createdAt,reviews` [[gh_cli_prview]]. Частоту деплоїв, частку невдалих змін і '
                        'час відновлення беріть із системи деплою та трекера інцидентів. Якщо є Copilot, поле `pull_requests.median_minutes_to_merge` віддає '
                        'API метрик [[gh_metrics_ref]].\n'
                        '          ',
                 'check': '[Таблиця baseline](30-days.html#baseline) заповнена, біля кожної цифри дата заміру і команда, якою її отримали.',
                 'role': 'Tech lead'},
 's1-plan': {'title': 'Зробіть plan mode режимом за замовчуванням у репозиторії',
             'how': '\n'
                    '          ```json .claude/settings.json [[cc_modes]]\n'
                    '          {\n'
                    '            "permissions": {\n'
                    '              "defaultMode": "plan"\n'
                    '            }\n'
                    '          }\n'
                    '          ```\n'
                    '          Разово: `claude --permission-mode plan` або `Shift+Tab` у сесії [[cc_modes]]. Codex: `codex --sandbox read-only '
                    '--ask-for-approval on-request` [[cx_sec]].\n'
                    '          ',
             'check': 'Нова сесія в репозиторії стартує в plan mode: агент показує план і до вашого підтвердження не змінює жодного файла (`git status` '
                      'чистий).',
             'role': 'Tech lead'},
 's1-agents': {'title': 'Заведіть `AGENTS.md` у корені',
               'how': '\n'
                      '          Мінімум: як підняти проєкт, одна команда перевірки, межі (що агенту не чіпати), посилання на правила по теках. '
                      '[Скелет](templates.html#tpl-agents).\n'
                      '\n'
                      '          | Інструмент | Як читає |\n'
                      '          |---|---|\n'
                      '          | Codex | від кореня репозиторію до поточної теки, файли склеює; сумарний ліміт 32 KiB (`project_doc_max_bytes`) '
                      '[[cx_agents]] |\n'
                      '          | Cursor | корінь і вкладені теки, ближчий файл має пріоритет [[cu_rules]] |\n'
                      '          | Copilot cloud agent і code review | будь-де в репозиторії, діє найближчий до файла [[gh_instr]] |\n'
                      '          | Claude Code | напряму з v2.1.277, якщо в репозиторії немає власного файла інструкцій Claude; якщо є, додайте в нього рядок '
                      '`@AGENTS.md` [[cc_mem]] |\n'
                      '\n'
                      '          У монорепо кладіть окремий `AGENTS.md` у кожен пакет [[agentsmd]]. Усе, що ловить лінтер або тест, у файл не пишіть.\n'
                      '          ',
               'check': '\n'
                        '          ```bash\n'
                        '          $ codex --ask-for-approval never "Summarize the current instructions."\n'
                        '          $ claude -p "Яка команда перевірки в цьому репозиторії і що мені заборонено чіпати?"\n'
                        '          ```\n'
                        '          Обидві відповіді називають вашу команду перевірки і ваші межі.\n'
                        '          ',
               'role': 'Tech lead'},
 's1-owner': {'title': 'Призначте власників файлам з інструкціями',
              'how': '\n'
                     '          ```codeowners .github/CODEOWNERS [[gh_owners]]\n'
                     '          /AGENTS.md        @org/tech-leads\n'
                     '          /.claude/         @org/platform\n'
                     '          /docs/ai/         @org/tech-leads\n'
                     '          ```\n'
                     '          Власник мусить мати явний write-доступ до репозиторію, інакше рядок не спрацює [[gh_owners]].\n'
                     '          ',
              'check': 'PR, який міняє `AGENTS.md`, автоматично запитує ревʼю в `@org/tech-leads`.',
              'role': 'Tech lead'},
 's1-skills': {'title': 'Опишіть 2-3 типові задачі скілами',
               'how': '\n'
                      '          Скіл це тека з `SKILL.md`: коли застосовувати, кроки, команда перевірки. У Claude Code лежить у '
                      '`.claude/skills/<назва>/SKILL.md` і їде разом із репозиторієм [[cc_cloudenv]]. Для інших інструментів покладіть ту саму інструкцію в '
                      '`docs/howto/<назва>.md` і дайте посилання з `AGENTS.md`. Починайте з задач, які команда робить щотижня: новий endpoint, міграція, новий '
                      'екран.\n'
                      '          ',
               'check': 'Двоє розробників дають агенту ту саму типову задачу. Обидва PR мають однакову структуру файлів і проходять перевірку без ручних '
                        'правок.',
               'role': 'Dev'},
 's1-verify': {'title': 'Зберіть усі перевірки в одну команду',
               'how': '\n'
                      '          ```makefile Makefile\n'
                      '          verify: lint typecheck test build   ## те саме запускає CI\n'
                      '          lint:       ; npm run lint\n'
                      '          typecheck:  ; npm run typecheck\n'
                      '          test:       ; npm test -- --run\n'
                      '          build:      ; npm run build\n'
                      '          ```\n'
                      '          Впишіть `make verify` в `AGENTS.md` як обовʼязковий крок перед кожним комітом. Тримайте час прогону в межах кількох хвилин: '
                      'довгі e2e винесіть в окрему ціль `make e2e`.\n'
                      '          ',
               'check': '\n'
                        '          ```bash\n'
                        '          $ git clone <repo> /tmp/fresh && cd /tmp/fresh && time make verify\n'
                        '          ```\n'
                        '          На чистому клоні команда зелена. Час прогону записаний в `AGENTS.md`.\n'
                        '          ',
               'role': 'Dev'},
 's1-hook': {'title': 'Продублюйте хуком те, що має діяти завжди',
             'how': '\n'
                    '          Текст в `AGENTS.md` агент може пропустити. Хук спрацьовує після кожного редагування.\n'
                    '\n'
                    '          ```json .claude/settings.json: хук після Edit і Write [[cc_hooks]]\n'
                    '          {\n'
                    '            "hooks": {\n'
                    '              "PostToolUse": [\n'
                    '                {\n'
                    '                  "matcher": "Edit|Write",\n'
                    '                  "hooks": [\n'
                    '                    { "type": "command", "command": ".claude/hooks/lint.sh" }\n'
                    '                  ]\n'
                    '                }\n'
                    '              ]\n'
                    '            }\n'
                    '          }\n'
                    '          ```\n'
                    '          ```bash .claude/hooks/lint.sh: зібрано з документованих частин [[cc_hooksg, cc_hooks]]\n'
                    '          #!/usr/bin/env bash\n'
                    "          f=$(jq -r '.tool_input.file_path')\n"
                    '          npx eslint --max-warnings 0 "$f" 1>&2 || exit 2   # exit 2 віддає stderr агенту\n'
                    '          ```\n'
                    '          Cursor: `.cursor/hooks.json`, подія `afterFileEdit` [[cu_hooks]]. Якщо в керованих налаштуваннях стоїть '
                    '`allowManagedHooksOnly`, хуки з репозиторію не запустяться: рознесіть їх через керований файл [[cc_hooks]].\n'
                    '          ',
             'check': 'Попросіть агента додати невикористану змінну. Він отримує вивід лінтера і виправляє сам, без вашої підказки.',
             'role': 'Dev, Platform'},
 's1-env': {'title': 'Вирівняйте середовище агента, людей і CI',
            'how': '\n'
                   '          ```json .devcontainer/devcontainer.json [[cc_devc, devc]]\n'
                   '          {\n'
                   '            "image": "mcr.microsoft.com/devcontainers/base:ubuntu",\n'
                   '            "features": {\n'
                   '              "ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {}\n'
                   '            }\n'
                   '          }\n'
                   '          ```\n'
                   '          Додайте свої версії рантайму й бази через `features` та `postCreateCommand`. CI запускайте в тому самому образі.\n'
                   '          ',
            'check': '\n'
                     '          ```bash\n'
                     '          $ devcontainer up --workspace-folder .\n'
                     '          $ devcontainer exec --workspace-folder . make verify\n'
                     '          ```\n'
                     '          Результат збігається з локальним і з CI [[devc_cli]].\n'
                     '          ',
            'role': 'Platform'},
 's1-flaky': {'title': 'Приберіть тести, які то падають, то проходять',
              'how': '\n'
                     '          ```bash\n'
                     '          $ for i in $(seq 1 20); do make test >/dev/null 2>&1 || echo "fail on run $i"; done\n'
                     '          ```\n'
                     '          Кожен нестабільний тест: issue з власником і карантин (окремий тег, поза `make verify`), строк на виправлення один спринт.\n'
                     '          ',
              'check': '20 прогонів поспіль без жодного `fail`. Список карантину порожній або в кожного тесту є власник і дата.',
              'role': 'Dev'},
 's1-learn': {'title': 'Кожну помилку агента закривайте правкою обвʼязки',
              'how': '\n'
                     '          Заведіть мітку `agent-miss`. У PR три рядки: що зробив агент, якого контексту йому бракувало, чим закрили. Порядок вибору: '
                     'тест або правило лінтера, потім хук, і тільки потім рядок в `AGENTS.md`.\n'
                     '          ',
              'check': '\n'
                       '          ```bash\n'
                       '          $ gh pr list --state merged --label agent-miss --search "merged:>=2026-12-01" --json number | jq length\n'
                       '          ```\n'
                       '          Щотижня число більше нуля, і та сама помилка в наступних PR не повторюється.\n'
                       '          ',
              'role': 'Dev'},
 's2-worktree': {'title': 'Запускайте кожного агента у своєму worktree',
                 'how': '\n'
                        '          ```bash git: вручну [[git_wt]]\n'
                        '          $ git worktree add ../app-feat-auth -b feat/auth     # нова тека і нова гілка від HEAD\n'
                        '          $ git worktree list\n'
                        '          $ git worktree remove ../app-feat-auth               # тільки чистий worktree; інакше --force\n'
                        '          $ git worktree prune                                 # прибрати записи про теки, видалені вручну\n'
                        '          ```\n'
                        '          | Інструмент | Вбудована підтримка | Де лежать теки |\n'
                        '          |---|---|---|\n'
                        '          | Claude Code | `claude --worktree feat-auth` або `-w`; `claude -w "#1234"` бере гілку з PR; субагентам `isolation: '
                        'worktree` у frontmatter [[cc_wt]] | `.claude/worktrees/<name>/`, гілка `worktree-<name>` |\n'
                        '          | Codex | CLI: `codex --worktree`, `codex exec --worktree "..."`, `/worktree`; у застосунку режим Worktree під полем вводу '
                        '[[cx_wt, cx_cmds]] | `$CODEX_HOME/worktrees`, detached HEAD |\n'
                        '          | Cursor | CLI: `agent --worktree [name]`; в IDE команди `/worktree`, `/best-of-n`, `/apply-worktree`, `/delete-worktree` '
                        '[[cu_wt, cu_cli]] | `~/.cursor/worktrees/<repo>/<name>` |\n'
                        '\n'
                        '          Додайте `.claude/worktrees/` у `.gitignore` [[cc_wt]].\n'
                        '          ',
                 'check': '\n'
                          '          ```bash\n'
                          '          $ git worktree list\n'
                          '          /repo/app                               1a2b3c4 [main]\n'
                          '          /repo/app/.claude/worktrees/feat-auth   5d6e7f8 [worktree-feat-auth]\n'
                          '          ```\n'
                          '          Кожен активний агент має свій рядок і свою гілку. `git status` у головній теці чистий.\n'
                          '          ',
                 'role': 'Dev'},
 's2-wt-env': {'title': 'Розведіть `.env`, залежності, порти й базу між копіями',
               'how': '\n'
                      '          Нова тека не містить нічого, що в `.gitignore`: ні `.env`, ні `node_modules`.\n'
                      '\n'
                      '          ```text .worktreeinclude: корінь репозиторію, читають Claude Code і застосунок Codex [[cc_wt, cx_wt]]\n'
                      '          .env\n'
                      '          .env.local\n'
                      '          ```\n'
                      '          ```json .cursor/worktrees.json [[cu_wt]]\n'
                      '          {\n'
                      '            "setup-worktree": [\n'
                      '              "npm ci",\n'
                      '              "cp $ROOT_WORKTREE_PATH/.env .env"\n'
                      '            ]\n'
                      '          }\n'
                      '          ```\n'
                      '          - Залежності ставте в кожній копії окремо (`npm ci`, `pnpm install`, `uv sync`). Cursor прямо не радить робити symlink на '
                      '`node_modules` головної теки [[cu_wt]].\n'
                      '          - Порти: читайте порт із середовища, наприклад `PORT=${PORT:-3000}`, і задавайте кожній копії свій. Два dev-сервери на `3000` '
                      'не піднімуться.\n'
                      '          - База і сервіси: Compose бере назву проєкту з назви теки, тому в кожному worktree свій набір контейнерів і томів. Явно: '
                      '`docker compose -p feat-auth up -d` [[compose_name]]. Опубліковані порти хоста при цьому все одно конфліктують: винесіть їх у змінні.\n'
                      '          - Скрипт, який робить усе це однією командою: [Шаблони](templates.html#tpl-worktree).\n'
                      '          ',
               'check': 'Дві копії одночасно піднімають застосунок і проганяють `make verify`. Міграція в одній копії не міняє схему в іншій.',
               'role': 'Dev, Platform'},
 's2-wt-clean': {'title': 'Домовтесь, хто і коли прибирає',
                 'how': '\n'
                        '          - Claude Code при виході сам видаляє чистий worktree безіменної сесії, а про worktree зі змінами питає. Після запусків з '
                        '`-p` прибирання немає, видаляйте самі [[cc_wt]].\n'
                        '          - Codex тримає 15 останніх керованих worktree, Cursor до 25 на машину (`cursor.worktreeMaxCount`). Cursor може видалити й '
                        'worktree, створений руками через `git worktree add` у його теці [[cx_wt, cu_wt]].\n'
                        '          - Локальні хвости після merge: `git worktree prune && git branch --merged main | grep worktree- | xargs git branch -d`.\n'
                        '          ',
                 'check': '`git worktree list` у пʼятницю показує тільки ті теки, де є незлита робота.',
                 'role': 'Dev'},
 's2-wt-limits': {'title': 'Врахуйте обмеження',
                  'how': '\n'
                         '          - Одну гілку можна відкрити тільки в одному worktree: `git worktree add` на вже відкриту гілку відмовить [[git_wt]].\n'
                         '          - Підтримка submodules неповна, git не радить кілька checkout для superproject [[git_wt]].\n'
                         '          - Ізоляція Claude Code блокує редагування і git-команди поза своїм worktree, але не відстежує, куди пише довільна '
                         'shell-команда: `cp` у головну теку пройде [[cc_wt]].\n'
                         '          - Кілька сесій одночасно кратно збільшують витрату токенів [[cc_agents]]. Ліміт на людину з кроку 0 має це витримати.\n'
                         '          ',
                  'check': '',
                  'role': 'Tech lead'},
 's2-task': {'title': 'Ріжте задачу до агента: одна підзадача, один PR',
             'how': '\n'
                    '          Людина вирішує, як розбити; агент допомагає з розвідкою. Підзадача має: мету одним реченням, список файлів або тек, критерії '
                    'приймання, вставлені текстом, і команду перевірки. [Шаблон задачі](templates.html#tpl-task). Орієнтир розміру: 5-20 файлів. DORA окремо '
                    'відзначає, що малі порції з AI працюють краще [[dora_cap]].\n'
                    '          ',
             'check': 'Агент закриває підзадачу без уточнювальних питань і без переходів за посиланнями в трекер.',
             'role': 'Tech lead'},
 's2-contracts': {'title': 'Зливайте контракти першим PR',
                  'how': '\n'
                         '          Спершу окремий PR з `openapi.yaml` і міграціями, після нього паралельні вертикальні зрізи. Зафіксуйте власників:\n'
                         '\n'
                         '          ```codeowners .github/CODEOWNERS\n'
                         '          /api/openapi.yaml   @org/api-owners\n'
                         '          /db/migrations/     @org/data-owners\n'
                         '          ```\n'
                         '          ',
                  'check': 'У паралельних PR diff не чіпає `openapi.yaml` і `migrations/`. Якщо чіпає, GitHub вимагає approve власника.',
                  'role': 'Tech lead'},
 's2-prsize': {'title': 'Ловіть завеликий PR автоматично',
               'how': '\n'
                      '          ```yaml .github/workflows/ci.yml: job pr-size, зібрано з документованих полів `gh pr view --json` [[gh_cli_prview]]\n'
                      '          pr-size:\n'
                      '            runs-on: ubuntu-latest\n'
                      '            permissions:\n'
                      '              pull-requests: read\n'
                      '            steps:\n'
                      '              - name: PR size gate\n'
                      '                env:\n'
                      '                  GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n'
                      '                  PR: ${{ github.event.pull_request.number }}\n'
                      '                run: |\n'
                      '                  changed=$(gh pr view "$PR" --repo "$GITHUB_REPOSITORY" \\\n'
                      "                    --json additions,deletions --jq '.additions + .deletions')\n"
                      '                  if [ "$changed" -gt 400 ]; then\n'
                      '                    echo "PR змінює $changed рядків, ліміт 400. Розбийте на частини."\n'
                      '                    exit 1\n'
                      '                  fi\n'
                      '          ```\n'
                      '          Поріг підберіть за baseline: медіана вашого PR плюс запас. Згенеровані файли й lock-файли винесіть з підрахунку. Готовий '
                      'варіант з правилами в коді: Danger JS, поля `danger.github.pr.additions` і `deletions` [[danger]].\n'
                      '          ',
               'check': 'Тестовий PR на 500+ рядків отримує червоний чек `pr-size` і не зливається.',
               'role': 'Platform'},
 's2-ci': {'title': 'Поставте CI на кожен PR з тими самими перевірками, що локально',
           'how': '\n'
                  '          Чотири окремі jobs, щоб кожен був окремим required check: `lint`, `test`, `build`, `secret-scan`. Зверху workflow `permissions: '
                  'contents: read` [[gh_wfsyntax]]. Повний файл: [Шаблони](templates.html#tpl-ci).\n'
                  '          ',
           'check': '`gh pr checks <N> --required` показує всі чотири назви [[gh_cli_checks]].',
           'role': 'Platform'},
 's2-ruleset': {'title': 'Закрийте `main` ruleset-ом без винятків для ботів',
                'how': '\n'
                       '          Settings → Rules → Rulesets → New branch ruleset, або через API:\n'
                       '\n'
                       '          ```bash ruleset.sh: тіло зібрано з параметрів REST API [[gh_rules_api]]\n'
                       "          $ gh api --method POST /repos/OWNER/REPO/rulesets --input - <<'JSON'\n"
                       '          {\n'
                       '            "name": "main",\n'
                       '            "target": "branch",\n'
                       '            "enforcement": "active",\n'
                       '            "bypass_actors": [],\n'
                       '            "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },\n'
                       '            "rules": [\n'
                       '              { "type": "deletion" },\n'
                       '              { "type": "non_fast_forward" },\n'
                       '              { "type": "pull_request",\n'
                       '                "parameters": {\n'
                       '                  "required_approving_review_count": 1,\n'
                       '                  "dismiss_stale_reviews_on_push": true,\n'
                       '                  "require_code_owner_review": true,\n'
                       '                  "require_last_push_approval": true,\n'
                       '                  "required_review_thread_resolution": true\n'
                       '                } },\n'
                       '              { "type": "required_status_checks",\n'
                       '                "parameters": {\n'
                       '                  "strict_required_status_checks_policy": true,\n'
                       '                  "required_status_checks": [\n'
                       '                    { "context": "lint" }, { "context": "test" }, { "context": "build" },\n'
                       '                    { "context": "secret-scan" }, { "context": "pr-size" }\n'
                       '                  ]\n'
                       '                } }\n'
                       '            ]\n'
                       '          }\n'
                       '          JSON\n'
                       '          ```\n'
                       '          - `require_last_push_approval`: останній push має схвалити хтось інший, ніж той, хто пушив [[gh_rules_api]].\n'
                       '          - Rulesets у приватних репозиторіях доступні з плану GitHub Team [[gh_rules]].\n'
                       '          - Правило «Require an additional approval for unattributed Copilot pull requests» увімкнене за замовчуванням. Лишіть його '
                       'ввімкненим [[gh_rules]].\n'
                       '          - Спершу поставте `"enforcement": "evaluate"` і подивіться тиждень, що б заблокувалось.\n'
                       '          ',
                'check': '\n'
                         '          ```bash\n'
                         '          $ git push origin HEAD:main                          # відхилено\n'
                         "          $ gh api /repos/OWNER/REPO/rulesets --jq '.[].name'  # main\n"
                         '          ```\n'
                         '          PR з червоним `test` не має активної кнопки merge навіть у адміна.\n'
                         '          ',
                'role': 'Platform'},
 's2-codeowners': {'title': 'Захистіть CODEOWNERS-ом самі перевірки',
                   'how': '\n'
                          '          ```codeowners .github/CODEOWNERS: останній збіг має пріоритет [[gh_owners, gh_secure]]\n'
                          '          *                        @org/dev-team\n'
                          '          /.github/                @org/platform\n'
                          '          /.github/CODEOWNERS      @org/platform\n'
                          '          /Makefile                @org/platform\n'
                          '          /eslint.config.*         @org/platform\n'
                          '          /vitest.config.*         @org/platform\n'
                          '          /stryker.config.*        @org/platform\n'
                          '          /.pre-commit-config.yaml @org/platform\n'
                          '          ```\n'
                          '          Агент, якому заважає червоний тест, може послабити конфіг. Ці рядки змушують показати таку зміну людині з Platform.\n'
                          '          ',
                   'check': 'PR, який міняє `.github/workflows/ci.yml` або конфіг лінтера, не зливається без approve `@org/platform`.',
                   'role': 'Platform'},
 's2-prtemplate': {'title': 'Додайте PR-шаблон з полями для агента',
                   'how': 'Файл `.github/pull_request_template.md` [[gh_prtpl]]: задача, що змінено, як перевірено (вивід `make verify`), що свідомо не '
                          'зроблено, чи писав агент. [Шаблон](templates.html#tpl-pr).',
                   'check': '`gh pr create --draft --fill` відкриває PR із заповненими секціями. PR без секції «Як перевірено» ревʼюер повертає без читання.',
                   'role': 'Tech lead'},
 's2-nobot-merge': {'title': 'Заберіть у автоматики право схвалювати і зливати',
                    'how': '\n'
                           '          - Organization → Settings → Actions → General → Workflow permissions: «Read repository contents and packages '
                           'permissions», прапорець «Allow GitHub Actions to create and approve pull requests» знятий [[gh_actions_set]].\n'
                           '          - Repository → Settings → General → Pull Requests: «Allow auto-merge» вимкнено, доки перевіркам не довіряє вся команда '
                           '[[gh_automerge]].\n'
                           '          - Copilot cloud agent сам не може позначити PR як ready, схвалити чи злити, а approve від автора задачі GitHub у '
                           'required approvals не рахує [[gh_risks]].\n'
                           '          ',
                    'check': "В історії `main` за тиждень немає merge від бот-акаунта: `gh pr list --state merged --json mergedBy --jq '.[].mergedBy.login' | "
                             'sort | uniq -c`.',
                    'role': 'Platform'},
 's2-aireview': {'title': 'Підключіть один AI-ревʼюер як тріаж, без права блокувати',
                 'how': '\n'
                        '          | Інструмент | Як увімкнути | Що лишає в PR | Чому не блокує merge |\n'
                        '          |---|---|---|---|\n'
                        '          | Copilot code review | ruleset → Automatically request Copilot code review; вручну `gh pr create --reviewer @copilot` '
                        '[[gh_cr_cfg, gh_cr_use]] | ревʼю типу Comment | approve від Copilot вимкнено за замовчуванням, так і лишіть [[gh_cr_use]] |\n'
                        '          | Claude Code Review | Organization settings → Claude Ship → Review, плюс GitHub App; плани Team і Enterprise [[cc_review]] '
                        '| inline-коментарі та check run `Claude Code Review` | чек завершується як neutral і ніколи як failure [[cc_review]] |\n'
                        '          | Claude Code Action | workflow з `anthropics/claude-code-action@v1` і плагіном `code-review` [[cc_gha]] | inline-коментарі '
                        'з прапорцем `--comment` | job не входить у required checks |\n'
                        '          | Codex | Codex settings → Code review → Automatic review; вручну `@codex review` [[cx_github]] | ревʼю з проблемами рівня '
                        'P0 і P1 | чека, який блокує merge, документація не описує |\n'
                        '          | Cursor Bugbot | дашборд Cursor, вмикається на репозиторій; вручну `cursor review` [[cu_bugbot]] | коментарі та чек '
                        '`Cursor Bugbot` | на знахідках чек neutral [[cu_bugbot]] |\n'
                        '          | CodeRabbit | GitHub App + `.coderabbit.yaml` [[cr_cfg]] | коментарі та чек `CodeRabbit` | '
                        '`reviews.auto_approvals.enabled: false` (значення за замовчуванням) [[cr_approvals]] |\n'
                        '\n'
                        '          Чеки AI-ревʼюерів не додавайте в required як гейт на знахідки: у більшості з них знахідка не робить чек червоним. Власні '
                        'правила ревʼю кладіть у `AGENTS.md`: його читають Copilot code review, Codex і CodeRabbit [[gh_instr, cx_agents, cr_guides]].\n'
                        '          ',
                 'check': 'На тестовому PR з навмисним багом ревʼюер лишає коментар, а merge лишається доступним після approve людини і зелених required '
                          'checks.',
                 'role': 'Tech lead, Platform'},
 's2-rounds': {'title': 'Обмежте AI-ревʼю двома колами',
               'how': '\n'
                      '          - Copilot: у правилі ruleset не ставте «Review new pushes», тоді ревʼю одне на PR [[gh_cr_cfg]]. Claude Code Review: режим '
                      '«Once after PR creation» [[cc_review]].\n'
                      '          - Правило в `AGENTS.md`: «Після другого кола зауважень AI-ревʼю не виправляй далі. Постав мітку `needs-human` і зупинись».\n'
                      '          - Рішення фіксуйте в тредах: resolve з коментарем «прийнято» або «відхилено, бо ...». Параметр '
                      '`required_review_thread_resolution` не дасть злити з відкритими тредами.\n'
                      '          - Суперечку про стиль, яка повторилась у двох PR, переносьте в правило лінтера.\n'
                      '          ',
               'check': '`gh pr list --label needs-human` порожній або короткий. У злитих PR немає невирішених тредів.',
               'role': 'Tech lead'},
 's2-human': {'title': 'Лишіть людині те, чого не бачить автоматика',
              'how': 'Впишіть у PR-шаблон чекліст ревʼюера: бізнес-логіка відповідає задачі, контракти між сервісами не зламані, граничні випадки покриті '
                     'тестами, зміна відкочується. Стиль, форматування і типи ревʼюер не коментує: це робота `lint` і `typecheck`.',
              'check': 'Вибірка з 10 злитих PR: коментарі людей стосуються логіки й контрактів, зауважень про форматування немає.',
              'role': 'Dev'},
 's3-runtime': {'title': 'Виберіть, де виконується фоновий агент',
                'how': '\n'
                       '          | Інструмент | Тригер | Де працює | Мережа за замовчуванням | Хто відкриває і зливає PR |\n'
                       '          |---|---|---|---|---|\n'
                       '          | Copilot cloud agent | issue → Assignees → Copilot; `@copilot` у PR; `gh agent-task create` (preview) [[gh_agent_use, '
                       'gh_agent_cli]] | хмарна пісочниця GitHub або job GitHub Actions [[gh_sandbox]] | firewall з рекомендованим allowlist [[gh_fw]] | draft '
                       'PR у гілці `copilot/`; ready і merge тільки людина [[gh_risks]] |\n'
                       '          | Claude Code Action | `@claude` у issue чи PR, або `prompt` на будь-яку подію, зокрема `schedule` [[cc_gha]] | ваш раннер '
                       'GitHub Actions | як у раннера: обмежуєте самі | пуш і PR через GitHub App Claude (для цього job-у потрібен `id-token: write`) або ваш '
                       '`github_token`; merge за людиною [[cc_gha, cl_action]] |\n'
                       '          | Claude Code cloud sessions | `claude --cloud "..."`, claude.ai/code, розклад через `/schedule` [[cc_web, cc_routines]] | '
                       'VM під керуванням Anthropic | рівень Limited: реєстри пакетів і ваш список доменів [[cc_cloudenv]] | PR від імені користувача |\n'
                       '          | Codex Cloud | Work in → Cloud, `codex cloud exec --env <ID>`, issue в Linear [[cx_cloud, cx_cmds]] | VM OpenAI | '
                       'налаштовується на середовище: package managers і Additional allowed domains [[cx_cloud]] | PR відкриває людина після перегляду diff |\n'
                       '          | Cursor cloud agents | `@cursor` у PR, issue чи Slack, API, Automations [[cu_cloud]] | окрема VM на агента | відкрита; '
                       'режими Default + allowlist і Allowlist only [[cu_cloudnet]] | PR від агента, merge за людиною |\n'
                       '\n'
                       '          Для першого запуску беріть той інструмент, який команда вже використовує локально: правила в `AGENTS.md` у нього вже є.\n'
                       '          ',
                'check': 'На тестовому issue агент доходить до draft PR. У логах запуску видно, з якого образу і з якими мережевими правилами він працював.',
                'role': 'Platform'},
 's3-trigger': {'title': 'Налаштуйте один тригер і вузький клас задач',
                'how': '\n'
                       '          Починайте з задач із детермінованою перевіркою: оновлення залежності, flaky-тест, міграція API за шаблоном.\n'
                       '\n'
                       '          ```yaml .github/workflows/claude.yml: приклад з документації, реакція на @claude [[cc_gha]]\n'
                       '          name: Claude Code\n'
                       '          on:\n'
                       '            issue_comment:\n'
                       '              types: [created]\n'
                       '            pull_request_review_comment:\n'
                       '              types: [created]\n'
                       '          jobs:\n'
                       '            claude:\n'
                       "              if: contains(github.event.comment.body, '@claude')\n"
                       '              runs-on: ubuntu-latest\n'
                       '              permissions:\n'
                       '                contents: write\n'
                       '                pull-requests: write\n'
                       '                issues: write\n'
                       '                id-token: write\n'
                       '                actions: read\n'
                       '              steps:\n'
                       '                - uses: actions/checkout@v6\n'
                       '                  with:\n'
                       '                    fetch-depth: 1\n'
                       '                - uses: anthropics/claude-code-action@v1\n'
                       '                  with:\n'
                       '                    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}\n'
                       '          ```\n'
                       '          Запускати може тільки користувач із write-доступом; ботів action відхиляє, якщо їх немає в `allowed_bots` [[cl_action]]. '
                       'Ліміт кроків: `claude_args: "--max-turns 30"` [[cc_gha]]. Copilot: достатньо призначити issue на Copilot, середовище готує '
                       '`.github/workflows/copilot-setup-steps.yml` з job-ом `copilot-setup-steps` [[gh_setup]].\n'
                       '          ',
                'check': 'Коментар `@claude` від користувача без write-доступу не запускає job. Від учасника команди запускає, і в PR є посилання на run.',
                'role': 'Platform, Tech lead'},
 's3-token': {'title': 'Дайте токену job-а мінімум прав',
              'how': '\n'
                     '          - За замовчуванням для організації: Settings → Actions → General → Workflow permissions → «Read repository contents and '
                     'packages permissions» [[gh_actions_set]].\n'
                     '          - У кожному workflow зверху `permissions: contents: read`, ширші права тільки на рівні job-а, якому вони потрібні. Не вказані '
                     'права стають `none` [[gh_wfsyntax]].\n'
                     '          - Не запускайте агента з тригера `pull_request_target` на коді з форка: job отримує секрети і може мати write-доступ '
                     '[[gh_secure, gh_prt]].\n'
                     '          - Увімкніть політику «Require actions to be pinned to a full-length commit SHA» [[gh_actions_set]].\n'
                     '          - Ключ моделі кладіть у secrets окремого environment. Job, який пушить код, і job, який має ключ моделі, можна розділити: '
                     'Codex у своїй документації віддає diff як файл збірки, а PR відкриває інший job без ключа [[cx_exec]].\n'
                     '          ',
              'check': "`grep -L '^permissions:' .github/workflows/*.yml` нічого не виводить. У логах job-а в секції «GITHUB_TOKEN Permissions» тільки "
                       'очікувані рядки.',
              'role': 'Platform, Security'},
 's3-runner': {'title': 'Запускайте кожну задачу в одноразовому середовищі',
               'how': '\n'
                      '          - GitHub-hosted runner це нова VM на кожен job [[gh_hosted]].\n'
                      '          - Self-hosted: `./config.sh --url https://github.com/<org> --token <token> --ephemeral` або Actions Runner Controller. GitHub '
                      'не радить autoscaling з постійними раннерами [[gh_runners]].\n'
                      '          - Copilot cloud agent на self-hosted раннерах: тільки одноразові, і вбудований firewall там доведеться вимкнути, тож мережу '
                      'обмежуйте самі [[gh_setup]].\n'
                      '          ',
               'check': 'Два запуски поспіль не бачать файлів один одного: у другому `ls /tmp` і `docker ps -a` порожні.',
               'role': 'Platform'},
 's3-egress': {'title': 'Обмежте мережу пісочниці назовні',
               'how': '\n'
                      '          - Copilot: Settings → Copilot → Internet access: «Enable firewall» увімкнено, свої домени в custom allowlist. Firewall '
                      'покриває процеси, які агент запускає через Bash, і не покриває сторонні MCP-сервери та setup steps [[gh_fw]].\n'
                      '          - Claude Code cloud: рівень None, Limited або Full на середовище. Лишайте Limited і додавайте домени [[cc_cloudenv]].\n'
                      '          - Cursor: перемкніть з «Allow all network access» на «Default + allowlist» або «Allowlist only» [[cu_cloudnet]].\n'
                      '          - Свій раннер: `step-security/harden-runner` з `egress-policy: block` і `allowed-endpoints`. Для приватних репозиторіїв '
                      'потрібен платний тариф [[harden]].\n'
                      '          ',
               'check': 'У тестовому запуску агент пробує `curl https://example.com`: запит заблоковано і це видно в логах.',
               'role': 'Security, Platform'},
 's3-limits': {'title': 'Поставте стелю на один запуск',
               'how': '\n'
                      '          ```bash запуск без інтерфейсу з лімітами [[cc_cli, cc_headless]]\n'
                      '          $ claude -p "$(cat task.md)" --max-turns 30 --max-budget-usd 5 \\\n'
                      '              --permission-mode dontAsk --allowedTools "Read,Edit,Bash(make verify),Bash(git diff *)" \\\n'
                      '              --output-format json\n'
                      '          ```\n'
                      '          - `timeout-minutes` на job. Сесія Copilot на GitHub Actions живе максимум 59 хвилин [[gh_cloud]].\n'
                      '          - Не більше двох прогонів CI на задачу: після другого червоного агент ставить мітку `needs-human` і зупиняється. Так працює '
                      'Stripe [[stripe2]].\n'
                      '          - Вимикач: `gh workflow disable claude.yml`, для Copilot політика «Copilot in the cloud» або Repository access в організації '
                      '[[gh_cloud]]. Перевірте його один раз на навчальній тривозі.\n'
                      '          ',
               'check': 'Задача, яку агент не може розвʼязати, завершується за ліміт часу з міткою `needs-human`. Витрата на запуск видна в '
                        '`claude_code.cost.usage`.',
               'role': 'Platform'},
 's3-mutation': {'title': 'Перевірте тести мутаціями на критичному модулі',
                 'how': '\n'
                        '          Мутаційний інструмент навмисно ламає код і дивиться, чи впали тести. Mutation score = виявлені мутанти / валідні × 100 '
                        '[[stryker_metrics]].\n'
                        '\n'
                        '          ```bash JS / TS: StrykerJS [[stryker, stryker_cfg]]\n'
                        '          $ npm init stryker@latest\n'
                        '          $ npx stryker run --mutate "src/billing/**/*.ts","!src/billing/**/*.spec.ts"\n'
                        '          ```\n'
                        '          ```bash Java: PIT [[pit]]\n'
                        '          $ mvn test-compile org.pitest:pitest-maven:mutationCoverage\n'
                        '          ```\n'
                        '          ```bash Python: mutmut, тільки POSIX або WSL [[mutmut]]\n'
                        '          $ pip install mutmut\n'
                        '          $ mutmut run "billing*"\n'
                        '          $ mutmut browse\n'
                        '          ```\n'
                        '          - Stryker: HTML-звіт у `reports/`, шлях задайте явно через `htmlReporter.fileName`. Поріг ставиться тільки в конфігу: '
                        '`thresholds.break` валить процес з exit 1 [[stryker_cfg]]. У PR ганяйте `--incremental` [[stryker_inc]].\n'
                        '          - PIT: звіт у `target/pit-reports`, поріг `mutationThreshold`, модуль задається через `<targetClasses>` у `pom.xml`. Для '
                        'JUnit 5 потрібен `pitest-junit5-plugin` [[pit]].\n'
                        '          - .NET: `dotnet stryker --mutate "**/Billing/*.cs" --break-at 60` [[stryker_net]].\n'
                        '          - Конфіг Stryker: [Шаблони](templates.html#tpl-stryker).\n'
                        '          ',
                 'check': 'Вписаний до старту поріг для модулів з грошима і правами доступу тримається в CI. Мутація, внесена руками в ключову умову, валить '
                          'щонайменше один тест.',
                 'role': 'Dev'},
 's3-judge': {'title': 'Додайте LLM-суддю між агентом і PR',
              'how': '\n'
                     '          Суддя отримує текст задачі і diff та відповідає на одне питання: чи зміна робить те, що просили, і нічого зайвого. У Spotify '
                     'суддя ловив агентів, які рефакторили зайве і вимикали нестабільні тести [[spotify3]].\n'
                     '\n'
                     '          - Формат відповіді бінарний: `pass` або `fail` плюс причина. Бінарні шкали стабільніші за 1-10 [[promptfoo_judge]].\n'
                     '          - Окремий суддя на кожен вимір (відповідність задачі, зміни в тестах), з можливістю відповісти «не знаю» [[anth_evals]].\n'
                     '          - `fail` повертає причину агенту на одну спробу виправити. Друга відмова: мітка `needs-human`.\n'
                     '          - У required checks суддя потрапляє тільки після того, як пройшов свої evals.\n'
                     '          ',
              'check': 'На PR, де агент видалив тест, суддя повертає `fail` з причиною. На чистому PR `pass`.',
              'role': 'Platform'},
 's3-evals': {'title': 'Зберіть evals для судді',
              'how': '\n'
                     '          1. Візьміть 30-50 реальних PR: вдалі, з розповзанням обсягу, з вимкненими тестами, спірні. Розмітьте руками `pass` / `fail` '
                     '[[promptfoo_judge]].\n'
                     '          2. Поділіть на dev (на ньому правите рубрику) і holdout (його не чіпаєте).\n'
                     '          3. Правте рубрику, доки згода з розміткою людей на dev не перевищить 90%. Якщо на holdout згода помітно нижча, рубрика '
                     'підігнана [[promptfoo_judge]].\n'
                     '          4. Зафіксуйте версію моделі судді. Holdout ганяйте в CI щотижня [[promptfoo_judge]].\n'
                     '\n'
                     '          ```bash\n'
                     '          $ npx promptfoo@latest eval -c eval/promptfooconfig.yaml --no-cache -o results.json\n'
                     '          ```\n'
                     '          Рубрика і формат розміченого прикладу: [Шаблони](templates.html#tpl-judge). OpenAI й Anthropic радять те саме: спершу згода з '
                     'розміткою людей, потім масштаб [[oa_evals, anth_evals]].\n'
                     '          ',
              'check': 'У репозиторії лежить `eval/` з розміченим набором. Останній прогін holdout у CI має згоду не нижчу за вписаний поріг.',
              'role': 'Platform, Dev'},
 's3-red': {'title': 'Кожну перевірку хоча б раз побачте червоною',
            'how': '\n'
                   '          Один тестовий PR на кожен required check, з навмисним порушенням:\n'
                   '\n'
                   '          | Чек | Що зламати |\n'
                   '          |---|---|\n'
                   '          | `lint` | невикористаний імпорт |\n'
                   '          | `test` | інвертована умова в бізнес-правилі |\n'
                   '          | `build` | помилка типів |\n'
                   '          | `secret-scan` | тестовий токен у форматі, який знає сканер |\n'
                   '          | `pr-size` | 500 рядків згенерованого тексту |\n'
                   '          | суддя | видалений тест без згадки в описі |\n'
                   '          ',
            'check': 'На кожен рядок таблиці є посилання на PR з червоним чеком. PR закриті без merge.',
            'role': 'Platform'},
 's3-ciguard': {'title': 'Поставте тривогу на зміни в самих перевірках',
                'how': '\n'
                       '          CODEOWNERS з кроку 2 уже покриває `.github/` і конфіги. Додайте перевірку, що тестів не стало менше:\n'
                       '\n'
                       '          ```yaml .github/workflows/ci.yml: фрагмент job-а test, зібрано з команд git\n'
                       '          - name: Test files must not disappear\n'
                       '            run: |\n'
                       '              git fetch --depth=1 origin main\n'
                       "              base=$(git ls-tree -r --name-only origin/main | grep -c '\\.test\\.ts$' || true)\n"
                       "              now=$(git ls-files | grep -c '\\.test\\.ts$' || true)\n"
                       '              echo "test files: $now (main: $base)"\n'
                       '              [ "$now" -ge "$base" ] || { echo "Файлів з тестами стало менше. Потрібен approve @org/platform."; exit 1; }\n'
                       '          ```\n'
                       '          Те саме зробіть для порогу покриття: число лежить у конфігу під CODEOWNERS, і знизити його без Platform не можна.\n'
                       '          ',
                'check': 'PR, який видаляє файл з тестами, отримує червоний `test` і запит ревʼю від `@org/platform`.',
                'role': 'Platform, Security'},
 's3-noself': {'title': 'Автор задачі не схвалює результат свого агента',
               'how': '\n'
                      '          - Copilot: approve того, хто поставив задачу, не зараховується в required approvals [[gh_risks]].\n'
                      '          - Інші інструменти: PR відкривається від імені користувача, тому працює звичайна заборона схвалювати власний PR плюс '
                      '`require_last_push_approval` у ruleset.\n'
                      '          - Ramp і Stripe роблять так само: PR від токена користувача, ревʼю іншого інженера [[ramp_eng, stripe2]].\n'
                      '          ',
               'check': 'У 10 останніх агентських PR approver не збігається з тим, хто поставив задачу.',
               'role': 'Tech lead'},
 's3-prod': {'title': 'Стежте за продом, зелений CI нічого не гарантує',
             'how': '\n'
                    '          У Spotify автоматичне оновлення залежностей пройшло всі перевірки і впало в проді [[spotify_q]]. Тому: поступове розгортання, '
                    'алерти на SLO, записана команда відкату і хто її виконує. Деталі в workflow [Реліз](workflows.html#wf-release).\n'
                    '          ',
             'check': 'Навчальний відкат у staging займає менше часу, ніж записано в цілі відновлення.',
             'role': 'Platform'}}
