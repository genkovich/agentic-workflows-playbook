import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1, (t.count(a), a[:70])
    t=t.replace(a,b)

rep("- Every quote below was extracted with `grep`/`sed` from raw Markdown fetched by `curl` on 2026-11-28 (no model summarisation). Raw copies: `research-v2/raw/openai/`.",
"- Every quote below was extracted with `grep`/`sed` from files fetched by `curl` on 2026-11-28 (no model summarisation). `learn.chatgpt.com` and `developers.openai.com/api/docs` quotes come from the pages' raw Markdown twins (`<url>.md`); `openai.com`, `chatgpt.com` and `help.openai.com` quotes come from the HTML with tags stripped by a local script, so whitespace and table layout there are not original. Raw copies: `research-v2/raw/openai/`.")

rep("- Verbatim check: 478 fenced lines were machine-compared against the raw files; 418 match character-for-character. The other 60 are deliberate re-layouts, where cell text is verbatim but the layout is mine: (a) `key: \"...\", type: \"...\", \"...\"` rows condensed from the docs' option tables, (b) the plan matrices in 9.1 and the usage-limit table rows in 9.2 (source tables flattened), (c) the assembled example in 3.5 (my inline comments), (d) two `action.yml` descriptions prefixed with the input name, (e) one line where a Markdown link target was dropped.",
"- Verbatim check and its limits: fenced lines of 30+ characters (478 at the time of the check, before the last additions) were machine-compared, after whitespace normalisation, against the whole set of fetched files, not against the single cited URL; shorter lines were not checked. 418 were found as-is. The other 60 are deliberate re-layouts, where cell text is from the source but the layout is mine: (a) `key: \"...\", type: \"...\", \"...\"` rows condensed from the docs' option tables, (b) the plan matrices in 9.1 and the usage-limit table rows in 9.2 (source tables flattened), (c) the assembled example in 3.5 (my inline comments), (d) two `action.yml` descriptions prefixed with the input name, (e) two lines with Markdown link targets dropped (the `/worktree` table row and the Codex Cloud (Legacy) bullet). URL attribution per quote was done by hand.")

# action ref
rep("inputs cross-checked against https://raw.githubusercontent.com/openai/codex-action/main/action.yml (repo https://github.com/openai/codex-action ; latest tag seen via GitHub API: `v1.14`).",
"inputs cross-checked against `action.yml` at the ref the docs use: https://raw.githubusercontent.com/openai/codex-action/v1/action.yml (byte-identical to `main` and to tag `v1.14` at fetch time; repo https://github.com/openai/codex-action ; latest tag seen via GitHub API: `v1.14`).")

# 9.1 glosses
rep("- \"Analytics dashboard\" for Business: Source A **Yes** (workspace analytics); Source B **unavailable** (Codex analytics dashboard). Help Center: \"Codex Enterprise Analytics is available to Enterprise workspaces with Codex enabled.\"",
"- \"Analytics dashboard\" for Business: Source A **Yes**; Source B **unavailable**. Neither source says which dashboard its row means. My reading (not stated by either page): A is about ChatGPT workspace analytics, B about the Codex analytics dashboard. Supporting quotes: https://openai.com/business-data/ lists for Business \"Basic analytics to track model and capability usage across your workspace\" and for Enterprise/Edu \"User analytics for real-time visibility into adoption, engagement, and usage trends\"; Help Center: \"Codex Enterprise Analytics is available to Enterprise workspaces with Codex enabled.\"")

# 9.2 RBAC
rep("- **RBAC / custom roles / groups**: Enterprise, Edu (C; A). Business: built-in \"Admin roles\" only (A).",
"- **RBAC / custom roles / groups**: Enterprise, Edu (C; A). \"RBAC is available for ChatGPT Enterprise, Edu, Healthcare, and Teachers in all supported countries. Configure RBAC on the web through Workspace settings > Permissions & roles in ChatGPT, or the supported role and permission controls in Admin console .\" (https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt). Business has built-in roles only: \"Roles to define three types of users: Member, Admin, and Owner\" (https://openai.com/business-data/ , \"ChatGPT Business & ChatGPT for Teachers features\"); Enterprise/Edu: \"Role-based access controls to create and assign custom roles by group, and set permissions for ChatGPT Work, Codex, connected tools, workspace agents, and more\" (same page).")

rep("- **Audit logs / Compliance API**: Enterprise & Edu only (A, B). Help article title: \"OpenAI Compliance Platform for Enterprise and Edu customers\" https://help.openai.com/en/articles/9261474 .",
"- **Audit logs / Compliance API**: Enterprise & Edu only (A, B). \"The Compliance Platform is available to ChatGPT Enterprise and Edu workspaces.\" (https://help.openai.com/en/articles/9261474-openai-compliance-platform-for-enterprise-and-edu-customers). Same article, Codex-specific: \"Changes made through the Codex Policies & Configurations interface are recorded in workspace audit logs. Authorized admins can review this history in Admin Console or retrieve the logs through the Compliance API.\" and \"The Compliance Logs Platform retains data for 30 days.\"")

rep("**Inconsistency:** the Business FAQ on the same enterprise-privacy page says \"Your workspace admins can control how long your data is retained.\" Treat Business retention controls as UNCONFIRMED.",
"**Inconsistency:** the Business FAQ on the same enterprise-privacy page says \"Your workspace admins can control how long your data is retained.\" https://openai.com/business-data/ does not settle it: \"We offer data retention controls for qualifying organizations to help you stay compliant.\" / \"Qualifying organizations are able to configure how long OpenAI retains business data, including opting for our zero data retention policy in the API platform.\" Treat Business retention controls as UNCONFIRMED.")

rep("Workspace-level cap for Business = the **Monthly recharge limit** on automatic reload (a hard workspace usage cap beyond that: UNCONFIRMED).",
"The article also mentions \"workspace spend limits\" (\"Workspace Owners should review paid seat assignments, available credits, automatic recharge, alerts, and workspace spend limits together.\") but describes no workspace-wide usage cap setting; the only workspace-level number it defines is the automatic-reload **Monthly recharge limit** (\"The Monthly recharge limit caps automatic purchases. A seat or member usage limit controls that member’s credit usage.\"). A hard workspace-wide usage cap for Business: UNCONFIRMED. For Enterprise/Edu, https://openai.com/business-data/ lists \"Centralized spend controls to manage Codex and ChatGPT Work usage with workspace defaults, group limits, individual overrides, and review of additional credit requests\".")

rep("Plan names today: **ChatGPT Business** (seat types **Standard** and **Premium**; \"Business Premium\"), **ChatGPT Enterprise**, **ChatGPT Edu**, plus Healthcare / Teachers.",
"Plan names today: **ChatGPT Business** (seat types **Standard** and **Premium**; \"Business Premium\"), **ChatGPT Enterprise**, **ChatGPT Edu**, plus Healthcare / Teachers. Edu is no longer a single plan: https://learn.chatgpt.com/docs/enterprise/education-plans lists **ChatGPT Edu** (\"Credit-based pricing\"), **Edu Plus**, **Edu Pro**, **ChatGPT for Teachers**, **ChatGPT for Academic Researchers**; its page does not give a per-plan admin-feature matrix, so SSO/SCIM/RBAC for Edu Plus and Edu Pro specifically are UNCONFIRMED.")

# split final section
rep("### UNCONFIRMED (not stated on fetched primary pages)\n- File name/schema",
"### ABSENT (looked for, not in the current docs)\n- `--full-auto`: removed (\"no longer supported\").\n- `approval_policy = \"untrusted\"` as a selectable value: retired.\n- `[profiles.<name>]` tables and the `profile = \"...\"` selector: no longer read.\n- `codex mcp-server`: removed.\n- `@codex <task>` (non-review) in **GitHub** PRs/issues: not on the current GitHub integration page; documented only for GitLab merge requests. Whether it still works on GitHub is therefore UNCONFIRMED.\n- HTTP-method restriction for agent internet access in **current** Codex Cloud: documented only on the Legacy page.\n\n### UNCONFIRMED (not stated on fetched primary pages)\n- File name/schema")
rep("- HTTP-method restriction in current Codex Cloud (documented only for Legacy).\n","")
rep("- `@codex <task>` (non-review) in **GitHub** PRs/issues: absent from the current GitHub page; documented only for GitLab merge requests.\n","")
rep("- A hard workspace-level usage cap for Business beyond the automatic-reload **Monthly recharge limit**.",
"- A hard workspace-level usage cap for Business beyond the automatic-reload **Monthly recharge limit**.\n- Admin features (SSO, SCIM, RBAC, Compliance API) for **Edu Plus** and **Edu Pro** specifically.")
open(p,'w').write(t)
print('ok',len(t))
