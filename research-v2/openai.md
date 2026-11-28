# OpenAI Codex / ChatGPT business plans: verified facts (fetched 2026-11-28)

## Provenance and method

- Every quote below was extracted with `grep`/`sed` from files fetched by `curl` on 2026-11-28 (no model summarisation). `learn.chatgpt.com` and `developers.openai.com/api/docs` quotes come from the pages' raw Markdown twins (`<url>.md`); `openai.com`, `chatgpt.com` and `help.openai.com` quotes come from the HTML with tags stripped by a local script, so whitespace and table layout there are not original. Raw copies: `research-v2/raw/openai/`.
- **Docs moved.** `https://developers.openai.com/codex` now answers `308` -> `https://learn.chatgpt.com/docs` (same for `/codex/cli` -> `/docs/codex/cli`, `/codex/security` -> `/docs/security`). All Codex doc URLs below are therefore `learn.chatgpt.com/docs/...`; each page has a Markdown twin at `<url>.md`. Index: https://learn.chatgpt.com/docs/llms.txt
- Product naming in current docs: the desktop app is "ChatGPT desktop app" (Codex is a mode selected inside it), plus "ChatGPT Work", "Work Cloud", "Agent Security" (Admin Console section, "replaces Policies & Configuration").
- Verbatim check and its limits: fenced lines of 30+ characters (478 at the time of the check, before the last additions) were machine-compared, after whitespace normalisation, against the whole set of fetched files, not against the single cited URL; shorter lines were not checked. 418 were found as-is. The other 60 are deliberate re-layouts, where cell text is from the source but the layout is mine: (a) `key: "...", type: "...", "..."` rows condensed from the docs' option tables, (b) the plan matrices in 9.1 and the usage-limit table rows in 9.2 (source tables flattened), (c) the assembled example in 3.5 (my inline comments), (d) two `action.yml` descriptions prefixed with the input name, (e) two lines with Markdown link targets dropped (the `/worktree` table row and the Codex Cloud (Legacy) bullet). URL attribution per quote was done by hand.
- Legend: **CONFIRMED** = quoted from fetched page. **ABSENT** = string not found / explicitly retired in current docs. **UNCONFIRMED** = page could not be fetched or does not say.

---

## 1. Worktrees / parallel work

### 1.1 Desktop app: built-in worktrees — CONFIRMED

URL: https://learn.chatgpt.com/docs/environments/git-worktrees

```text
Worktrees let Codex run multiple independent chats in the same project without interfering with each other.
```
```text
Worktrees only work in projects that are part of a Git repository since they use [Git worktrees](https://git-scm.com/docs/git-worktree) under the hood.
```
UI path to start one:
```text
In the new chat view, select **Worktree** under the composer.
Optionally, choose a [local environment](https://learn.chatgpt.com/docs/environments/local-environment) to run setup scripts for the worktree.
```
```text
Submit your prompt, and Codex creates a Git worktree based on the branch you selected. By default, Codex works in a [detached HEAD](https://git-scm.com/docs/git-checkout#_detached_head) state.
```
Where they live:
```text
Codex creates worktrees in `$CODEX_HOME/worktrees`. The starting commit is the `HEAD` commit of the branch selected when you start your chat. If you chose a branch with local changes, Codex applies the uncommitted changes to the worktree as well. The worktree isn't checked out as a branch. It's in a [detached HEAD](https://git-scm.com/docs/git-checkout#_detached_head) state.
```
```text
Yes. Codex creates managed worktrees under `$CODEX_HOME/worktrees` by
  default. To choose another location, open **Settings > Worktrees** and change
  **Worktree root**.
```
Moving work back: **Hand off** (chat header) moves chat + code between Local and Worktree; **Create branch here** turns the worktree into a branch.
```text
If you want to stay exclusively on the worktree with your changes, turn your worktree into a branch using the **Create branch here** button in the chat header.
```
```text
If you want to bring a chat into the foreground, select **Hand off** in the chat header and move it to **Local**.
```
Ignored files (`.env` etc.) — `.worktreeinclude` at repo root:
```text
If your repository ignores local setup files that a new worktree needs, add a `.worktreeinclude` file to the repository root and list the ignored paths or `.gitignore`-style patterns to copy when Codex creates a managed worktree.
```
```text
# .worktreeinclude
.env
.env.local
config/secrets.json
```
```text
Codex automatically copies an ignored `AGENTS.override.md` into local managed worktrees, so you don't need to list it in `.worktreeinclude`.
```
```text
This behavior applies to local ChatGPT desktop app managed worktrees, not remote worktrees or Git worktrees you create yourself from the command line.
```
Cleanup:
```text
By default, Codex keeps your most recent 15 Codex-managed worktrees. You can change this limit or turn off automatic deletion in settings if you prefer to manage disk usage yourself.
```
```text
Codex-managed worktrees won't be deleted automatically if:

- A pinned chat is tied to it
- The chat is still in progress
```
```text
Codex-managed worktrees are deleted automatically when:

- You archive the associated chat
- Codex needs to delete older worktrees to stay within your configured limit

Before deleting a Codex-managed worktree, Codex saves a snapshot of the work on it. If you open a chat after its worktree was deleted, you'll see the option to restore it.
```
```text
Permanent worktrees created in earlier versions remain available and protected from automatic cleanup. You can no longer create permanent worktrees from the project menu.
```
Scheduled tasks also use worktrees:
```text
For Git repositories, [scheduled tasks](https://learn.chatgpt.com/docs/automations) can run on dedicated background worktrees so they don't conflict with your ongoing work.
```

### 1.2 Setup scripts / local environments — CONFIRMED

URL: https://learn.chatgpt.com/docs/environments/local-environment

```text
Local environments let you configure setup steps for worktrees as well as common actions for a project.

Local environments are available only in Codex in the ChatGPT desktop app.
```
```text
You configure your local environments through the [ChatGPT desktop app settings](codex://settings) pane. You can check the generated file into your project's Git repository to share with others.

Codex stores this configuration inside the `.codex` folder at the root of your
project.
```
```text
Setup scripts run automatically when Codex creates a new worktree at the start of a new chat.
```
Doc example of a setup script:
```bash
npm install
npm run build
```
```text
If your setup is platform-specific, define setup scripts for macOS, Windows, or Linux to override the default.
```
Note: the page does NOT give the generated file's name/schema inside `.codex/` — UNCONFIRMED (only "the `.codex` folder at the root of your project").

### 1.3 CLI: `--worktree` and `/worktree` — CONFIRMED (changed vs. older docs, where the CLI had nothing)

URL: https://learn.chatgpt.com/docs/developer-commands?surface=cli

Global flag row:
```text
key: "--worktree", type: "boolean", defaultValue: "false",
"Start in a new managed Git worktree. Supports new interactive sessions, `codex fork <SESSION_ID>`, `codex exec`, and `codex exec fork`; requires local execution."
```
```bash
codex exec --worktree "implement the next step"
codex exec fork <SESSION_ID> --worktree "try an alternative approach"
```
```text
`--worktree` requires local execution. Don't combine it with `resume`, `review`,
`--ephemeral`, or `--ignore-user-config`.
```
```text
To fork into a managed Git worktree, run `codex fork <SESSION_ID> --worktree`.
```
Slash command (same page, slash-command table):
```text
[`/worktree`] | Start or continue a chat in a managed Git worktree. | Work in a separate checkout of a local repository.
```
```text
1. Type `/worktree` in a local Git repository.
```

---

## 2. Codex CLI safety config

### 2.1 Sandbox modes — CONFIRMED

`--sandbox, -s` type (https://learn.chatgpt.com/docs/developer-commands?surface=cli):
```text
key: "--sandbox, -s", type: "read-only | workspace-write | danger-full-access",
"Select the sandbox policy for model-generated shell commands."
```
`sandbox_mode` (https://learn.chatgpt.com/docs/config-file/config-reference):
```text
key: "sandbox_mode", type: "read-only | workspace-write | danger-full-access",
"Sandbox policy for filesystem and network access during command execution."
```
Network inside workspace-write (https://learn.chatgpt.com/docs/agent-approvals-security):
```toml
[sandbox_workspace_write]
network_access = true
```
```text
For the ChatGPT desktop app, Codex CLI, or IDE extension, the default `workspace-write` sandbox mode keeps network access turned off unless you enable it in your configuration:
```
Protected paths inside writable roots (same page):
```text
- `<writable_root>/.git` is protected as read-only whether it appears as a directory or file.
- `<writable_root>/.agents` is protected as read-only when it exists as a directory.
- `<writable_root>/.codex` is protected as read-only when it exists as a directory.
- `<writable_root>/.aws` is protected as read-only when it exists as a directory.
```
OS mechanisms (same page):
```text
- **macOS** uses Seatbelt policies and runs commands using `sandbox-exec` ...
- **Linux** uses `bwrap` plus `seccomp` by default.
- **Windows** supports [MXC](...), with `elevated` and `unelevated` as legacy fallbacks.
```

### 2.2 Approval policies — CHANGED: only `on-request | never | { granular = ... }`

`--ask-for-approval` (https://learn.chatgpt.com/docs/developer-commands?surface=cli):
```text
key: "--ask-for-approval, -a", type: "on-request | never",
"Control when Codex pauses for human approval before running a command."
```
`approval_policy` (https://learn.chatgpt.com/docs/config-file/config-reference):
```text
key: "approval_policy",
type: "on-request | never | { granular = { sandbox_approval = bool, rules = bool, mcp_elicitations = bool, request_permissions = bool, skill_approval = bool } }",
"Controls when Codex pauses for approval before executing commands. You can also use `approval_policy = { granular = { ... } }` to allow or auto-reject specific prompt categories while keeping other prompts interactive. `untrusted` is unsupported, and `on-failure` is deprecated; use `on-request` for interactive runs or `never` for non-interactive runs."
```
`untrusted` RETIRED (https://learn.chatgpt.com/docs/agent-approvals-security):
```text
Codex and ChatGPT Work no longer support `approval_policy = "untrusted"`.
The retired setting can prevent either client from starting. Remove it from
user or project configuration, profile files, startup scripts, and managed
defaults. For interactive, read-only use:
```
```toml
sandbox_mode = "read-only"
approval_policy = "on-request"
```
Replacement for the strict behaviour (same page):
```toml
[projects."/path/to/project"]
trust_level = "untrusted"
```
```text
Commands then require approval unless an execution-policy rule allows them.
This also disables project-local configuration. Explicitly setting `on-request`
overrides the project-derived policy; managed `allowed_approval_policies` must
include `untrusted` to permit it.
```
Auto-review (new reviewer layer; same page):
```toml
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```
```text
key: "approvals_reviewer", type: "user | auto_review"
```

### 2.3 Flags — CONFIRMED / CHANGED

URL: https://learn.chatgpt.com/docs/developer-commands?surface=cli

| Flag (verbatim key) | Type / note |
|---|---|
| `--sandbox, -s` | `read-only \| workspace-write \| danger-full-access` |
| `--ask-for-approval, -a` | `on-request \| never` |
| `--approve-for-me, --not-so-yolo` | "Use automatic approval review with `on-request` approvals and the `workspace-write` sandbox. Conflicts with `--sandbox` and `--yolo`; the interactive CLI also rejects `--ask-for-approval`." |
| `--dangerously-bypass-approvals-and-sandbox, --yolo` | "Run every command without approvals or sandboxing. Only use inside an externally hardened environment." |
| `--profile, -p` | "Layer `$CODEX_HOME/profile-name.config.toml` on top of the base user config." |
| `--search` | "Enable live web search (sets `web_search = \"live\"` instead of the default `\"cached\"`)." |
| `--add-dir` | "Grant additional directories write access alongside the main workspace. Repeat for multiple paths." |
| `--strict-config` | "Error when `config.toml` contains fields this Codex version does not recognize." |
| `--config, -c` | `key=value` — "Override configuration values. Values parse as TOML if possible; otherwise the literal string is used." |

`--full-auto` — **ABSENT / removed** (https://learn.chatgpt.com/docs/non-interactive-mode):
```text
`--full-auto` is no longer supported. Update scripts to use
`--sandbox workspace-write`, or use `--approve-for-me` to route approval
requests through automatic review with the workspace-write sandbox.
```
Common combinations table (https://learn.chatgpt.com/docs/agent-approvals-security):
```text
| Auto (preset)                  | _no flags needed_ or `--sandbox workspace-write --ask-for-approval on-request` |
| Safe read-only browsing        | `--sandbox read-only --ask-for-approval on-request` |
| Read-only non-interactive (CI) | `--sandbox read-only --ask-for-approval never` |
| Auto-review mode               | `--sandbox workspace-write --ask-for-approval on-request -c approvals_reviewer=auto_review` or `approvals_reviewer = "auto_review"` |
| Dangerous full access          | `--dangerously-bypass-approvals-and-sandbox` (alias: `--yolo`) |
```
Defaults (same page):
```text
- On launch, Codex detects whether the folder is version-controlled and recommends:
  - Version-controlled folders: `Auto` (workspace write + on-request approvals)
  - Non-version-controlled folders: `read-only`
```

### 2.4 `~/.codex/config.toml` — CONFIRMED

URL: https://learn.chatgpt.com/docs/agent-approvals-security
```toml
# Interactive approvals with a read-only sandbox
approval_policy = "on-request"
sandbox_mode    = "read-only"
allow_login_shell = false # optional hardening: disallow login shells for shell-based tools

# Optional: Allow network in workspace-write mode
[sandbox_workspace_write]
network_access = true

# Optional: granular approval policy
# approval_policy = { granular = {
#   sandbox_approval = true,
#   rules = true,
#   mcp_elicitations = true,
#   request_permissions = false,
#   skill_approval = false
# } }
```
Reference rows (https://learn.chatgpt.com/docs/config-file/config-reference):
```text
key: "sandbox_workspace_write.network_access", type: "boolean", "Allow outbound network access inside the workspace-write sandbox."
key: "sandbox_workspace_write.writable_roots", type: "array<string>", 'Additional writable roots when `sandbox_mode = "workspace-write"`.'
key: "web_search", type: "disabled | cached | indexed | live"
key: "projects.<path>.trust_level", type: "string", 'Mark a project or worktree as trusted or untrusted (`"trusted"` | `"untrusted"`). Untrusted projects skip project-scoped `.codex/` layers, including project-local config, hooks, and rules.'
```
Newer alternative to `sandbox_mode`: **permission profiles** (https://learn.chatgpt.com/docs/config-file/config-reference):
```text
key: "default_permissions", type: "string",
"Name of the default permissions profile to apply to sandboxed tool calls. Built-ins are `:read-only`, `:workspace`, and `:danger-full-access`; custom profile names require matching `[permissions.<name>]` tables. Don't combine with `sandbox_mode` or `[sandbox_workspace_write]`."
```
Domain-level network allowlist for commands (https://learn.chatgpt.com/docs/agent-approvals-security):
```toml
[features.network_proxy]
enabled = true
domains = { "api.openai.com" = "allow", "example.com" = "deny" }
```
```text
The feature changes how enabled network access is enforced; it does not grant
network access by itself.
```
Web search default (same page):
```toml
web_search = "cached"  # default
# web_search = "disabled"
# web_search = "live"  # same as --search
```

### 2.5 Profiles — CHANGED: separate files, `[profiles.<name>]` no longer read

URL: https://learn.chatgpt.com/docs/config-file/config-advanced#profiles
```text
When you pass `--profile profile-name`, Codex loads
`~/.codex/config.toml`, then overlays `~/.codex/profile-name.config.toml`.
```
```text
Create a separate TOML file for each profile. Use top-level config keys in the
profile file; don't nest them under `[profiles.profile-name]`.
```
```text
In Codex 0.134.0 and later, `--profile` no longer reads `[profiles.profile-name]`
from `config.toml`, and the top-level `profile = "profile-name"` selector is no
longer supported. Move legacy profile settings into
`~/.codex/profile-name.config.toml`, then remove the matching
`[profiles.profile-name]` table and `profile = "profile-name"` selector from
`config.toml`.
```
Doc examples (https://learn.chatgpt.com/docs/agent-approvals-security):
```toml
# ~/.codex/full_auto.config.toml
approval_policy = "on-request"
sandbox_mode    = "workspace-write"
```
```toml
# ~/.codex/readonly_quiet.config.toml
approval_policy = "never"
sandbox_mode    = "read-only"
```
```shell
codex --profile deep-review
codex exec --profile deep-review "review this change"
```

### 2.6 Rules / execpolicy — CONFIRMED ("Rules are experimental and may change.")

URL: https://learn.chatgpt.com/docs/agent-configuration/rules
```text
Use rules to control which commands Codex can run outside the sandbox.
```
```text
1. Create a `.rules` file under a `rules/` folder next to an active config layer (for example, `~/.codex/rules/default.rules`).
```
```python
prefix_rule(
    # The prefix to match.
    pattern = ["gh", "pr", "view"],

    # The action to take when Codex requests to run a matching command.
    decision = "prompt",

    # Optional rationale for why this rule exists.
    justification = "Viewing PRs is allowed with approval",

    match = [
        "gh pr view 7888",
        "gh pr view --repo openai/codex",
        "gh pr view 7888 --json title,body,comments",
    ],
    not_match = [
        # Does not match because the `pattern` must be an exact prefix.
        "gh pr --repo openai/codex view 7888",
    ],
)
```
```text
- `decision` **(defaults to `"allow"`)**: ... Codex applies the most restrictive decision when more than one rule matches (`forbidden` > `prompt` > `allow`).
  - `allow`: Run the command outside the sandbox without prompting.
  - `prompt`: Prompt before each matching invocation.
  - `forbidden`: Block the request without prompting.
```
```text
Codex scans `rules/` under every active config layer at startup, including [Team Config](...) locations and the user layer at `~/.codex/rules/`. Project-local rules under `<repo>/.codex/rules/` load only when the project `.codex/` layer is trusted.
```
```text
When you add a command to the allow list in the TUI, Codex writes to the user layer at `~/.codex/rules/default.rules` so future runs can skip the prompt.
```
Test a rule file:
```shell
codex execpolicy check --pretty \
  --rules ~/.codex/rules/default.rules \
  -- gh pr view 7888 --json title,body,comments
```
```text
The `.rules` file format uses `Starlark`
```
`codex exec` can skip them: `--ignore-rules` — "Do not load user or project execpolicy `.rules` files for this run." (https://learn.chatgpt.com/docs/developer-commands?surface=cli)

---

## 3. Admin-enforced config

URL (all of section 3 unless noted): https://learn.chatgpt.com/docs/enterprise/managed-configuration

### 3.1 Three mechanisms — CONFIRMED
```text
- **Requirements**: admin-enforced constraints that users can't override.

- **Configuration defaults**: system or cloud-managed `config.toml` settings that users can override.

- **Legacy managed defaults**: `managed_config.toml` starting values applied when a supported client launches. Users can still change settings during a run. The client reapplies these defaults the next time it starts.
```
Note: `managed_config.toml` is now labelled **legacy**; cloud "Defaults" in Agent security are the current path.

### 3.2 What `requirements.toml` can constrain — CONFIRMED
```text
Requirements constrain security-sensitive settings (approval policy, approvals reviewer, Auto-review policy, sandbox mode, permission profiles, web search mode, managed hooks, which MCP servers users can enable, and which plugin marketplace sources they can use). When resolving configuration (for example from `config.toml`, [profile files](...), or CLI config overrides), if a value conflicts with an enforced rule, the local client falls back to a compatible value and notifies the user. If you configure an `mcp_servers` allowlist, the client enables an MCP server only when both its name and identity match an approved entry; otherwise, the client disables it.
```
```text
Prefer [permission profiles](https://learn.chatgpt.com/docs/permissions)
with `allowed_permission_profiles` and managed `default_permissions`. Use
`allowed_sandbox_modes` only for legacy deployments that still configure
`sandbox_mode`.
```
Key rows (https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml):
```text
key: "allowed_approval_policies", type: "array<string>", "Allowed approval policies, such as `on-request`, `never`, and `granular`. Include `untrusted` to permit the stricter policy derived from an untrusted project; it cannot be selected directly with `approval_policy`."
key: "allowed_approvals_reviewers", type: "array<string>", "Allowed values for `approvals_reviewer`, such as `user` and `auto_review`."
key: "allowed_sandbox_modes", type: "array<string>", "Allowed values for `sandbox_mode`."
key: "allowed_permission_profiles", type: "table<boolean>", "Complete list of allowed permission profiles. Profiles set to `true` are allowed. Profiles that are omitted or set to `false` are denied, including profiles added in future versions. ..."
key: "allowed_web_search_modes", type: "array<string>", "Allowed values for `web_search` (`disabled`, `cached`, `indexed`, `live`). `disabled` is always allowed; an empty list effectively allows only `disabled`."
key: "mcp_servers", type: "table", "Allowlist of MCP servers that may be enabled. Both the server name (`<id>`) and its identity must match for the MCP server to be enabled. Any configured MCP server not in the allowlist (or with a mismatched identity) is disabled."
key: "mcp_servers.<id>.identity", type: "table", "Identity rule for a single MCP server. Set either `command` (stdio) or `url` (streamable HTTP)."
key: "rules", type: "table", "Admin-enforced command rules merged with `.rules` files. Requirements rules must be restrictive."
key: "rules.prefix_rules", type: "array<table>", "List of enforced prefix rules. Each rule must include `pattern` and `decision`."
```
Other documented requirement keys (same reference): `allowed_login_methods`, `allowed_chatgpt_workspaces`, `cli_auth_credentials_store`, `default_permissions`, `permissions.<name>`, `enforce_residency`, `allow_managed_hooks_only`, `[features]`, `[otel]`, `remote_sandbox_config[]`, `network_proxy` / `experimental_network`.

Doc example:
```text
This example blocks `--ask-for-approval never` and `--sandbox danger-full-access` (including `--yolo`):
```
```toml
allowed_approval_policies = ["untrusted", "on-request"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
```
Web search:
```toml
allowed_web_search_modes = ["cached"] # "disabled" remains implicitly allowed
```
```text
`allowed_web_search_modes = []` allows only `"disabled"`.
For example, `allowed_web_search_modes = ["cached"]` prevents live web search even in `danger-full-access` sessions.
```
Permission-profile variant:
```toml
default_permissions = ":workspace"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
# ":danger-full-access" is omitted, so it is denied.
```
Command rules in requirements:
```text
Unlike `.rules`, requirements rules must specify `decision`, and that decision
must be `"prompt"` or `"forbidden"` (not `"allow"`).
```
```toml
[rules]
prefix_rules = [
  { pattern = [{ token = "rm" }], decision = "forbidden", justification = "Use git clean -fd instead." },
  { pattern = [{ token = "git" }, { any_of = ["push", "commit"] }], decision = "prompt", justification = "Require review before mutating history." },
]
```
MCP allowlist:
```toml
[mcp_servers.docs]
identity = { command = "codex-mcp" }

[mcp_servers.remote]
identity = { url = "https://example.com/mcp" }
```
```text
If `mcp_servers` is present but empty, the local client disables all MCP servers.
```
Login restriction (local system file or MDM only):
```toml
allowed_login_methods = ["chatgpt"]
allowed_chatgpt_workspaces = ["00000000-0000-0000-0000-000000000000"]
cli_auth_credentials_store = "keyring"
```
```text
Set `allowed_login_methods`, `allowed_chatgpt_workspaces`,
`cli_auth_credentials_store`, and `chatgpt_base_url` in the local system
`requirements.toml` or macOS MDM requirements. Codex ignores these four fields
in cloud-managed requirements.
```

### 3.3 File paths and precedence — CONFIRMED
```text
For local execution, requirements are applied from lower to higher priority as follows. ...

1. System `requirements.toml` (`/etc/codex/requirements.toml` on Unix systems,
   including Linux and macOS, or `%ProgramData%\OpenAI\Codex\requirements.toml`
   on Windows).
2. Agent Security requirements delivered in the cloud config bundle.
3. Legacy `managed_config.toml` fields that the local client reinterprets as requirements.
4. macOS managed preferences (MDM) delivered through
   `com.openai.codex:requirements_toml_base64`.
```
`managed_config.toml` locations:
```text
- Linux/macOS (Unix): `/etc/codex/managed_config.toml`
- Windows/non-Unix: `~/.codex/managed_config.toml`
```
```text
Managed defaults set the configuration a supported local client starts with. At
startup, they override the user's local `config.toml` and any CLI `--config`
overrides. Users can still change those settings during the current run, and the
defaults apply again the next time the client starts.
```
macOS MDM:
```text
- Preference domain: `com.openai.codex`
- Keys:
  - `config_toml_base64` (managed defaults)
  - `requirements_toml_base64` (requirements)
```
Doc example `managed_config.toml`:
```toml
# Set conservative defaults
approval_policy = "on-request"
sandbox_mode    = "workspace-write"

[sandbox_workspace_write]
network_access = false             # keep network disabled unless explicitly allowed

[otel]
environment = "prod"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
log_user_prompt = false            # keep prompts redacted
```

### 3.4 Cloud-managed requirements (Admin Console) — CONFIRMED; plans = Business and Enterprise
Menu path: **Admin Console** > **Agent security** > **Workspace default** / **Overrides** > **Requirements** / **Defaults** > **Edit as TOML**.
```text
1. Open **Admin Console** > **Agent security** and select **Workspace default** or
   the policy you want to edit under **Overrides**.
1. Open **Requirements** to set enforced limits, or **Defaults** to set starting
   values that members can change within those limits.
```
```text
Where Agent security is enabled, workspace owners, workspace admins, and members
with Codex admin permissions can manage policies.
```
```text
Use Agent Security in the Admin Console to manage policies and configuration. It replaces Policies & Configuration.
```
```text
When a user signs in with ChatGPT on a supported plan, supported local clients
can receive admin-enforced requirements associated with the workspace. This is
a delivery channel for `requirements.toml`-compatible policy. It doesn't grant
workspace access or replace workspace RBAC.
```
Plans (https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml):
```text
For ChatGPT Business and Enterprise users, Codex can also apply cloud-fetched
requirements.
```
(Edu is not named in that sentence — Edu for cloud-fetched requirements: UNCONFIRMED.)
Doc's complete cloud example:
```toml
allowed_approval_policies = ["on-request"]
allowed_sandbox_modes = ["read-only", "workspace-write"]

[rules]
prefix_rules = [
  { pattern = [{ any_of = ["bash", "sh", "zsh"] }], decision = "prompt", justification = "Require explicit approval for shell entry points" },
]
```
Fail-closed on fetch error:
```text
If the request fails or
times out and no valid cache is available, the cloud config bundle load returns
an error rather than silently starting without the cloud-managed requirements
layer.
```
Self-hosted alternative (no ChatGPT sign-in): https://learn.chatgpt.com/docs/enterprise/configuration-server
```text
If your users don't sign in to Codex with ChatGPT, you can distribute defaults and requirements to Codex CLI and the desktop app from an HTTPS endpoint you operate.
```

### 3.5 Minimal `requirements.toml` — ASSEMBLED by me from confirmed keys (not copied as one block from the docs)

Every line is taken from a doc snippet quoted in 3.2 / 3.4 / 8.2; the combination is mine.
```toml
# /etc/codex/requirements.toml  (or Admin Console > Agent security > Requirements > Edit as TOML)
allowed_approval_policies = ["untrusted", "on-request"]   # blocks `never`
allowed_sandbox_modes     = ["read-only", "workspace-write"]  # blocks danger-full-access / --yolo
allowed_web_search_modes  = ["cached"]                    # no live search; "disabled" stays allowed

[rules]
prefix_rules = [
  { pattern = [{ token = "git" }, { any_of = ["push", "commit"] }], decision = "prompt", justification = "Require review before mutating history." },
]

[mcp_servers.docs]
identity = { command = "codex-mcp" }

[mcp_servers.remote]
identity = { url = "https://example.com/mcp" }

[otel]
environment = "prod"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
log_user_prompt = false
```
Caveat from the docs: authentication keys (`allowed_login_methods` etc.) only work in the local system file / MDM, not in the cloud-managed copy.

---

## 4. MCP in Codex

### 4.1 Config location — CONFIRMED
URL: https://learn.chatgpt.com/docs/extend/mcp
```text
Codex stores MCP configuration in `config.toml` alongside other Codex configuration settings. By default this is `~/.codex/config.toml`, but you can also scope MCP servers to a project with `.codex/config.toml` (trusted projects only).

The ChatGPT desktop app, Codex CLI, and IDE extension share this configuration.
```
```text
Configure each MCP server with a `[mcp_servers.<server-name>]` table in the configuration file.
```
```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
env_vars = ["LOCAL_TOKEN"]

[mcp_servers.context7.env]
MY_ENV_VAR = "MY_ENV_VALUE"
```
```toml
[mcp_servers.figma]
url = "https://mcp.figma.com/mcp"
bearer_token_env_var = "FIGMA_OAUTH_TOKEN"
http_headers = { "X-Figma-Region" = "us-east-1" }
```
```toml
[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
enabled_tools = ["open", "screenshot"]
disabled_tools = ["screenshot"] # applied after enabled_tools
default_tools_approval_mode = "prompt"
startup_timeout_sec = 20
tool_timeout_sec = 45
enabled = true
```
CLI:
```bash
codex mcp add <server-name> --env VAR1=VALUE1 --env VAR2=VALUE2 -- <stdio server-command>
codex mcp add context7 -- npx -y @upstash/context7-mcp
```
```text
Run `codex mcp list` to see configured servers. ... For a server that supports OAuth, run
`codex mcp login <server-name>`.
```
```text
In the `codex` TUI, use `/mcp` to see your active MCP servers.
```
Per-tool approval: `default_tools_approval_mode` — "Supported values are `auto`, `prompt`, `writes`, and `approve`."
Destructive tools (https://learn.chatgpt.com/docs/agent-approvals-security):
```text
Destructive app/MCP tool calls always require approval when the tool advertises a destructive annotation (unless the tool advertises a read annotation, which takes priority).
```
Trust note (https://learn.chatgpt.com/docs/non-interactive-mode):
```text
Project-defined MCP servers can run commands outside the sandbox.
```

### 4.2 Admin allowlisting — CONFIRMED
See 3.2: `[mcp_servers.<id>]` + `identity = { command = ... }` / `identity = { url = ... }` in `requirements.toml`; "If `mcp_servers` is present but empty, the local client disables all MCP servers." Strict stdio match:
```toml
[mcp_servers.internal.identity]
command = { executable = "/usr/local/bin/codex-mcp", args = [
  { match = "exact", value = "serve" },
  { match = "prefix", value = "--workspace=" },
] }
```
```text
The string form of `identity.command` matches only the configured `command`. It
doesn't inspect `args`, `cwd`, `env`, or `env_vars`.
```
URL: https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-command-rules-from-requirements

---

## 5. AGENTS.md discovery — CONFIRMED

URL: https://learn.chatgpt.com/docs/agent-configuration/agents-md
```text
1. **Global scope:** In your Codex home directory (defaults to `~/.codex`, unless you set `CODEX_HOME`), Codex reads `AGENTS.override.md` if it exists. Otherwise, Codex reads `AGENTS.md`. Codex uses only the first non-empty file at this level.
2. **Project scope:** Starting at the project root (typically the Git root), Codex walks down to your current working directory. If Codex cannot find a project root, it only checks the current directory. In each directory along the path, it checks for `AGENTS.override.md`, then `AGENTS.md`, then any fallback names in `project_doc_fallback_filenames`. Codex includes at most one file per directory.
3. **Merge order:** Codex concatenates files from the root down, joining them with blank lines. Files closer to your current directory override earlier guidance because they appear later in the combined prompt.
```
```text
Codex skips empty files and stops adding files once the combined size reaches the limit defined by `project_doc_max_bytes` (32 KiB by default).
```
```toml
# ~/.codex/config.toml
project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
project_doc_max_bytes = 65536
```
```text
Codex stops searching once it reaches your current directory, so place overrides as close to specialized work as possible.
```
Verify:
```bash
codex --ask-for-approval never "Summarize the current instructions."
```
Code-review rules live in AGENTS.md too:
```text
add a `## Code Review Rules` section to the `AGENTS.md` closest to the code the
rules govern.
```
Sample config comment (https://learn.chatgpt.com/docs/config-file/config-sample): `# Max bytes from AGENTS.md to embed into first-turn instructions. Default: 32768`; `# Project root marker filenames used when searching parent directories. Default: [".git"]`.

---

## 6. Codex cloud (web) and code review

Important: current docs split this into **Codex Cloud** (current; VM-based, "Work in > Cloud") and **Codex Cloud (Legacy)** (container-based). Legacy still backs the integrations:
```text
**Codex Cloud (Legacy)** continues to support Code Review and the Linear and
  GitHub integrations. We plan to deprecate this experience.
```
URL: https://learn.chatgpt.com/docs/environments/cloud-environments

### 6.1 How tasks are triggered — CONFIRMED (per surface)

Web / desktop / mobile (https://learn.chatgpt.com/docs/cloud):
```text
Sign in to ChatGPT. On the web or in the desktop app, start a chat and choose Work in > Cloud. On mobile, open Codex.
```
CLI (https://learn.chatgpt.com/docs/developer-commands?surface=cli):
```text
Interact with Codex cloud chats from the terminal. The default command opens an interactive picker; `codex cloud exec` submits a task directly, and `codex cloud list` returns recent chats for scripting or quick inspection.
```
`codex cloud exec` options: `QUERY`, `--env` (`ENV_ID`, "Target Codex cloud environment identifier (required)"), `--attempts` (`1-4`, default `1`, "Number of assistant attempts (best-of-N)"). `codex apply`: "Apply the most recent diff from a Codex cloud chat to your local repository."

IDE (https://learn.chatgpt.com/docs/codex/ide):
```text
Choose local work for fast, hands-on iteration, or connect Codex web to delegate a longer task.
```
GitHub PR — review only is documented on the GitHub page (https://learn.chatgpt.com/docs/third-party/github):
```text
1. In a pull request comment, mention `@codex review`.
2. Wait for Codex to react (👀) and post a review.
```
`@codex <other task>` in a **GitHub** PR/issue: **ABSENT** from the current GitHub page (page title is now "Review GitHub pull requests with Codex"; no "fix"/task-delegation text). The pattern is documented only for **GitLab merge requests** (https://learn.chatgpt.com/docs/third-party/gitlab):
```text
If you mention `@codex` in a comment with
anything other than `review`, Codex starts a [legacy cloud chat](https://learn.chatgpt.com/docs/environments/cloud-environment) using
your merge request as context.
```
```md
@codex fix the CI failures
```
Slack — now `@ChatGPT`, not `@Codex` (https://learn.chatgpt.com/docs/third-party/slack):
```text
Mention `@ChatGPT` in a Slack channel to start a request. If your workspace has
Cloud delegation enabled, ChatGPT can send repository work to a separate
[Codex Cloud](https://learn.chatgpt.com/docs/cloud) task and return the result to the thread.
```
```text
If you previously used `@Codex`, start new requests with `@ChatGPT` after your
admin enables the ChatGPT app. Follow any connection and approval prompts.
```
Also Microsoft Teams (https://learn.chatgpt.com/docs/environments/cloud-environments):
```text
In an Enterprise workspace with Cloud delegation enabled, ask `@ChatGPT` in
Slack or Microsoft Teams to work on a repository.
```
Linear (https://learn.chatgpt.com/docs/third-party/linear):
```text
Use Codex in Linear to delegate work from issues. Assign an issue to Codex or mention `@Codex` in a comment, and Codex creates a cloud chat and replies with progress and results.
```
```text
If you're on an Enterprise plan, ask your ChatGPT workspace admin to turn on Codex cloud chats in [workspace settings](https://chatgpt.com/admin/settings) and enable **Codex for Linear** in [connector settings](https://chatgpt.com/admin/ca).
```
```text
When Codex finishes, it posts a summary and a link to the completed chat so you can create a pull request.
```

### 6.2 Sandbox — CONFIRMED

Legacy = container (https://learn.chatgpt.com/docs/environments/cloud-environment):
```text
1. Codex creates a container and checks out your repo at the selected branch or commit SHA.
2. Codex runs your setup script, plus an optional maintenance script when a cached container is resumed.
3. Codex applies your internet access settings. Setup scripts run with internet access. Agent internet access is off by default, but you can enable limited or unrestricted access if needed.
4. The agent runs terminal commands in a loop. It edits code, runs checks, and tries to validate its work. If your repo includes `AGENTS.md`, the agent uses it to find project-specific lint and test commands.
5. When the agent finishes, it shows its answer and a diff of any files it changed. You can open a PR or ask follow-up questions.
```
```text
The Codex agent runs in a default container image called `universal`, which comes pre-installed with common languages, packages, and tools.
```
```text
Environments run behind an HTTP/HTTPS network proxy for security and abuse prevention purposes. All outbound internet traffic passes through this proxy.
```
Summary line (https://learn.chatgpt.com/docs/agent-approvals-security):
```text
- **[Codex Cloud (Legacy)]**: Runs in isolated OpenAI-managed containers, preventing access to your host system or unrelated data. Uses a two-phase runtime model: setup runs before the agent phase and can access the network to install specified dependencies, then the agent phase runs offline by default unless you enable internet access for that environment. Secrets configured for cloud environments are available only during setup and are removed before the agent phase starts.
```
Current Codex Cloud = VM (https://learn.chatgpt.com/docs/environments/cloud-environments):
```text
Each cloud task runs in a VM with these default resources:

| ChatGPT plan              | vCPUs | Memory | Disk space |
| Plus, Edu Plus            |     2 |  8 GiB |      8 GiB |
| Pro, Business, Enterprise |     4 | 16 GiB |     32 GiB |
| Edu, Edu Pro              |     4 | 16 GiB |     32 GiB |
```
```text
Cloud environments don't support self-hosted GitHub Enterprise Server.
```

### 6.3 Internet access

Legacy — CONFIRMED off by default, allowlist + HTTP methods (https://learn.chatgpt.com/docs/cloud/internet-access):
```text
By default, Codex blocks internet access during the agent phase. Setup scripts still run with internet access so you can install dependencies. You can enable agent internet access per environment when you need it.
```
```text
- **Off**: Completely blocks internet access.
- **On**: Allows internet access, which you can restrict with a domain allowlist and allowed HTTP methods.
```
```text
- **None**: Use an empty allowlist and specify domains from scratch.
- **Common dependencies**: Use a preset allowlist of domains commonly used for downloading and building dependencies.
- **All (unrestricted)**: Allow all domains.
```
```text
For extra protection, restrict network requests to `GET`, `HEAD`, and `OPTIONS`. Requests using other methods (`POST`, `PUT`, `PATCH`, `DELETE`, and others) are blocked.
```
Current Codex Cloud — different controls (https://learn.chatgpt.com/docs/environments/cloud-environments#connect-to-services):
```text
1. In the environment configuration, choose how much public internet access your
   workflow needs. Turn on **Enable all public internet access** for full public access.
2. To restrict public internet access, turn off **Enable all public internet access**, then allow
   package managers or add specific hosts under **Additional allowed domains**.
```
The **Package managers** preset list is on that page (npm, PyPI, crates.io, Go proxy, Maven/Gradle, GitHub, etc.). Default state of the **Enable all public internet access** toggle in current Codex Cloud: **UNCONFIRMED** (page does not state it). HTTP-method restriction in current Codex Cloud: **ABSENT** (documented only on the Legacy page).

Secrets, current (same page):
```text
| Environment variable | A value a program must read directly          | Passed directly to programs in the environment. |
| Network secret       | A credential sent to a specific HTTPS service | Programs receive a placeholder; the proxy substitutes the real value for allowed destinations. |
```
Secrets, legacy (https://learn.chatgpt.com/docs/environments/cloud-environment):
```text
- They are only available to setup scripts. For security reasons, secrets are removed before the agent phase starts.
```

### 6.4 Setup scripts — CONFIRMED

Legacy (https://learn.chatgpt.com/docs/environments/cloud-environment), configured in `https://chatgpt.com/codex/settings/environments`:
```text
For projects using common package managers (`npm`, `yarn`, `pnpm`, `pip`, `pipenv`, and `poetry`), Codex can automatically install dependencies and tools.
```
```bash
# Install type checker
pip install pyright

# Install dependencies
poetry install --with test
pnpm install
```
```text
Setup scripts run in a separate Bash session from the agent, so commands like
  `export` do not persist into the agent phase.
```
```text
Codex caches container state for up to 12 hours to speed up new chats and follow-ups.
```
Current (https://learn.chatgpt.com/docs/environments/cloud-environments): setup is agent-driven; menu path **Work in** > **Cloud** > **Select environment** > **Create environment** (or **Settings** > **Codex Cloud** > **Environments** > **Create environment**), then **Publish**.
```text
- **Install script:** commands to install dependencies and prepare development assets.
- **Start skill:** instructions to start services and check that they're ready.
```

### 6.5 How it produces a PR — CONFIRMED (human-initiated)
```text
- **Review the work:** Inspect changed files and check results, request follow-up changes, and commit or open a pull request when you're ready.
```
https://learn.chatgpt.com/docs/cloud
```text
Review changes and test results before committing or opening a pull request.
```
https://learn.chatgpt.com/docs/environments/cloud-environments
```text
Codex cloud respects the repository permissions and protections exposed by the
connected source system. Workspace access doesn't bypass those controls.
```
https://learn.chatgpt.com/docs/enterprise/admin-setup
Exact button label for PR creation in the current cloud task UI: UNCONFIRMED (desktop app label **Create pull request** is mentioned on the GitLab page as a "GitHub-style repository control").

### 6.6 Code review in GitHub — CONFIRMED

URL: https://learn.chatgpt.com/docs/third-party/github
```text
1. Connect your GitHub repository to Codex.
2. Go to [Codex settings](https://chatgpt.com/settings/code-review).
3. Choose your repository, then turn on **Automatic review** under **Review code**.
```
```text
To configure automatic reviews, you need a connected GitHub repository and
GitHub push or admin permission for its settings.
```
```text
To enable automatic reviews for your pull requests, turn on **Automatic review**
under **Personal preferences** in [Codex settings](https://chatgpt.com/settings/code-review).
Choose when reviews run with **Review trigger**. This applies to repositories
with code review enabled and doesn't require an `@codex review` comment.
```
```text
Codex posts a review on the pull request, just like a teammate would. In
GitHub, Codex flags only P0 and P1 issues so review comments stay focused on
high-priority risks.
```
One-off focus: `@codex review for issues in the database migration`. Security variant: `@codex security review` ("Security Review, available in research preview").
Review rules: `## Code Review Rules` section in the closest `AGENTS.md`.

**Is it blocking?** The docs do not say the review is a required check or that it blocks merge — **UNCONFIRMED as a gate**. The only relevant statement:
```text
Code review rules guide Codex; they don't replace tests, branch protections, or
required approvals.
```
It "posts a standard GitHub code review"; whether it submits as "Request changes" is not stated. To gate merges the docs point to CI via the GitHub Action ("Gate changes on Codex-driven quality checks as part of your CI pipeline." — https://learn.chatgpt.com/docs/github-action).
Usage accounting (https://learn.chatgpt.com/docs/pricing):
```text
Code Review usage applies only when Codex runs reviews through GitHub, for
example, when you tag `@Codex` for review in a pull request or enable automatic
reviews on your repository.
```
GitLab: "The GitLab code review integration is in beta and is available on all ChatGPT plans." (https://learn.chatgpt.com/docs/third-party/gitlab)

---

## 7. Non-interactive

### 7.1 `codex exec` — CONFIRMED

URL: https://learn.chatgpt.com/docs/non-interactive-mode and flag table at https://learn.chatgpt.com/docs/developer-commands?surface=cli
```text
By default, `codex exec` runs in a read-only sandbox. In automation, set the least permissions needed for the workflow:

- Allow edits: `codex exec --sandbox workspace-write "<task>"`
- Allow broader access: `codex exec --sandbox danger-full-access "<task>"`
```
```text
While `codex exec` runs, Codex streams progress to `stderr` and prints only the final agent message to `stdout`.
```
`codex exec` flags (verbatim keys from the options table):

| Key | Type / default | Description (verbatim) |
|---|---|---|
| `PROMPT` | string | "Initial instruction for the task. Use `-` to pipe the prompt from stdin." |
| `--image, -i` | `path[,path...]` | "Attach images to the first message." |
| `--model, -m` | string | "Override the configured model for this run." |
| `--oss` / `--local-provider` | boolean / `lmstudio \| ollama` | local OSS provider |
| `--sandbox, -s` | `read-only \| workspace-write \| danger-full-access` | "Sandbox policy for model-generated commands. Defaults to configuration." |
| `--profile, -p` | string | "Layer `$CODEX_HOME/profile-name.config.toml` on top of the base user config." |
| `--approve-for-me, --not-so-yolo` | boolean, false | auto-review + `workspace-write` |
| `--dangerously-bypass-approvals-and-sandbox, --yolo` | boolean, false | "Bypass approval prompts and sandboxing. Dangerous—only use inside an isolated runner." |
| `--dangerously-bypass-hook-trust` | boolean, false | hooks without persisted trust |
| `--cd, -C` | path | "Set the workspace root before executing the task." |
| `--worktree` | boolean, false | "Run a new or forked session in a managed Git worktree. ..." |
| `--skip-git-repo-check` | boolean, false | "Allow running outside a Git repository (useful for one-off directories)." |
| `--trust` | boolean, false | "Save project trust for this run and future chats, even with `--ephemeral`. Conflicts with `--ignore-user-config`." |
| `--ephemeral` | boolean, false | "Run without persisting session rollout files to disk." |
| `--ignore-user-config` | boolean, false | "Do not load `$CODEX_HOME/config.toml`. Authentication still uses `CODEX_HOME`." |
| `--ignore-rules` | boolean, false | "Do not load user or project execpolicy `.rules` files for this run." |
| `--output-schema` | path | "Path to a JSON Schema for the model's final response." |
| `--color` | `always \| never \| auto` | ANSI color |
| `--json, --experimental-json` | boolean, false | "Print newline-delimited JSON events instead of formatted text." |
| `--output-last-message, -o` | path | "Write the assistant’s final message to a file." |
| `codex exec resume [SESSION_ID]` | subcommand | `--last`, `--all` |
| `-c, --config` | `key=value` | "Inline configuration override for the non-interactive run (repeatable)." |

`--ask-for-approval` is NOT in the `exec` table (only in global flags). `--full-auto`: removed (see 2.3).
```text
When you enable `--json`, `stdout` becomes a JSON Lines (JSONL) stream ... Event types include `thread.started`, `turn.started`, `turn.completed`, `turn.failed`, `item.*`, and `error`.
```
Auth:
```bash
CODEX_API_KEY=<api-key> codex exec --json "triage open bug reports"
```
```text
Do not set `OPENAI_API_KEY` or `CODEX_API_KEY` as a job-level environment variable in workflows that check out or run repository-controlled code.
```
```text
Codex requires commands to run inside a Git repository to prevent destructive changes. Override this check with `codex exec --skip-git-repo-check` if you're sure the environment is safe.
```
Resume:
```bash
codex exec "review the change for race conditions"
codex exec resume --last "fix the race conditions you found"
```

### 7.2 GitHub Action `openai/codex-action@v1` — CONFIRMED

URL: https://learn.chatgpt.com/docs/github-action ; inputs cross-checked against `action.yml` at the ref the docs use: https://raw.githubusercontent.com/openai/codex-action/v1/action.yml (byte-identical to `main` and to tag `v1.14` at fetch time; repo https://github.com/openai/codex-action ; latest tag seen via GitHub API: `v1.14`).
```text
Use the Codex GitHub Action (`openai/codex-action@v1`) to run Codex in CI/CD jobs, apply patches, or post reviews from a GitHub Actions workflow.
The action installs the Codex CLI, starts the Responses API proxy when you provide an API key, and runs `codex exec` under the permissions you specify.
```
Doc's example workflow (verbatim):
```yaml
name: Codex pull request review
on:
  pull_request:
    types: [opened, synchronize, reopened]

jobs:
  codex:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    outputs:
      final_message: ${{ steps.run_codex.outputs.final-message }}
    steps:
      - uses: actions/checkout@v5
        with:
          ref: refs/pull/${{ github.event.pull_request.number }}/merge
          fetch-depth: 0
          persist-credentials: false

      - name: Run Codex
        id: run_codex
        uses: openai/codex-action@v1
        with:
          openai-api-key: ${{ secrets.OPENAI_API_KEY }}
          prompt-file: .github/codex/prompts/review.md
          output-file: codex-output.md

  post_feedback:
    runs-on: ubuntu-latest
    needs: codex
    if: needs.codex.outputs.final_message != ''
    permissions:
      issues: write
      pull-requests: write
    steps:
      - name: Post Codex feedback
        uses: actions/github-script@v7
        with:
          github-token: ${{ github.token }}
          script: |
            await github.rest.issues.createComment({
              owner: context.repo.owner,
              repo: context.repo.repo,
              issue_number: context.payload.pull_request.number,
              body: process.env.CODEX_FINAL_MESSAGE,
            });
        env:
          CODEX_FINAL_MESSAGE: ${{ needs.codex.outputs.final_message }}
```
Inputs in `action.yml` (verbatim names; all `required: false`): `prompt`, `prompt-file`, `output-file`, `openai-api-key`, `responses-api-endpoint`, `working-directory`, `sandbox`, `permission-profile`, `codex-version`, `codex-args`, `output-schema`, `output-schema-file`, `model`, `effort`, `codex-home`, `safety-strategy` (default `"drop-sudo"`), `codex-user`, `allow-users`, `allow-bots` (default `"false"`), `allow-bot-users`. Output: `final-message`.

Note `action.yml` is ahead of the docs page: it has `permission-profile` and calls `sandbox` legacy:
```text
sandbox: Legacy sandbox mode for Codex. One of `workspace-write`, `read-only` or `danger-full-access`.
  Prefer `permission-profile: ":workspace"` for new workflows. Leave empty to use the legacy
  `workspace-write` fallback unless `permission-profile` is set.
permission-profile: Codex permission profile to select through `default_permissions`, such as `:read-only`,
  `:workspace`, or a named profile defined in `codex-home/config.toml`. Mutually exclusive
  with `sandbox`.
```
Safety strategy (docs page, verbatim):
```text
- `safety-strategy` (default `drop-sudo`) removes `sudo` before running Codex. This is irreversible for the job and protects secrets in memory. On Windows you must set `safety-strategy: unsafe`.
- `unprivileged-user` pairs `safety-strategy: unprivileged-user` with `codex-user` to run Codex as a specific account.
- `read-only` keeps Codex from changing files or using the network, but it still runs with elevated privileges. Don't rely on `read-only` alone to protect secrets.
- `sandbox` limits filesystem and network access within Codex itself. Choose the narrowest option that still lets the task complete.
- `allow-users` and `allow-bots` restrict who can trigger the workflow. By default only users with write access can run the action; ...
```
`action.yml` on `unsafe`: "`unsafe` (NOT RECOMMENDED) Do not try to restrict Codex's privileges at all."
Recommended (docs "Security checklist"):
```text
- Protect your `OPENAI_API_KEY` by keeping `safety-strategy` on `drop-sudo` or moving Codex to an unprivileged user. Never leave the action in `unsafe` mode on multi-tenant runners.
- Run Codex as the last step in a job so later steps don't inherit any unexpected state changes.
- Sanitize prompt inputs from pull requests, commit messages, or issue bodies to avoid prompt injection.
```
Autofix pattern (https://learn.chatgpt.com/docs/non-interactive-mode):
```text
The Codex job below has only `contents: read`. After Codex runs, it only serializes the diff as an artifact. The `open_pr` job receives repository write permissions, but it does not receive `OPENAI_API_KEY`.
```
Extra security guidance: https://github.com/openai/codex-action/blob/main/docs/security.md

---

## 8. Telemetry and admin visibility

### 8.1 `[otel]` — CONFIRMED (off by default)

URL: https://learn.chatgpt.com/docs/agent-approvals-security#monitoring-and-telemetry and https://learn.chatgpt.com/docs/config-file/config-advanced#observability-and-telemetry
```text
Codex supports opt-in monitoring via OpenTelemetry (OTel) ... Telemetry is off by default; enable it explicitly in your configuration.
```
```toml
[otel]
environment = "staging"   # dev | staging | prod
exporter = "none"          # none | otlp-http | otlp-grpc
log_user_prompt = false     # redact prompt text unless policy allows
```
```toml
[otel]
exporter = { otlp-http = {
  endpoint = "https://otel.example.com/v1/logs",
  protocol = "binary",
  headers = { "x-otlp-api-key" = "${OTLP_TOKEN}" }
}}
```
```toml
[otel]
exporter = { otlp-grpc = {
  endpoint = "https://otel.example.com:4317",
  headers = { "x-otlp-meta" = "abc123" }
}}
```
Reference keys (https://learn.chatgpt.com/docs/config-file/config-reference): `otel.environment` (default `dev`), `otel.exporter` (`none | otlp-http | otlp-grpc`), `otel.trace_exporter`, `otel.metrics_exporter`, `otel.headers_helper`, `otel.headers_helper_refresh_interval_ms`, `otel.log_sse_deltas`, `otel.log_user_prompt` ("Opt in to exporting raw user prompts with OpenTelemetry logs."), `otel.log_agent_responses`, `otel.log_guardian_assessments`, `otel.span_attributes`, `otel.tracestate`, `otel.tool_result.max_bytes`.

Events (config-advanced, "What gets emitted"):
```text
- `codex.conversation_starts` (model, reasoning settings, sandbox/approval policy)
- `codex.api_request` (attempt, status/success, duration, and error details)
- `codex.sse_event` (stream event kind, success/failure, duration, plus token counts on `response.completed`)
- `codex.websocket_request` and `codex.websocket_event` (request duration plus per-message kind/success/error)
- `codex.user_prompt` (length; content redacted unless explicitly enabled)
- `codex.agent_response` (final answers from the main agent and spawned subagents when `otel.log_agent_responses = true`)
- `codex.guardian_assessment` (completed automatic approval reviews when `otel.log_guardian_assessments = true`)
- `codex.tool_decision` (approved/denied and whether the decision came from config vs user)
- `codex.tool_result` (duration, success, output snippet)
```
Metrics: `codex.api_request`, `codex.sse_event`, `codex.websocket.request`, `codex.websocket.event`, `codex.tool.call` (each with `.duration_ms` histogram); default tags `auth_mode`, `originator`, `session_source`, `model`, `app.version`.
```text
If a metric includes the `tool` field, it reflects the internal tool used (for example, `apply_patch` or `shell`) and doesn't contain the actual shell command or patch `codex` is trying to apply.
```
Network caveat:
```text
- If you run the CLI with network access turned off, OTel export can't reach your collector. To export, allow network access in `workspace-write` mode for the OTel endpoint, or export from Codex cloud with the collector domain on your approved list.
```
Admin-enforced OTel (https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-opentelemetry-settings):
```toml
[otel]
environment = "prod"
exporter = { otlp-http = { endpoint = "https://otel.example.com/v1/logs", protocol = "binary" } }
log_user_prompt = false
log_agent_responses = false
log_guardian_assessments = false
tool_result = { max_bytes = 256 }
span_attributes = { team = "platform" }
tracestate = { acme = { region = "eu" } }
```
```text
Use `[otel]` in `requirements.toml` to configure log, trace, and metrics
exporters independently for Codex CLI and the macOS desktop app.
```
Separate anonymous product metrics to OpenAI (on by default), opt-out:
```toml
[analytics]
enabled = false
```
```text
By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI.
```

### 8.2 Analytics dashboard / Analytics API / Compliance API — CONFIRMED at "what it is" level; field lists live behind the authenticated Admin API reference

URLs: https://learn.chatgpt.com/docs/enterprise/workspace-analytics , https://learn.chatgpt.com/docs/enterprise/governance , https://learn.chatgpt.com/docs/enterprise/analytics-api , https://learn.chatgpt.com/docs/enterprise/compliance-api , https://learn.chatgpt.com/docs/enterprise/usage-insights
```text
| ChatGPT workspace analytics | Interactive, workspace-wide adoption and engagement reporting | ... |
| Codex analytics             | Interactive reporting focused on Codex adoption and activity  | The authenticated [Codex analytics dashboard](https://admin.openai.com/analytics/codex) |
| Analytics API               | Programmatic, aggregated Codex reporting                      | The [Codex Analytics API reference](https://chatgpt.com/public/admin/api-reference#tag/Codex%20Enterprise%20Analytics) |
| Compliance API              | Audit, security, legal, and investigation records             | The [Admin API reference](https://chatgpt.com/public/admin/api-reference) |
```
What admins see in the dashboard (usage-insights):
```text
The [Admin Console](https://admin.openai.com) includes analytics for ChatGPT Work and Codex. Usage shows activity and consumption. Insights groups usage into categories and tasks. For engineering work, Code review shows review activity and findings.
```
Menu path: **Admin Console** > select workspace > **Analytics > Insights**. Columns named there: "Messages, Credits, and Active users".
Analytics API scopes:
```text
For the unified Daily
Usage Analytics API, use a workspace-scoped Admin key with
`enterprise.analytics.usage.read`. The Codex scope
`codex.enterprise.analytics.read` doesn't grant access to that endpoint.
```
```text
It's not a raw audit-log interface.
```
Help Center (https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan):
```text
Codex Enterprise Analytics is available to Enterprise workspaces with Codex enabled. To use the API, ask a workspace owner or admin to create a workspace-scoped Admin key with the codex.enterprise.analytics.read permission.
In Admin console , select the correct ChatGPT workspace, open Credentials > Admin keys , and set Codex analytics API to Read .
```
Compliance API:
```text
Use the Compliance API for security, legal, governance, and investigation
workflows that require auditable records.
```
```text
2. Use the append-only compliance log stream for ongoing collection.
```
```bash
bash ./download_compliance_files.sh "<workspace_or_org_id>" AUTH_LOG 100 "<after>" > output.jsonl
```
```text
Records appear under the `conversation_message` and `codex_log` event types. Local execution also generates OpenTelemetry (OTel) events, which you can collect by configuring an OTel collector endpoint. ... These sources do not establish a complete record of every local command, file operation, screenshot, approval, or external action.
```
Coverage of local clients (Help Center, same article 11369540):
```text
Codex usage, including local clients such as the CLI and IDE extension as well as web or cloud-delegated usage, is available in the Compliance API . This log surface covers supported Codex clients, separate from cloud-task-specific endpoints.
```
Retention of compliance records (https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security): "Compliance Logs Platform records are available for 30 days."
Exact dashboard metric names / API response fields: **UNCONFIRMED** (docs defer to the authenticated API reference: "The API reference owns current key provisioning, scope requirements, routes, schemas, fields").

---

## 9. Plans (no prices)

Plan names today: **ChatGPT Business** (seat types **Standard** and **Premium**; "Business Premium"), **ChatGPT Enterprise**, **ChatGPT Edu**, plus Healthcare / Teachers. Edu is no longer a single plan: https://learn.chatgpt.com/docs/enterprise/education-plans lists **ChatGPT Edu** ("Credit-based pricing"), **Edu Plus**, **Edu Pro**, **ChatGPT for Teachers**, **ChatGPT for Academic Researchers**; its page does not give a per-plan admin-feature matrix, so SSO/SCIM/RBAC for Edu Plus and Edu Pro specifically are UNCONFIRMED. Rename confirmed:
```text
Is ChatGPT Business the same as ChatGPT Team?
Yes. ChatGPT Team was renamed to ChatGPT Business on August 29, 2025.
```
https://help.openai.com/en/articles/8792828-chatgpt-business-overview

### 9.1 Feature x plan matrix (each cell quoted from source)

Source A = Business vs Enterprise comparison table, https://openai.com/business/pricing/ (reached via https://chatgpt.com/business/pricing/). Rows verbatim:
```text
SAML SSO                       Business: Yes   Enterprise: Yes
Domain verification            Business: Yes   Enterprise: Yes
Admin roles                    Business: Yes   Enterprise: Yes
Admin console                  Business: Yes   Enterprise: Yes
Analytics dashboard            Business: Yes   Enterprise: Yes
Basic user analytics           Business: Yes   Enterprise: Yes
SCIM                           Business: No    Enterprise: Yes
Enterprise Key Management      Business: No    Enterprise: Yes
Role-based access controls     Business: No    Enterprise: Yes
Granular GPT controls & group permissions  Business: No  Enterprise: Yes
Compliance API Logs Platform   Business: No    Enterprise: Yes
IP allowlisting                Business: No    Enterprise: Yes
Data residency in US, EU, UK, JP, CA, KR, SG, IN, AU, UAE  Business: No  Enterprise: Yes
Content is used to train our models   Business: No.   Enterprise: No.
Codex                          Business: Yes   Enterprise: Yes
```
Business card (same page): "Secure workspace with SAML, SSO, and MFA", "Usage analytics and spend controls", "No training on your business data by default". Enterprise card: "Enterprise-level security and controls, including SCIM, EKM, user analytics, domain verification, and role-based access controls"; "Advanced data privacy with custom data retention policies, encryption at rest and in transit, and no training on your business data by default."

Source B = Codex plan feature matrix, https://learn.chatgpt.com/docs/pricing#feature-availability (columns: ChatGPT Plus / ChatGPT Pro / ChatGPT Business / "Enterprise / Education" / API Key). Rows (name verbatim -> business / enterprise+edu / api key):
```text
Codex cloud                                   available / available / unavailable
Codex CLI                                     available / available / available
IDE extension                                 available / available / available
Codex SDK, `codex exec`, and scriptable workflows   available / available / available
Codex access tokens for trusted automation    available / available / unavailable
Worktrees and built-in Git tools              available / available / available
GitHub code review and automatic PR reviews   available / available / unavailable
Slack cloud integration                       available / available / unavailable
Linear cloud integration                      available / available / unavailable
Cloud agent internet access controls          available / available / unavailable
SAML SSO, MFA, and workspace user management  available / available / unavailable
`requirements.toml` managed config            available / available / available
Cloud-managed config policies                 available / available / unavailable
ChatGPT workspace RBAC and custom roles       unavailable / available / unavailable
SCIM, EKM, and domain verification            unavailable / available / unavailable
Enterprise retention and residency controls   unavailable / available / unavailable
No training on API or business data by default  available / available / available
Analytics dashboard                           unavailable / available / unavailable
Analytics API                                 unavailable / available / unavailable
Compliance API and audit logs                 unavailable / available / unavailable
Codex Security for connected GitHub repositories  unavailable / available / unavailable
```
(Plus and Pro: all admin rows `unavailable`; `requirements.toml` managed config `available`.)

Source C = https://learn.chatgpt.com/docs/enterprise/user-lifecycle :
```text
| Directory synchronization through SCIM     | ChatGPT Enterprise, Edu, and Healthcare |
| Custom roles and role-based access control | ChatGPT Enterprise, Edu, Healthcare, and Teachers |
| Codex access tokens                        | ChatGPT Business and Enterprise |
| Codex-only seats                           | Eligible Enterprise and qualifying existing Business workspaces; unavailable to Edu, Teachers, or Healthcare |
```

**Inconsistencies between primary sources (flag in handout):**
- Domain verification for Business: Source A says **Yes**; Source B's combined row "SCIM, EKM, and domain verification" says Business **unavailable**.
- "Analytics dashboard" for Business: Source A **Yes**; Source B **unavailable**. Neither source says which dashboard its row means. My reading (not stated by either page): A is about ChatGPT workspace analytics, B about the Codex analytics dashboard. Supporting quotes: https://openai.com/business-data/ lists for Business "Basic analytics to track model and capability usage across your workspace" and for Enterprise/Edu "User analytics for real-time visibility into adoption, engagement, and usage trends"; Help Center: "Codex Enterprise Analytics is available to Enterprise workspaces with Codex enabled."

### 9.2 Per topic

- **SSO (SAML)**: Business Yes, Enterprise Yes (Source A, B). Edu: covered by Source B column "Enterprise / Education" = available.
- **SCIM**: Enterprise, Edu, Healthcare; not Business (A, B, C).
- **Domain verification**: Enterprise yes; Business conflicting (see above).
- **RBAC / custom roles / groups**: Enterprise, Edu (C; A). "RBAC is available for ChatGPT Enterprise, Edu, Healthcare, and Teachers in all supported countries. Configure RBAC on the web through Workspace settings > Permissions & roles in ChatGPT, or the supported role and permission controls in Admin console ." (https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt). Business has built-in roles only: "Roles to define three types of users: Member, Admin, and Owner" (https://openai.com/business-data/ , "ChatGPT Business & ChatGPT for Teachers features"); Enterprise/Edu: "Role-based access controls to create and assign custom roles by group, and set permissions for ChatGPT Work, Codex, connected tools, workspace agents, and more" (same page). Roles text (https://learn.chatgpt.com/docs/enterprise/roles-and-workspace-permissions): "The **Owner** role manages workspace-wide settings, the **Admin** role manages supported operations and groups, the **Member** role doesn't have administrative rights, and the **Analytics Viewer** role can access workspace analytics." Groups: "Groups can be manually managed or SCIM-synced".
- **Audit logs / Compliance API**: Enterprise & Edu only (A, B). "The Compliance Platform is available to ChatGPT Enterprise and Edu workspaces." (https://help.openai.com/en/articles/9261474-openai-compliance-platform-for-enterprise-and-edu-customers). Same article, Codex-specific: "Changes made through the Codex Policies & Configurations interface are recorded in workspace audit logs. Authorized admins can review this history in Admin Console or retrieve the logs through the Compliance API." and "The Compliance Logs Platform retains data for 30 days." Docs: "For eligible Enterprise and Edu workspaces, the Compliance Logs Platform ..." (https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security).
- **No training by default**: Business, Enterprise, Edu, API. https://openai.com/enterprise-privacy/ :
```text
By default, data from ChatGPT Business, ChatGPT Enterprise, ChatGPT for Healthcare, ChatGPT Edu, ChatGPT for Teachers, and the API Platform (after March 1, 2023) isn’t used for training our models, unless you have explicitly opted in to share your data with us to improve the services.
```
  Codex specifically (https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan): "Your ChatGPT training data controls apply to content processed through Codex, including screenshots taken by Computer Use."
- **Data retention controls**: Enterprise / Edu / Healthcare. https://openai.com/enterprise-privacy/ commitments list: "You control how long your data is retained (ChatGPT Enterprise, ChatGPT for Healthcare, ChatGPT Edu)". Docs (user-lifecycle): "For Enterprise and Edu workspaces, chats, files, and canvas documents follow the configured workspace retention policy. Business workspaces keep chats, files, and canvas documents indefinitely." **Inconsistency:** the Business FAQ on the same enterprise-privacy page says "Your workspace admins can control how long your data is retained." https://openai.com/business-data/ does not settle it: "We offer data retention controls for qualifying organizations to help you stay compliant." / "Qualifying organizations are able to configure how long OpenAI retains business data, including opting for our zero data retention policy in the API platform." Treat Business retention controls as UNCONFIRMED.
- **Zero Data Retention**: an **API-platform** control, not a ChatGPT-plan feature. "OpenAI API [Zero Data Retention] is an API-specific control and doesn't define retention for ChatGPT Work." (https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security). Codex sign-in decides which regime applies (https://learn.chatgpt.com/docs/auth):
```text
- When you sign in with ChatGPT, Codex usage follows your ChatGPT workspace
  permissions, role-based access control (RBAC), and ChatGPT Enterprise
  retention and residency settings.
- With an API key, usage follows your API organization's retention and
  data-sharing settings instead.
```
  ZDR for ChatGPT Enterprise workspaces as a purchasable option: UNCONFIRMED (docs mention "Zero data retention" only as a data-control state that disables safety-monitoring findings/resume, and "Local computer access with Work Cloud does not provide strict zero data retention").
- **Codex availability**: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan :
```text
Codex is included across ChatGPT plans, including Free and Go. Codex Cloud is available to eligible Plus, all Pro tiers, Business, Enterprise, Healthcare, and Education accounts, subject to rollout and workspace settings. It is not included with Free or Go.
```
- **Workspace admin controls for Codex (local vs cloud)**: same Help article:
```text
Managed workspaces can control Codex local use and Codex cloud tasks separately. Codex Local covers the CLI, IDE extension, and desktop workflows, while Codex Cloud covers delegated cloud tasks.
```
```text
Cloud access is off by default for Enterprise workspaces that have not enabled it.
```
  Setting labels (https://learn.chatgpt.com/docs/enterprise/roles-and-workspace-permissions , https://learn.chatgpt.com/docs/enterprise/admin-setup): **Allow members to use Codex locally** (section **Codex Local**) or combined **Allow members to use Codex and Work Locally** (section **Codex and Work Local**); **Use Codex in the cloud**; **Manage workspace environments** ("sits under **Use Codex in the cloud**, requires Cloud access, and is off by default"). "Workspace admins can grant Codex access to specific roles." These labels are documented for Enterprise; exact Business-workspace toggle labels: UNCONFIRMED.
- **GitHub connector**: admin-setup step "2. Install and configure the supported source-system integration. 3. Limit repository access in the source system to the repositories each audience needs." Code Review uses "the ChatGPT Codex connector" (https://learn.chatgpt.com/docs/code-review). Enterprise Linear toggle: "enable **Codex for Linear** in [connector settings](https://chatgpt.com/admin/ca)". A dedicated workspace-admin on/off switch for the GitHub connector: UNCONFIRMED (not on fetched pages). Connector registry: Enterprise only (Source A).
- **Cloud-managed requirements (Agent security)**: Business + Enterprise (Source B "Cloud-managed config policies"; config reference: "For ChatGPT Business and Enterprise users, Codex can also apply cloud-fetched requirements.").
- **Spend controls, Business**: https://help.openai.com/en/articles/20001155-managing-credits-and-spend-controls-in-chatgpt-business
```text
Workspace owners and admins can manage monthly credit usage limits by seat type and per-user overrides. Only workspace owners can purchase credits or manage automatic reload.
```
```text
By default, all seats and users have no limits specified.
```
  Menu path: **Workspace settings > Billing** (also **Admin Console** > Billing); **Automatic reload** with **Minimum balance**, **Target balance**, **Monthly recharge limit**; **Per user override**. The article also mentions "workspace spend limits" ("Workspace Owners should review paid seat assignments, available credits, automatic recharge, alerts, and workspace spend limits together.") but describes no workspace-wide usage cap setting; the only workspace-level number it defines is the automatic-reload **Monthly recharge limit** ("The Monthly recharge limit caps automatic purchases. A seat or member usage limit controls that member’s credit usage."). A hard workspace-wide usage cap for Business: UNCONFIRMED. For Enterprise/Edu, https://openai.com/business-data/ lists "Centralized spend controls to manage Codex and ChatGPT Work usage with workspace defaults, group limits, individual overrides, and review of additional credit requests".
- **Spend controls, Enterprise/Edu**: https://help.openai.com/en/articles/20001001-manage-usage-limits-and-overages-in-chatgpt-enterprise-and-edu
```text
Usage limits  | Monthly limits for individual users, applied through workspace, group, and user levels | Admin Console → Usage limits
Workspace overage limit | Workspace-wide control for additional usage after the shared credit pool is exhausted (relevant for credit-based billing plans) | Admin Console → Billing
Monthly workspace budget (USD) | Workspace-wide cap on metered ChatGPT spending in dollars (relevant for token based billing plans) | Admin Console → Billing
Usage alerts | Notifications at credit or USD spending thresholds | Admin Console → Billing
```
```text
Usage limits are checked in this order: user override, highest applicable group default, then workspace default.
```
  API automation: "Spend Controls API", scopes `chatgpt.enterprise.usage_limit.read` / `chatgpt.enterprise.usage_limit.write`.
  Scope caveat (https://learn.chatgpt.com/docs/enterprise/usage-limits): "They don't cover all Codex usage or govern OpenAI API Platform billing."

---

## 10. API platform side

### 10.1 Project / organization spend limits — CONFIRMED (docs call them "spend limits"; "budget" appears only informally)

URL: https://developers.openai.com/api/docs/guides/spend-limits (platform.openai.com/docs/guides/* now redirects to developers.openai.com/api/docs/guides/*)
```text
Use spend alerts to track monthly API costs. To stop traffic after tracked spend reaches a configured amount, enforce a hard spend limit for your organization or an individual project.
```
```text
When tracked spend reaches
  an applicable hard limit, affected API requests return a `429` error with the
  `organization_spend_limit_exceeded` or `project_spend_limit_exceeded` code.
  Enforcement is not instantaneous, so recorded spend can slightly exceed the
  configured amount.
```
Organization path:
```text
1. Go to [Organization limits](https://platform.openai.com/settings/organization/limits).
2. In **Spend**, select **Edit spend limit**.
3. Enter the **Monthly spend limit**.
4. To make API responses fail after the organization reaches the limit, turn on **Enforce a hard limit**.
```
Project path (https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform):
```text
Select the project, then open Limits .
Set the Monthly spend limit and Alert when spend reaches values.
Turn on Enforce a hard limit if you want to stop API traffic after the tracked limit is reached.
```
```text
A spend limit can monitor spending without stopping requests. Turn on Enforce a hard limit if you want API requests to fail after tracked spending reaches the limit.
```
```text
Creating a project spend limit also creates an alert at 100% of the limit by default.
```
Separate from OpenAI-assigned usage tiers (https://developers.openai.com/api/docs/guides/rate-limits): "OpenAI sets an approved monthly usage limit for each organization. This is separate from the [spend limits] that you can configure for an organization or project." Per-project rate limits: project **Limits** page, "Set a rate limit for each model as needed."

### 10.2 Zero Data Retention eligibility — CONFIRMED

URL: https://developers.openai.com/api/docs/guides/your-data
```text
Your data is your data. As of March 1, 2023, data sent to the OpenAI API is not used to train or improve OpenAI models (unless you explicitly opt in to share data with us).
```
```text
By default, abuse monitoring logs are generated for all API feature usage and retained for up to 30 days, unless longer retention is required by law, or is reasonably necessary to protect our services or any third party from harm.
```
```text
Eligible customers may have their customer content excluded from these abuse monitoring logs, subject to the limitations below, by getting approved for the [Zero Data Retention](#zero-data-retention) or [Modified Abuse Monitoring](#modified-abuse-monitoring) controls. Currently, these controls are subject to prior approval by OpenAI and acceptance of additional requirements. Approved customers may select between Modified Abuse Monitoring or Zero Data Retention for their API Organization or project.
```
```text
Get in touch with our [sales team](https://openai.com/contact-sales) to learn more about these offerings and inquire about eligibility.
```
```text
Once your organization has been approved for data retention controls, you'll see a **Data Retention** tab within [Settings → Organization → Data controls](https://platform.openai.com/settings/organization/data-controls/data-retention).

- **Organization-level controls:** Choose between Zero Data Retention or Modified Abuse Monitoring for your entire organization.
- **Project-level controls:** For each project, select `default` to inherit the organization-level setting, explicitly pick Zero Data Retention or Modified Abuse Monitoring, or select **None** to disable these controls for that project.
```
```text
Additionally, Zero Data Retention changes some endpoint behavior: the `store` parameter for `/v1/responses` and `v1/chat/completions` will always be treated as `false`, even if the request attempts to set the value to `true`.
```
Endpoint eligibility (same page table): `/v1/chat/completions`, `/v1/responses` = "Yes, see below for limitations"; `/v1/embeddings` = Yes; `/v1/assistants`, `/v1/threads`, `/v1/vector_stores`, `/v1/files`, `/v1/fine_tuning/jobs`, `/v1/batches`, `/v1/evals` = No.
Corporate summary (https://openai.com/enterprise-privacy/): "You can also request zero data retention (ZDR) for eligible endpoints if you have a qualifying use-case."

---

## UNCONFIRMED / changed vs expectation

### Changed vs the question's wording (confirmed in current docs)
1. **Docs domain moved**: `developers.openai.com/codex/*` -> 308 -> `learn.chatgpt.com/docs/*`. `platform.openai.com/docs/guides/*` -> `developers.openai.com/api/docs/guides/*`. `chatgpt.com/business/pricing` -> `openai.com/business/pricing/`.
2. **Naming**: "Codex app" is now Codex inside the **ChatGPT desktop app**; admin policy UI is **Admin Console > Agent security** ("replaces Policies & Configuration"); Slack trigger is `@ChatGPT` (not `@Codex`); plan is **ChatGPT Business** (Team renamed 2025-08-29) with **Standard / Premium** seats.
3. **`--full-auto` removed**: "`--full-auto` is no longer supported." Replacements: `--sandbox workspace-write` or `--approve-for-me` (alias `--not-so-yolo`).
4. **`approval_policy = "untrusted"` retired** ("can prevent either client from starting"); `on-failure` deprecated. Valid: `on-request | never | { granular = {...} }`. `--ask-for-approval` accepts only `on-request | never`. `untrusted` survives only as a value in `allowed_approval_policies` and as `[projects."<path>"] trust_level = "untrusted"`.
5. **Profiles**: `[profiles.<name>]` and `profile = "..."` no longer read (Codex 0.134.0+). Now `~/.codex/<name>.config.toml` + `--profile <name>`.
6. **Permission profiles** (`default_permissions = ":workspace"`, `[permissions.<name>]`, `allowed_permission_profiles`) are the preferred model; `sandbox_mode` / `allowed_sandbox_modes` still documented but called legacy in the admin docs.
7. **Auto-review** exists: `approvals_reviewer = "auto_review"`, admin `allowed_approvals_reviewers`.
8. **CLI has worktrees**: `--worktree` flag (`codex`, `codex exec`, `codex fork`, `codex exec fork`) and `/worktree` slash command.
9. **`managed_config.toml` is labelled legacy**; cloud **Defaults** (`config.toml`) + **Requirements** (`requirements.toml`) in Agent security are current.
10. **Codex Cloud split**: current = VM + published environments + "Enable all public internet access" / "Additional allowed domains" / network secrets; **Legacy** = container, `universal` image, setup/maintenance scripts, Off/On + domain allowlist + HTTP-method restriction. Legacy still backs Code Review, GitHub and Linear integrations and is slated for deprecation.
11. **`codex mcp-server` removed**: "The `codex mcp-server` command and standalone `codex-mcp-server` binary have been removed. Use the Codex app server instead."
12. **GitHub Action** `action.yml` adds `permission-profile` and calls `sandbox` "Legacy sandbox mode"; the docs page still lists only `sandbox`.
13. API docs use "**spend limits**" (monthly, org + project, optional hard limit -> HTTP 429), not "budgets".

### ABSENT (looked for, not in the current docs)
- `--full-auto`: removed ("no longer supported").
- `approval_policy = "untrusted"` as a selectable value: retired.
- `[profiles.<name>]` tables and the `profile = "..."` selector: no longer read.
- `codex mcp-server`: removed.
- `@codex <task>` (non-review) in **GitHub** PRs/issues: not on the current GitHub integration page; documented only for GitLab merge requests. Whether it still works on GitHub is therefore UNCONFIRMED.
- HTTP-method restriction for agent internet access in **current** Codex Cloud: documented only on the Legacy page.

### UNCONFIRMED (not stated on fetched primary pages)
- File name/schema of the desktop app's local-environment config inside `<repo>/.codex/`.
- Default state of public internet access in **current** Codex Cloud environments (Legacy: off by default, confirmed).
- Whether Codex GitHub code review blocks merges / can be a required check (docs only say rules "don't replace tests, branch protections, or required approvals").
- Exact PR-creation button label in the current cloud task UI.
- Cloud-fetched requirements for **Edu** (docs name "ChatGPT Business and Enterprise"; the pricing matrix groups "Enterprise / Education").
- Exact metrics/fields of the Codex analytics dashboard, Analytics API and Compliance API (docs defer to the authenticated Admin API reference at chatgpt.com/public/admin/api-reference, not fetched).
- Business-plan data-retention controls (enterprise-privacy Business FAQ says admins can control retention; user-lifecycle doc says Business keeps data indefinitely; pricing lists custom retention as Enterprise).
- Domain verification on Business (openai.com/business/pricing: Yes; Codex pricing matrix combined row: unavailable).
- ZDR as an option for ChatGPT Enterprise workspaces / Codex-with-ChatGPT-sign-in (ZDR is documented as an API Platform control requiring OpenAI approval).
- Exact Business-workspace labels for enabling/disabling Codex local vs cloud, and a dedicated admin switch for the GitHub connector.
- A hard workspace-level usage cap for Business beyond the automatic-reload **Monthly recharge limit**.
- Admin features (SSO, SCIM, RBAC, Compliance API) for **Edu Plus** and **Edu Pro** specifically.

### Fetch anomalies
- `https://developers.openai.com/llms.txt` returned content titled "# Cursor Documentation" (cursor.com links) at fetch time; not used.
- chatgpt.com/pricing renders only the Individual tab server-side; Business/Enterprise rows were taken from openai.com/business/pricing/.
- Section 2.6 `prefix_rule` snippet: indentation normalised and one explanatory comment block dropped; all code tokens are verbatim.
