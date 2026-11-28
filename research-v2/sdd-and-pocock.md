# SDD і скіли Matt Pocock: звірка для workflows.html (2026-11-28)

Джерела: клони репозиторіїв, читано README і SKILL.md.
- github.com/genkovich/sdd, коміт b7e1e6e (2026-10-15)
- github.com/mattpocock/skills, коміт bbadaa6 (2026-11-27)

## SDD (README, skills/*/SKILL.md)
- Встановлення Claude Code: `/plugin marketplace add genkovich/sdd`, `/plugin install sdd@sdd`. Codex і Cursor: `install.sh`, команди `$sdd-specify` / `sdd-specify`.
- Backbone: specify, clarify, ux-flows (UI), design, sequences, data-model, api, screens (UI), tasks, plan-tests, implement; далі review, ship. Утиліти: interview, survey (раз на репо), roadmap, config, classify-size, glossary, decide-adr, fix.
- Файли в `docs/features/<slug>/`: spec.md, sad.md, adr/*, data-model.md, migrations/* (staged), contracts/openapi.yaml, tasks/*, tasks.json, test-plan.md (тільки M+, для XS/S план тестів у spec.md), _review/review-<date>.md.
- Гейти між етапами: hard-refuse без вхідного файла (design без spec.md, implement без tasks.json; tasks без spec.md, sad.md або Accepted ADR).
- Кожен етап закінчується handoff-блоком (What I did / Review / Run next) і порадою `/clear`.
- implement: цикл SELECT, RED, GREEN, REFACTOR, GATE, COMMIT; один коміт на задачу з трейлерами `SDD-Task`, `SDD-AC`. Окремого коміту з червоним тестом немає.
- review: чистий контекст, вердикт PASS / CHANGES REQUESTED у `_review/review-<date>.md`.
- ship: перевіряє запуск, changelog, готує тіло PR і пропонує команду (`gh pr create` / `glab mr create`); не зливає.
- fix: відтворення, RED-тест, мінімальний фікс через той самий гейт, правка spec.

## Matt Pocock skills (README, skills/engineering/README.md)
- Встановлення Claude Code: `claude plugin install mattpocock-skills@claude-plugins-official`, далі `/setup-matt-pocock-skills`.
- Ланцюжок: `/grill-with-docs` (інтервʼю + GLOSSARY.md + ADR), `/to-spec` (публікує spec у трекер задач, без інтервʼю), `/to-tickets` (тікети із залежностями, трекер або локальні файли), `/implement` або `/implement-spec` (ведуть `/tdd`, закривають `/code-review`), `/code-review`, `/pr` (форма тіла PR).
- Скілів з назвами PRD або issues у репозиторії немає; окремої фази дизайну теж.
