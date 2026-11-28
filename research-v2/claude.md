# Claude / Claude Code facts, verified against primary Anthropic docs

Fetched 2026-11-28. Sources: code.claude.com/docs (the `.md` form of each page), platform.claude.com/docs, support.claude.com, claude.com/pricing, github.com/anthropics/*.
Convention: text in code fences and inside «…» or "…" is copied verbatim from the page named in the `URL:` line that follows (the docs' `theme={null}` fence attribute is dropped; markdown link targets are sometimes cut off after the link text). Unmarked lines and my own tables are condensed paraphrase: in them only backticked strings are verbatim. Lines marked `NOTE:` are my reading. Raw page copies: `raw/*.md` (code.claude.com pages), `raw/x_*.txt` (support, pricing, platform, GitHub originals), `raw/t_*.txt` (text extracted from the HTML ones). Other subfolders of `raw/` belong to other agents.

---

## 1. Git worktrees

**Built-in flag: yes.**

```bash
claude --worktree feature-auth
```

Q: «Pass `--worktree` or `-w` with a name to create a worktree and start Claude in it. By default, the worktree is created under `.claude/worktrees/<name>/` at your repository root, on a new branch named `worktree-<name>`:»
Q: «If you omit the name, Claude generates one such as `bright-running-fox`.»
Q: «Add `.claude/worktrees/` to your `.gitignore` so worktree contents don't appear as untracked files in your main checkout.»
URL: https://code.claude.com/docs/en/worktrees

CLI reference row (flag names): `--worktree`, `-w`; related: `--tmux` ("Create a tmux session for the worktree. Requires `--worktree`."), example `claude -w feature-auth --tmux`.
URL: https://code.claude.com/docs/en/cli-reference

Branch from a PR/MR:

```bash
claude --worktree "#1234"
```

Q: «Claude Code fetches that change's head commit from `origin` and creates the worktree at `.claude/worktrees/pr-<number>`.»
URL: https://code.claude.com/docs/en/worktrees#branch-from-a-pull-request

**Base branch** (setting `worktree.baseRef`, values `"fresh"` default / `"head"`):

```json
{
  "worktree": {
    "baseRef": "head"
  }
}
```

Q: «You can't set `worktree.baseRef` to a branch name.»
URL: https://code.claude.com/docs/en/worktrees#choose-the-base-branch

**Cleanup (interactive exit):**

Q: «**The worktree is clean**: for an unnamed session, Claude removes the worktree and its branch automatically.»
Q: «**The worktree has work in it**: Claude prompts you to keep or remove the worktree.»
Q: «Non-interactive runs with `-p` have no exit prompt, so Claude doesn't clean up their worktrees»
Q: «To remove one, run `git worktree remove`; if git refuses because the worktree is locked, run `git worktree unlock` on it first.»
URL: https://code.claude.com/docs/en/worktrees#clean-up-worktrees

Subagent / background worktrees: a periodic sweep removes them once older than `cleanupPeriodDays`; a worktree that still holds work (changed or untracked files, unpushed commits) is left in place.
URL: https://code.claude.com/docs/en/worktrees#clean-up-subagent-and-background-session-worktrees

**Resume:** `claude --worktree <name> --resume <session-id>`
URL: https://code.claude.com/docs/en/worktrees#resume-a-worktree-session

**Subagent isolation** (`.claude/agents/` frontmatter):

```markdown
---
name: refactorer
description: Applies mechanical refactors across many files
isolation: worktree
---

Apply the requested refactor across every affected file, then run the tests
and report the results.
```

Q: «Ask Claude to "use worktrees for your agents", or make the isolation permanent for a [custom subagent]»
Q: «Subagent worktrees use the same [base branch](#choose-the-base-branch) as `--worktree`, so they branch from your repository's default branch unless `worktree.baseRef` is set to `"head"`.»
URL: https://code.claude.com/docs/en/worktrees#isolate-subagents-with-worktrees
Frontmatter field list includes `isolation`: https://code.claude.com/docs/en/sub-agents#supported-frontmatter-fields

**`.worktreeinclude`** (project root, `.gitignore` syntax):

```text
.env
.env.local
config/secrets.json
```

Q: «Only files that match a pattern and are also gitignored are copied, so tracked files are never duplicated.»
Q: «This applies to every worktree Claude Code creates with git: `--worktree` worktrees, [subagent worktrees](#isolate-subagents-with-worktrees), and parallel sessions in the [desktop app]»
URL: https://code.claude.com/docs/en/worktrees#copy-gitignored-files-into-worktrees

**WorktreeCreate / WorktreeRemove hooks** (for non-git VCS; replaces the git logic):

```json
{
  "hooks": {
    "WorktreeCreate": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash -c 'NAME=$(jq -r .name); DIR=\"$HOME/.claude/worktrees/$NAME\"; svn checkout https://svn.example.com/repo/trunk \"$DIR\" >&2 && echo \"$DIR\"'"
          }
        ]
      }
    ]
  }
}
```

Q: «Because the hook replaces the default git behavior, [`.worktreeinclude`](#copy-gitignored-files-into-worktrees) is not processed when you use `--worktree`.»
URL: https://code.claude.com/docs/en/worktrees#non-git-version-control
Hook reference: https://code.claude.com/docs/en/hooks#worktreecreate , https://code.claude.com/docs/en/hooks#worktreeremove

**Isolation enforcement** (what a worktree session is blocked from): four checks named "File edits", "Command working directory", "Git redirects", "Command shape".
Q: «None of them tracks which files a shell command writes, so a command that writes into the main checkout without running git there, such as `cp` or a shell redirect, isn't refused by them.»
URL: https://code.claude.com/docs/en/worktrees#how-claude-code-enforces-isolation

**Parallel-session guidance:**

Q: «Run the same command with a different name in a second terminal to start an isolated parallel session.»
URL: https://code.claude.com/docs/en/common-workflows#run-parallel-sessions-with-worktrees

Q: «Claude Code has five ways to work on several tasks at once: [subagents](https://code.claude.com/docs/en/sub-agents.md), [agent view](https://code.claude.com/docs/en/agent-view.md), [agent teams](https://code.claude.com/docs/en/agent-teams.md), [dynamic workflows](https://code.claude.com/docs/en/workflows.md), and [projects](https://code.claude.com/docs/en/claude-projects.md).»
Q: «Agent teams don't isolate teammates in worktrees»
Q: «Running several sessions or subagents at once multiplies token usage.»
URL: https://code.claude.com/docs/en/agents

Background sessions: `claude --bg "investigate the flaky test"` (flag `--bg`, `--background`), monitor with `claude agents` ("Research preview"); `/batch` splits "one large change into 5 to 30 worktree-isolated subagents".
URL: https://code.claude.com/docs/en/cli-reference , https://code.claude.com/docs/en/agents
NOTE: the `agent-view` page itself was not fetched; only what `agents` and `cli-reference` say about it is quoted.

---

## 2. Settings and policy

### 2.1 Settings files and precedence

| Scope | File |
| :- | :- |
| User | `~/.claude/settings.json` |
| Shared project | `.claude/settings.json` |
| Project local | `.claude/settings.local.json` |
| Managed | `managed-settings.json` and other managed sources |

Q: «Settings precedence, highest first: managed settings, command line, project local, shared project, user.»
Q: «Environment variables aren't a level in this stack.»
URL: https://code.claude.com/docs/en/settings#settings-precedence

Command-line level = `--settings <file-or-json>`.

### 2.2 `managed-settings.json` paths per OS

Q: «* **macOS**: `/Library/Application Support/ClaudeCode/managed-settings.json`»
Q: «* **Linux and WSL**: `/etc/claude-code/managed-settings.json`»
Q: «* **Windows**: `C:\Program Files\ClaudeCode\managed-settings.json`»
Q: «Claude Code doesn't read the legacy Windows path `C:\ProgramData\ClaudeCode\managed-settings.json`.»
URL: https://code.claude.com/docs/en/managed-settings

Drop-in directory: `managed-settings.d/` next to the file; "Claude Code merges `managed-settings.json` first, then every `*.json` file in the directory in alphabetical order." (e.g. `10-telemetry.json`, `20-security.json`).
URL: https://code.claude.com/docs/en/managed-settings#split-a-file-based-policy-across-teams

Verify: run `/status`; the `Setting sources` line shows `Enterprise managed settings (file)`.

### 2.3 MDM / plist / registry

Q: «**macOS configuration profile**: the `com.anthropic.claudecode` managed preferences domain.»
Q: «**Windows HKLM registry**: the JSON as a `REG_SZ` or `REG_EXPAND_SZ` value named `Settings` under `HKLM\SOFTWARE\Policies\ClaudeCode`.»
Q: «**Windows HKCU registry**: the same `Settings` value under `HKCU\SOFTWARE\Policies\ClaudeCode`.»
URL: https://code.claude.com/docs/en/managed-settings#where-each-mechanism-stores-the-policy

MDM templates (Jamf, Iru, Intune, Group Policy): https://github.com/anthropics/claude-code/tree/main/examples/mdm

### 2.4 Server-managed settings (admin console delivery)

Menu path: **Organization settings > Claude Code > Managed settings** (https://claude.ai/admin-settings/claude-code)

Q: «Server-managed settings are available for [Claude for Teams]»
Requirements, verbatim:
- "Claude for Teams or Claude for Enterprise plan"
- "The Owner or Primary Owner role in your Claude organization, to view and edit the configuration"
- "Network access to `api.anthropic.com`"

Q: «On a Team plan, settings apply uniformly to all users in the organization.»
Q: «On an Enterprise plan, you can give each group of members its own configuration instead of one organization-wide configuration.»
Fetch cadence: "Fetched at startup and polled hourly" (delivery mechanism table, managed-settings page).
URL: https://code.claude.com/docs/en/server-managed-settings

Limits worth knowing:
- Q: "An API key from the [Claude Console](https://platform.claude.com) belongs to the Console organization it was created in, which is a separate organization from your claude.ai Team or Enterprise organization." -> console-configured settings do not reach a CI job on a Console API key; use `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`) or a managed settings file on the runner.
- Q: "Neither keys returned by an [`apiKeyHelper`](https://code.claude.com/docs/en/settings-reference#apikeyhelper) script nor [Workload Identity Federation]"
- Hooks and some `env` variables delivered server-side trigger a "security approval dialog"; "If a user rejects the settings, Claude Code exits."
- Cloud sessions in Anthropic-hosted environments only get policy from server-managed settings (device MDM/file is not read there).
URL: https://code.claude.com/docs/en/server-managed-settings#platform-availability , https://code.claude.com/docs/en/server-managed-settings#security-approval-dialogs , https://code.claude.com/docs/en/managed-settings#where-and-when-a-policy-applies

### 2.5 Precedence inside the managed tier

Order (admin-setup table): Server-managed = Highest; plist / registry policy = High; File-based managed = Medium; Windows user registry (`HKCU`) = Lowest.
Key `managedSourcesBehavior`: Q: "**`"first-wins"`, the default**: Claude Code uses the highest-ranked source that delivers at least one policy key and ignores the rest rather than merging them"
URL: https://code.claude.com/docs/en/admin-setup#decide-how-settings-reach-devices , https://code.claude.com/docs/en/managed-settings#how-claude-code-combines-managed-sources

### 2.6 Permission rules

Keys: `permissions.allow`, `permissions.ask`, `permissions.deny`.
Q: «Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity doesn't change the order.»
Q: «Permission rules follow the format `Tool` or `Tool(specifier)`.»
Q: «Permission rules are enforced by Claude Code, not by the model.»
URL: https://code.claude.com/docs/en/permissions

Project example from the docs (`.claude/settings.json`, permissions part only, verbatim keys and values):

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run *)"
    ],
    "ask": [
      "Bash(git push *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)"
    ]
  }
}
```

URL: https://code.claude.com/docs/en/settings-example
NOTE: the fence above is the `permissions` block cut out of a larger example on that page (the page's file continues with `hooks`, etc.).

Wildcards:
Q: «The `:*` suffix is an equivalent way to write a trailing wildcard, so `Bash(ls:*)` matches the same commands as `Bash(ls *)`.»
Q: «The `:*` form is only recognized at the end of a pattern.»
Rule table rows: `Bash(npm run build)` = exact command; `Bash(npm run *)` matches `npm run build`, `npm run test --watch`, `npm run`; does not match `npm install`.
Q: «A push written another way, such as `git -C . push`, isn't matched»
URL: https://code.claude.com/docs/en/permissions#wildcard-patterns

Read deny rules: Q: "add a `Read` deny rule for its path, such as `Read(./.env)` or `Read(./secrets/**)`" and "If your project has a `.claudeignore` file, it has no effect, so move its entries into `Read` deny rules."
URL: https://code.claude.com/docs/en/permissions#read-and-edit
Caveat from settings-example: "`Read(./.env)` on its own stops the file tools and commands that name the file, such as `cat .env`, but not [`grep -r` run over the directory]".

UI: `/permissions`.

### 2.7 Permission modes, plan mode

Mode values: `default` (alias `manual`), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`.
URL: https://code.claude.com/docs/en/permission-modes#available-modes

```json
{
  "permissions": {
    "defaultMode": "default"
  }
}
```

Plan mode:

```bash
claude --permission-mode plan
```

Q: «Enter plan mode by pressing `Shift+Tab` or prefixing a single prompt with `/plan`.»
Q: «To make plan mode the default for a project's terminal sessions, set `defaultMode` to `plan` in `.claude/settings.json`»
URL: https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode

Lockdown keys:
- `permissions.disableBypassPermissionsMode`: Q: "Administrators can block this mode by setting `permissions.disableBypassPermissionsMode` to `"disable"` in [managed settings]". Also: "`disableBypassPermissionsMode` is typically placed in managed settings to enforce organizational policy, but it works from any scope."
- `permissions.disableAutoMode` = `"disable"` removes auto mode. Q: "on Team and Enterprise, auto mode is available by default."
- `allowManagedPermissionRulesOnly`: "Makes managed settings the only settings source of permission rules."
- `allowManagedHooksOnly`: "Your user, project, local, and plugin hooks are blocked. Hooks from plugins force-enabled in managed settings `enabledPlugins` are exempt"
- Q: "Deny rules block in every mode, including `bypassPermissions`."
URL: https://code.claude.com/docs/en/permission-modes , https://code.claude.com/docs/en/permissions#managed-settings , https://code.claude.com/docs/en/managed-settings#keys-only-a-managed-source-can-set , https://code.claude.com/docs/en/hooks#hook-locations

### 2.8 Minimal managed-settings.json

Docs' own minimal example, verbatim:

```json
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

URL: https://code.claude.com/docs/en/managed-settings#deploy-a-managed-settings-file

Extended example, ASSEMBLED by me only from keys and values confirmed on the pages cited in sections 2, 3, 4, 6 (not a verbatim docs block; validated as JSON):

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)"
    ],
    "disableBypassPermissionsMode": "disable"
  },
  "allowManagedPermissionRulesOnly": true,
  "allowManagedHooksOnly": true,
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" }
  ],
  "allowManagedMcpServersOnly": true,
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "network": {
      "allowedDomains": [
        "registry.npmjs.org",
        "github.com"
      ],
      "allowManagedDomainsOnly": true
    }
  },
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317"
  }
}
```

Caveats to carry with it (all from the docs):
- `allowManagedPermissionRulesOnly: true` with no managed `allow` rules means developers' own allow rules and `--allowedTools` are ignored (docs: "makes Claude Code ignore permission rules from user, project, and local files and from `--allowedTools`").
- `allowManagedHooksOnly: true` blocks all user/project/plugin hooks, so repo-level `PostToolUse` lint hooks (section 5) stop running unless delivered via managed settings.
- `sandbox.failIfUnavailable: true` makes Claude Code exit at startup on native Windows.
- An `allowedMcpServers` list with only `serverUrl` entries plus `allowManagedMcpServersOnly` blocks every user-added stdio server (docs comment: "User-added servers that don't match don't load, including").
- A fuller official example (adds `forceLoginMethod`, `forceLoginOrgUUID`, `availableModels`, `enforceAvailableModels`, `strictKnownMarketplaces`, `requiredMinimumVersion`, `cleanupPeriodDays`, `companyAnnouncements`): https://code.claude.com/docs/en/settings-example#an-organizations-managed-settings

---

## 3. MCP governance

Three mechanisms (page "Choose a pattern" table): `managed-mcp.json` (fixed set, exclusive), `managedMcpServers` (managed setting, provides servers alongside users' own), `allowedMcpServers` / `deniedMcpServers` (filter).
URL: https://code.claude.com/docs/en/managed-mcp

**`managed-mcp.json` paths:**

| Platform | Path |
| :- | :- |
| macOS | `/Library/Application Support/ClaudeCode/managed-mcp.json` |
| Linux and WSL | `/etc/claude-code/managed-mcp.json` |
| Windows | `C:\Program Files\ClaudeCode\managed-mcp.json` |

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "sentry": {
      "type": "http",
      "url": "https://mcp.sentry.dev/mcp"
    },
    "company-internal": {
      "type": "stdio",
      "command": "/usr/local/bin/company-mcp-server",
      "args": ["--config", "/etc/company/mcp-config.json"],
      "env": {
        "COMPANY_API_URL": "https://internal.example.com"
      }
    }
  }
}
```

Q: «Users can't add, modify, or use any other MCP servers, including plugin-provided servers and servers passed with the [`--mcp-config` CLI flag]»
Q: «`managed-mcp.json` is a standalone file, so it cannot be delivered through [server-managed settings]»
URL: https://code.claude.com/docs/en/managed-mcp#exclusive-control-with-managed-mcp-json

Disable MCP entirely:

```json
{
  "mcpServers": {}
}
```

URL: https://code.claude.com/docs/en/managed-mcp#disable-mcp-entirely

**Allowlist / denylist.** Entry keys: `serverUrl` (remote, exact or `*` wildcards), `serverCommand` (exact command + args, stdio), `serverName` (exact label, no wildcards).

```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" },
    { "serverUrl": "https://mcp.sentry.dev/*" },
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "."] },
    { "serverCommand": ["python", "/usr/local/bin/approved-server.py"] },
    { "serverUrl": "https://mcp.example.com/*" },
    { "serverUrl": "https://*.internal.example.com/*" }
  ],
  "deniedMcpServers": [
    { "serverName": "dangerous-server" },
    { "serverCommand": ["npx", "-y", "unapproved-package"] },
    { "serverUrl": "https://*.untrusted.example.com/*" }
  ]
}
```

Semantics:
- `allowedMcpServers`: unset = "All servers allowed"; `[]` = "No servers allowed, apart from [those that skip the allowlist check]"; populated = only matching.
- `deniedMcpServers`: Q: "A server that matches any denylist entry, by URL, command, or name, is blocked. Nothing overrides a denylist match."
- Q: "Without `allowManagedMcpServersOnly`, allowlists from every settings scope merge, including a user's own `~/.claude/settings.json`, so a user can broaden what your allowlist permits. Denylists merge from every scope regardless."
- Q: "Allowlists and denylists filter which configured servers are allowed to load. They aren't a registry"
URL: https://code.claude.com/docs/en/managed-mcp#policy-based-control-with-allowlists-and-denylists

**`allowManagedMcpServersOnly` exists:**

```json
{
  "allowManagedMcpServersOnly": true,
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" },
    { "serverUrl": "https://*.internal.example.com/*" }
  ]
}
```

Q: «When `allowManagedMcpServersOnly` is `true`, allowlists from user, project, and local settings are ignored. The denylist still merges from every settings scope, so users can always block servers for themselves.»
Q: «`allowManagedMcpServersOnly` is separate from `allowManagedPermissionRulesOnly`, which locks down [permission rules](https://code.claude.com/docs/en/permissions.md#managed-settings) only. Setting that flag does not enforce the MCP allowlist.»
URL: https://code.claude.com/docs/en/managed-mcp#restrict-the-allowlist-to-managed-settings-only

Also: `managedMcpServers` ("Requires Claude Code v2.1.259 or later", `http` and `sse` servers only); `strictPluginOnlyCustomization` with `mcp`; Q: "Claude Code doesn't have a built-in MCP server registry that users can browse and install from."

---

## 4. Sandboxing

Q: «The sandbox runs on macOS, Linux, and WSL2. On native Windows, Claude Code runs commands unsandboxed.»
Q: «The sandbox covers shell commands only. Claude's file tools, MCP servers, and hooks [run outside it]»
Q: «The sandbox is off by default.»
Q: «* **macOS**: sandboxing uses the built-in Seatbelt framework, so you can go straight to the steps»
Linux/WSL2: relies on `bubblewrap` and `socat`.
Built on `@anthropic-ai/sandbox-runtime` (https://github.com/anthropics/sandbox-runtime).
URL: https://code.claude.com/docs/en/sandboxing

Command: `/sandbox` (panel tabs: **Mode**, **Overrides**, **Config**; modes "auto-allow" or "regular permissions"; selection saved to `.claude/settings.local.json`).

One-session form:

```bash
claude --settings '{"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}}'
```

Filesystem:

```json
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "allowWrite": ["~/.kube", "/tmp/build"]
    }
  }
}
```

```json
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

Org enforcement:

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false
  }
}
```

URL: https://code.claude.com/docs/en/sandboxing#enforce-sandboxing-with-managed-settings

Network block as it appears in the official org example:

```json
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "network": {
      "allowedDomains": [
        "registry.npmjs.org",
        "github.com"
      ],
      "allowManagedDomainsOnly": true
    }
  },
```

URL: https://code.claude.com/docs/en/settings-example#an-organizations-managed-settings

Key names confirmed in the settings reference index: `sandbox.enabled`, `sandbox.failIfUnavailable`, `sandbox.allowUnsandboxedCommands`, `sandbox.autoAllowBashIfSandboxed`, `sandbox.excludedCommands`, `sandbox.credentials`, `sandbox.filesystem.allowWrite`, `sandbox.filesystem.denyWrite`, `sandbox.filesystem.denyRead`, `sandbox.filesystem.allowRead`, `sandbox.filesystem.allowManagedReadPathsOnly`, `sandbox.network.allowedDomains`, `sandbox.network.deniedDomains`, `sandbox.network.allowManagedDomainsOnly`, `sandbox.network.strictAllowlist`, `sandbox.network.httpProxyPort`, `sandbox.network.socksProxyPort`.
URL: https://code.claude.com/docs/en/settings-reference

Limits stated by the docs:
- Default read policy: "Most of the machine, including credential files such as `~/.ssh` and `~/.aws/credentials`" (change with `filesystem.denyRead`, `credentials`).
- Network: "No direct route out. Connections go through a proxy on your machine that checks each host against your allowed domains, which start empty."
- Q: "The built-in proxy enforces the allowlist based on the requested hostname and, by default, does not terminate or inspect TLS traffic."
- Whole-process isolation: "run the Claude Code process itself in a [container, virtual machine, or the sandbox runtime]" (https://code.claude.com/docs/en/sandbox-environments).

**Dev container**

Feature install (`.devcontainer/devcontainer.json`):

```json
{
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {}
  }
}
```

Policy inside the image:

```dockerfile
RUN mkdir -p /etc/claude-code
COPY managed-settings.json /etc/claude-code/managed-settings.json
```

Q: «Because the Dockerfile lives in the repository, anyone with write access can change or remove this step.»
Q: «The reference container includes an [`init-firewall.sh`](https://github.com/anthropics/claude-code/blob/main/.devcontainer/init-firewall.sh) script that limits outbound traffic to the destinations the script allows.»
Q: «the reference adds the `NET_ADMIN` and `NET_RAW` capabilities through `runArgs`»
Q: «It is provided as a working example rather than a maintained base image»
Q: «The CLI rejects this flag when launched as root, so confirm `remoteUser` is set to a non-root account.» (about `--dangerously-skip-permissions`)
URL: https://code.claude.com/docs/en/devcontainer

Reference files: https://github.com/anthropics/claude-code/tree/main/.devcontainer (`devcontainer.json`, `Dockerfile`, `init-firewall.sh`).
From `devcontainer.json` on `main` today: `"runArgs": ["--cap-add=NET_ADMIN", "--cap-add=NET_RAW"]`, `"remoteUser": "node"`, `"postStartCommand": "sudo /usr/local/bin/init-firewall.sh"`.
From `init-firewall.sh` on `main` today: GitHub IP ranges from `https://api.github.com/meta` plus resolved domains `registry.npmjs.org`, `api.anthropic.com`, `sentry.io`, `statsig.com`, `marketplace.visualstudio.com`, `vscode.blob.core.windows.net`, `update.code.visualstudio.com`; `iptables -P OUTPUT DROP`; final rule `iptables -A OUTPUT -j REJECT --reject-with icmp-admin-prohibited`.
URL: https://github.com/anthropics/claude-code/blob/main/.devcontainer/init-firewall.sh

---

## 5. Hooks

Where configured:

| Location | Scope |
| :- | :- |
| `~/.claude/settings.json` | All your projects |
| `.claude/settings.json` | Single project |
| `.claude/settings.local.json` | Single project |
| Managed policy settings | Organization-wide |
| Plugin `hooks/hooks.json` | When plugin is enabled |
| Skill frontmatter / Subagent frontmatter | component-scoped |

Three nesting levels: hook event -> matcher group -> hook handlers. Handler `type` values: `"command"`, `"http"`, `"mcp_tool"`, `"prompt"`, `"agent"`.
Q: «Hook entries merge across settings levels rather than replacing each other»
UI: `/hooks` menu.
URL: https://code.claude.com/docs/en/hooks#configuration

Event names (section headings of the hooks reference, in page order): `SessionStart`, `Setup`, `InstructionsLoaded`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `MessageDisplay`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `PermissionDenied`, `Notification`, `SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `Stop`, `StopFailure`, `TeammateIdle`, `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`, `PreCompact`, `PostCompact`, `PreModelSwitch`, `PostModelSwitch`, `SessionEnd`, `Elicitation`, `ElicitationResult`.
URL: https://code.claude.com/docs/en/hooks#hook-events

**PostToolUse linter after Edit/Write** (docs: "This example runs a linting script only when Claude writes or edits a file:"):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/lint-check.sh"
          }
        ]
      }
    ]
  }
}
```

URL: https://code.claude.com/docs/en/hooks#matcher-patterns

Formatter variant (hooks guide, "Add this to `.claude/settings.json` in your project root"):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\""
          }
        ]
      }
    ]
  }
}
```

URL: https://code.claude.com/docs/en/hooks-guide#auto-format-code-after-edits

Feedback to the model: Q: "Claude never sees stderr from a hook that exits 0." and "To surface a warning to Claude from a `PostToolUse` or `PostToolUseFailure` hook, exit 2 instead"
Interaction with permissions: Q: "PreToolUse hook decisions don't bypass permission rules."
URL: https://code.claude.com/docs/en/hooks#exit-code-output , https://code.claude.com/docs/en/permissions#extend-permissions-with-hooks

---

## 6. Monitoring (OpenTelemetry)

```bash
# 1. Enable telemetry
export CLAUDE_CODE_ENABLE_TELEMETRY=1

# 2. Choose exporters (both are optional - configure only what you need)
export OTEL_METRICS_EXPORTER=otlp       # Options: otlp, prometheus, console, none
export OTEL_LOGS_EXPORTER=otlp          # Options: otlp, console, none

# 3. Configure OTLP endpoint (for OTLP exporter)
export OTEL_EXPORTER_OTLP_PROTOCOL=grpc
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317

# 4. Set authentication (if required)
export OTEL_EXPORTER_OTLP_HEADERS="Authorization=Bearer your-token"

# 5. For debugging: reduce export intervals, and reset them for production use
export OTEL_METRIC_EXPORT_INTERVAL=10000  # 10 seconds (default: 60000ms)
export OTEL_LOGS_EXPORT_INTERVAL=5000     # 5 seconds (default: 5000ms)

# 6. Run Claude Code
claude
```

URL: https://code.claude.com/docs/en/monitoring-usage#quick-start

**Admins can push via managed settings `env`: yes.**

```json
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://collector.example.com:4317",
    "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=Bearer example-token"
  }
}
```

Q: «Administrators can configure OpenTelemetry settings for all users through the [managed settings file]»
Q: «Set them in managed settings, or have each developer set them in their shell or `~/.claude/settings.json`.»
Q: «When you set an `OTEL_EXPORTER_OTLP_*` variable in managed settings, Claude Code removes conflicting developer-set variables at startup and logs a warning in the debug log.»
Q: «A developer's setting can still disable a signal or switch it to the console exporter, so set the selectors in managed settings too if you need them locked.»
Q: «Claude Code doesn't pass `OTEL_*` environment variables to the subprocesses it spawns, including the Bash tool, hooks, MCP servers, and language servers.»
URL: https://code.claude.com/docs/en/monitoring-usage#administrator-configuration
NOTE: a repository's `.claude/settings.json` cannot set the exporter variables (docs: "Claude Code ignores the [OpenTelemetry exporter variables]... in a repository's `.claude/settings.json` and `.claude/settings.local.json`"). When delivered through server-managed settings, some `env` variables go through the user approval dialog (section 2.4).

Other variables in the config table: `OTEL_EXPORTER_OTLP_METRICS_ENDPOINT`, `OTEL_EXPORTER_OTLP_LOGS_ENDPOINT`, `OTEL_EXPORTER_OTLP_METRICS_PROTOCOL`, `OTEL_EXPORTER_OTLP_LOGS_PROTOCOL`, `OTEL_EXPORTER_OTLP_METRICS_HEADERS`, `OTEL_EXPORTER_OTLP_LOGS_HEADERS`, `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_MANAGED_SETTINGS`, `OTEL_LOG_RAW_API_BODIES`, `OTEL_RESOURCE_INCLUDE_HOST`, `OTEL_EXPORTER_OTLP_METRICS_TEMPORALITY_PREFERENCE`, `OTEL_TRACES_EXPORTER` (beta). Prompt content is off by default: `OTEL_LOG_USER_PROMPTS` "Enable logging of user prompt content (default: disabled)".

**Metrics (complete table from the docs):**

| Metric Name | Description | Unit |
| - | - | - |
| `claude_code.session.count` | Count of sessions started | none |
| `claude_code.lines_of_code.count` | Count of lines of code modified | none |
| `claude_code.pull_request.count` | Number of pull requests created | none |
| `claude_code.commit.count` | Number of git commits created | none |
| `claude_code.cost.usage` | Cost of the Claude Code session | USD |
| `claude_code.token.usage` | Number of tokens used | tokens |
| `claude_code.code_edit_tool.decision` | Count of code editing tool permission decisions | none |
| `claude_code.active_time.total` | Total active time | s |

URL: https://code.claude.com/docs/en/monitoring-usage#metrics

**Event names (all `**Event Name**` entries on the page):** `claude_code.user_prompt`, `claude_code.assistant_response`, `claude_code.tool_result`, `claude_code.api_request`, `claude_code.api_error`, `claude_code.api_refusal`, `claude_code.api_request_body`, `claude_code.api_response_body`, `claude_code.tool_decision`, `claude_code.safety_event`, `claude_code.permission_mode_changed`, `claude_code.auth`, `claude_code.mcp_server_connection`, `claude_code.internal_error`, `claude_code.plugin_installed`, `claude_code.plugin_loaded`, `claude_code.skill_activated`, `claude_code.at_mention`, `claude_code.api_retries_exhausted`, `claude_code.hook_registered`, `claude_code.hook_execution_start`, `claude_code.hook_execution_complete`, `claude_code.hook_plugin_metrics`, `claude_code.compaction`, `claude_code.subagent_completed`, `claude_code.feedback_survey`, `claude_code.retention_sweep`, `claude_code.managed_settings_resolved`.
URL: https://code.claude.com/docs/en/monitoring-usage#events

Smoke test: Q: "check your backend for the `claude_code.session.count` metric, which Claude Code emits when a session starts."
Cost caveat: by default cost figures are computed at list price; `modelPricing` managed setting adjusts reporting (https://code.claude.com/docs/en/costs#report-spend-at-your-contracted-rates).

---

## 7. Plans (Team, Enterprise)

Pricing page (link only, no prices here): https://claude.com/pricing
Plan articles: https://support.claude.com/en/articles/9266767-what-is-the-team-plan , https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan
Claude Code feature-by-plan table: https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan

**Seat model today**
- Team: "Standard seats" and "Premium seats"; Q: "Claude Code is included with every Team plan seat. Premium seats offer more usage for team members with heavier workloads." Team "support up to 150 seats", "require a minimum of two members".
- Enterprise: Q: "For Enterprise plans, Claude Code is included with the single Enterprise seat on new and self-serve plans. On older Enterprise plans, Claude Code is available on Chat + Claude Code seats (usage-based billing) and Premium seats (seat-based billing)."
- Enterprise billing: Q: "the seat fee covers access only, and all usage is billed separately at API rates."
URL: https://support.claude.com/en/articles/11845131-use-claude-code-with-your-team-or-enterprise-plan , https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan

**Matrix, claude.com/pricing "Security and administration" table (columns: Team | Enterprise (self-serve) | Enterprise (sales-assisted))**

| Row label on pricing page | Team | Ent self-serve | Ent sales-assisted |
| - | - | - | - |
| Single sign-on (SSO) | Yes | Yes | Yes |
| Domain verification | Yes | Yes | Yes |
| Restrict org creation | Yes | Yes | Yes |
| Migrate accounts using your domains | No | Yes | Yes |
| Usage analytics | Yes | Yes | Yes |
| Domain capture | No | Yes | Yes |
| Role-based access | No | Yes | Yes |
| System for Cross-domain Identity Management (SCIM) | No | Yes | Yes |
| Audit logs | No | Yes | Yes |
| Compliance API | No | Yes | Yes |
| Custom data retention controls | No | Yes | Yes |
| Spend controls | Yes | Yes | Yes |
| Model training | None by default | None by default | None by default |

URL: https://claude.com/pricing
NOTE: table reconstructed from the page's rendered text (label followed by three cells); cell order assumed to follow the header order shown.

**Per feature**

- **SSO**: Q: "Single sign-on is available for Team plans, Enterprise plans, and Console organizations." Protocols: the article lists SAML guides ("Okta SAML", "Entra ID SAML (formerly Azure AD)", "Google SAML", "OneLogin SAML", "JumpCloud SAML", "Duo SAML") and mentions OpenID Connect: "X.509 signing certificate (SAML) or client secret (OpenID Connect)". Menu: claude.ai/admin-settings/organization, Authentication section, "Setup SSO".
  URL: https://support.claude.com/en/articles/13132885-setting-up-single-sign-on-sso
- **JIT vs SCIM**: Q: "JIT provisioning is available for Team plans, Enterprise plans, and Console organizations. SCIM provisioning is available for Enterprise and Console organizations only." and "SCIM is not available for Team plans or Console organizations joined to a Team plan's parent organization."
  URL: https://support.claude.com/en/articles/13133195-set-up-jit-or-scim-provisioning
- **Domain capture / claiming**: Q: "Domain claiming is supported on Claude Enterprise plans only." and "Team plans can verify a domain and block new personal accounts from being created, but admins can't claim or migrate existing accounts."
  URL: https://support.claude.com/en/articles/14625619-claim-and-migrate-accounts-on-your-domain
- **Audit logs**: Q: "Audit logs are available for Enterprise organizations only." Export: "Organization settings > Data and Privacy" -> "Export logs"; "all audit logs for the organization within the past 180 days". "Audit log events are available in the Compliance API."
  URL: https://support.claude.com/en/articles/9970975-access-audit-logs
  Claude Code settings changes: Q: "Audit log events for settings changes are available through the compliance API or audit log export. Contact your Anthropic account team for access." (https://code.claude.com/docs/en/server-managed-settings#audit-logging)
- **Compliance API**: Q: "The Compliance API is available to Enterprise plan organizations and to Claude Platform customers in Claude chats." Enabled by Primary Owner at "Organization settings > API".
  URL: https://support.claude.com/en/articles/13015708-access-the-compliance-api ; reference https://platform.claude.com/docs/en/api/compliance
- **Roles / groups**: Q: "Custom roles are available for Enterprise plan organizations." (Organization settings > Roles). Q: "Groups and group spend limits are available for Enterprise plan organizations." (Organization settings > Groups; groups "created manually or synced automatically from your identity provider via SCIM").
  URL: https://support.claude.com/en/articles/13930452 , https://support.claude.com/en/articles/13799932-manage-groups-and-group-spend-limits-on-enterprise-plans
- **Spend limits (Team, seat-based Enterprise)**: seat allowance is the default ceiling; past it requires usage credits. Menu: "Organization settings > Usage", toggle "Turn on usage credits", then "Set a monthly spend limit to apply organization-wide."
  Q: "Spend limits for individual members aren't available to every Team organization."
  Q: "If you're on an Enterprise plan, you can also set spend limits at the group level."
  URL: https://support.claude.com/en/articles/12005970-manage-usage-credits-for-team-and-seat-based-enterprise-plans
  Claude Code docs wording: usage credits, then «set spend limits at the organization, group, or individual member level.» (https://code.claude.com/docs/en/costs#claude-for-teams-and-enterprise)
- **Spend limits (usage-based Enterprise)**: Q: "Admins can set spend limits at the organization and individual user levels to manage costs." Menu "Organization settings > Usage".
  URL: https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan , https://support.claude.com/en/articles/11526368-how-am-i-billed-for-my-enterprise-plan
- **Usage analytics dashboard for Claude Code**: https://claude.ai/analytics/claude-code , "Admins and Owners can view the dashboard." Contents, verbatim:
  - "**Usage metrics**: lines of code accepted, suggestion accept rate, daily active users and sessions"
  - "**Contribution metrics**: PRs and lines of code shipped with Claude Code assistance, with [GitHub integration]"
  - "**Leaderboard**: top contributors ranked by Claude Code usage"
  - "**Data export**: download contribution data as CSV for custom reporting"
  Contribution metrics: "in public beta", need the GitHub app (github.com/apps/claude) and the toggles at claude.ai/admin-settings/claude-code; "not available for organizations with [Zero Data Retention]". Per-user tokens/cost: OpenTelemetry or the spend report CSV. Q: "On the Enterprise plan, the [Claude Enterprise Analytics API]... The API is not available on the Teams plan."
  URL: https://code.claude.com/docs/en/analytics
  Org-wide analytics (Settings > Analytics), spend report CSV fields (`total_requests`, `total_prompt_tokens`, `total_completion_tokens`, `total_net_spend_usd`, `total_gross_spend_usd`): https://support.claude.com/en/articles/12883420-view-usage-analytics-for-team-and-enterprise-plans . Access: "Usage analytics are available to Team plan Owners and Primary Owners, and Enterprise plan Owners, Primary Owners, and Admins. Enterprise Admins can view all analytics except Spend."
- **Data training (commercial)**: Q: "**Commercial users**: (Team and Enterprise plans, API, 3rd-party platforms, and Claude Gov) maintain existing policies: Anthropic does not train generative models using code or prompts sent to Claude Code under commercial terms, unless the customer has chosen to provide their data to us for model improvement"
  Retention: "**Commercial users (Team, Enterprise, and API)**:" "Standard: 30-day retention period". Local transcripts: plaintext under `~/.claude/projects/` for 30 days by default, `cleanupPeriodDays`.
  URL: https://code.claude.com/docs/en/data-usage
- **Zero Data Retention**: Q: "Zero Data Retention (ZDR) for Claude Code is available to qualified accounts on Claude for Enterprise." Q: "ZDR is not included in the standard Claude for Enterprise plan and cannot be enabled from your admin settings. It is available to qualified accounts and requires separate enablement by Anthropic." How: contact sales / account team. "ZDR is enabled on a per-organization basis." Disabled under ZDR (table): cloud sessions, Claude Tag, Artifacts in Claude Code, Claude Docs, `/feedback`, Remote Control; Code Review is also unavailable under ZDR. Pin logins with `forceLoginMethod` and `forceLoginOrgUUID`.
  URL: https://code.claude.com/docs/en/zero-data-retention
- **Claude Code admin features by plan** (feature-availability table, Team | Enterprise): Code Review ✓ ✓; Analytics dashboard and contribution metrics ✓ ✓; Enterprise Analytics API ✗ ✓; Server-managed settings ✓ ✓; SSO ✓ ✓; SCIM ✗ ✓; Compliance API ✗ ✓; Zero Data Retention ✗ ✓ (footnote 7: "Not included in the standard Enterprise plan."); Cloud sessions ✓ ✓ (footnote 6: "On Enterprise, requires a premium seat or a Chat + Claude Code seat."); Remote Control "Admin-enabled".
  URL: https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan

---

## 8. Spend controls on the Claude Console (API)

Q: «API organizations manage Claude Code spend through [workspaces](https://platform.claude.com/docs/en/build-with-claude/workspaces).»
URL: https://code.claude.com/docs/en/costs#claude-console

Where set, verbatim:
Q: «**Spend limits:** Cap monthly spending for a workspace. To set these, go to [Spend limits in the Claude Console](https://platform.claude.com/settings/spend-limits) (`platform.claude.com/settings/spend-limits`). Under **Workspace limits**, select the workspace from the dropdown menu. Then click **Set limit** or **Adjust limit** next to **Monthly spend limit**.»
Q: «**Rate limits:** Limit requests per minute, input tokens per minute, or output tokens per minute. To set these, go to [Rate limits in the Claude Console](https://platform.claude.com/usage/limits), select the workspace from the **Workspace** dropdown menu, and click **Edit** next to a model.»
Q: «Workspace limits can keep a workspace below your organization’s limits, but they can’t raise those limits:»
URL: https://platform.claude.com/docs/en/manage-claude/workspaces#setting-workspace-limits

Claude Code workspace: created automatically on first Console sign-in to Claude Code; Q: "It is the only workspace that supports per-user monthly spend limits." ; "You cannot create keys in it manually from the Console."
URL: https://platform.claude.com/docs/en/manage-claude/workspaces#claude-code-workspace

Seeing spend: Console Cost page https://platform.claude.com/cost ; Claude Code dashboard https://platform.claude.com/claude-code (needs the UsageView permission; shows "Lines of code accepted", "Suggestion accept rate", "Active users" and "Sessions", "Spend"); Claude Code Analytics API https://platform.claude.com/docs/en/build-with-claude/claude-code-analytics-api (Admin API key).
URL: https://code.claude.com/docs/en/analytics#access-analytics-for-api-customers

Per-run cap in headless mode: `--max-budget-usd` ("print mode only"; checked against a "client-side cost estimate").
URL: https://code.claude.com/docs/en/cli-reference

---

## 9. Claude Code GitHub Actions and code review

**Action:** `anthropics/claude-code-action@v1`. Repo: https://github.com/anthropics/claude-code-action . GitHub `releases/latest` returns tag `v1`; newest numbered tag seen today is `v1.0.290`.
**Install:** `/install-github-app` (github.com only; "you need admin access to the repository"); manual: install https://github.com/apps/claude , add secret, copy `examples/claude.yml`.
**Secrets -> inputs:** `ANTHROPIC_API_KEY` -> `anthropic_api_key`; `CLAUDE_CODE_OAUTH_TOKEN` -> `claude_code_oauth_token` (token from `claude setup-token`; "available on Pro, Max, Ultra, Team, and Enterprise plans").
URL: https://code.claude.com/docs/en/github-actions

**Minimal workflow, verbatim from the docs page ("Respond to @claude mentions"):**

```yaml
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

Q: «`id-token: write`: required for the Claude Code GitHub Action's default GitHub App authentication»
Q: «`actions: read`: lets Claude read CI results on PRs»
URL: https://code.claude.com/docs/en/github-actions#respond-to-claude-mentions

**Triggers**
- Interactive mode (no `prompt`): trigger phrase "`@claude` by default, in an issue or pull request comment, in a pull request review, or in the body or title of a newly opened issue".
- Automation mode (`prompt` set): runs on any GitHub event incl. `schedule`; "By default, results appear in the workflow run log rather than a comment."
- Issue assignment / label: inputs `assignee_trigger` ("The assignee username that triggers the action (e.g. @claude). Only used for issue assignment") and `label_trigger` ("The label name that triggers the action when applied to an issue (e.g. "claude")."). These two are in the action repo's `docs/usage.md`, not on the code.claude.com page. The repo's `examples/claude.yml` on `main` uses `on: issues: types: [opened, assigned]` and `pull_request_review: types: [submitted]` in addition to the two comment events.
- Who can trigger: triggering user needs write access (override `allowed_non_write_users` + own `github_token`); bots rejected unless listed in `allowed_bots`.
URL: https://code.claude.com/docs/en/github-actions#interactive-and-automation-modes , https://github.com/anthropics/claude-code-action/blob/main/docs/usage.md , https://github.com/anthropics/claude-code-action/blob/main/examples/claude.yml

**Key inputs (docs table):** `prompt`, `claude_args`, `anthropic_api_key`, `claude_code_oauth_token`, `github_token`, `plugin_marketplaces`, `plugins`, `settings`, `trigger_phrase`, `use_bedrock`, `use_vertex`, `use_foundry`.
More in repo `docs/usage.md`: `track_progress`, `use_sticky_comment`, `base_branch`, `branch_prefix`, `allowed_bots`, `allowed_non_write_users`, `allow_fork_prs`, `restrict_untrusted_prs`, `use_commit_signing`, `additional_permissions`, workload identity federation inputs (`anthropic_federation_rule_id`, `anthropic_organization_id`, ...).
**Deprecated inputs** (repo table): `mode`, `direct_prompt`, `override_prompt`, `custom_instructions`, `max_turns`, `model`, `fallback_model`, `allowed_tools`, `disallowed_tools`, `mcp_config`. Replacement for `allowed_tools`: "Use `claude_args: "--allowedTools Edit,Read,Write"`".

```yaml
claude_args: "--max-turns 5 --model claude-sonnet-5 --mcp-config /path/to/config.json"
```

URL: https://code.claude.com/docs/en/github-actions#pass-cli-arguments

**Scheduled workflow, verbatim:**

```yaml
name: Daily Report
on:
  schedule:
    - cron: "0 9 * * *"
jobs:
  report:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      issues: read
      id-token: write
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "Generate a summary of yesterday's commits and open issues"
          claude_args: |
            --model claude-opus-5-5
            --allowedTools "mcp__github__list_commits,mcp__github__list_issues"
```

**PR review via the action (plugin `code-review`), verbatim:**

```yaml
name: Code Review
on:
  pull_request:
    types: [opened, synchronize, ready_for_review, reopened]
jobs:
  review:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: read
      issues: read
      id-token: write
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          plugin_marketplaces: "https://github.com/anthropics/claude-plugins-official.git"
          plugins: "code-review@claude-plugins-official"
          prompt: "/code-review:code-review --comment ${{ github.repository }}/pull/${{ github.event.pull_request.number }}"
          claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'
```

Q: «**`--comment`**: Claude posts its review on the pull request, as an inline comment on each issue it finds or as one summary comment when it finds none. Without it, Claude posts nothing, and you read the findings in the workflow run log.»
URL: https://code.claude.com/docs/en/github-actions#run-a-skill
NOTE: nothing on that page says this workflow fails the job on findings; it posts comments.

**Review offerings: four separate things**

1. **Code Review (managed service)**. Plans: "[Team and Enterprise]". Hosts: GitHub (incl. GitHub Enterprise Server). Enabled by an Owner at **Organization settings > Claude Ship** (https://claude.ai/admin-settings/claude-code#code-review), switch under **Review**, plus the Claude GitHub App; "you don't add workflow files to your repositories". Per-repo "Review runs": "Once after PR creation", "After every push", "Manual (@claude review)". Review levels: Quick / Standard / Deep. Customise with `REVIEW.md` and `CLAUDE.md`. Not available with ZDR, HIPAA configuration, or CMEK.
   Output and blocking:
   Q: "Findings arrive as inline comments on the lines concerned, ranked by [severity](https://code.claude.com/docs/en/code-review-pull-requests.md#severity-levels), with a summary and a check run on the pull request. By itself, a review doesn't approve or block the pull request."
   Q: "**A check run**: named **Claude Code Review**, with the findings listed in its [details](https://code.claude.com/docs/en/code-review-pull-requests.md#check-run-output). The check run doesn't conclude as a failure."
   Q: "The check run concludes as neutral, or as skipped after some pushes that change no files"
   Q: "It never concludes as a failure, so a finished review doesn't fail a required check."
   Severities: 🔴 Important, 🟡 Nit, 🟣 Pre-existing.
   Related, same admin page: PR Steward (https://code.claude.com/docs/en/pr-steward) and Claude Approvals (https://code.claude.com/docs/en/approvals), where (paraphrase) a review's result counts toward approvals in a repository whose Claude Approvals policy file uses it.
   URL: https://code.claude.com/docs/en/code-review , https://code.claude.com/docs/en/code-review-setup , https://code.claude.com/docs/en/code-review-pull-requests
2. **`/code-review` (local command)**. Q: "The command works on any plan." Q: "`/review` is an alias of `/code-review`." Flags: `--fix`, `--comment` («posts the findings on a GitHub pull request as inline comments», and on a GitLab merge request as a single note).
   URL: https://code.claude.com/docs/en/code-review-local
   Also **Ultrareview** (cloud sandbox, started from Claude Code): https://code.claude.com/docs/en/ultrareview
3. **`/security-review` (built-in command)**: "Analyze the changes on your current branch for security vulnerabilities."
   URL: https://code.claude.com/docs/en/commands
   **Claude Security plugin** CI job: Q: "On a pull request, the plugin's GitHub Actions job scans the change, posts a review and suggested fixes, and can block the merge." Needs API access or a third-party provider ("it can't sign in with a paid plan").
   URL: https://code.claude.com/docs/en/claude-security#scan-pull-requests-in-github-actions
4. **`anthropics/claude-code-security-review` action**: README quick start uses `anthropics/claude-code-security-review@main` with inputs `comment-pr: true`, `claude-api-key`; workflow permissions `pull-requests: write`, `contents: read`. "**PR Comments**: Automatically comments on PRs with security findings". README warns: "This action is not hardened against prompt injection attacks and should only be used to review trusted PRs."
   URL: https://github.com/anthropics/claude-code-security-review
   NOTE: the README excerpt read does not state whether the job fails on findings: UNCONFIRMED for blocking behaviour.

---

## 10. Cloud sessions, scheduled tasks, background agents

**Cloud sessions ("Claude Code on the web")**
Q: «A cloud session is a Claude Code session that runs on cloud infrastructure. By default it runs on infrastructure Anthropic manages, or on your organization's [self-hosted environment](https://code.claude.com/docs/en/self-hosted-environments) when routed there.»
Q: «Cloud sessions are available on Pro, Max, Ultra, and Team plans, and for Enterprise users with premium seats or Chat + Claude Code seats.»
Start from: browser `claude.ai/code`, mobile app **Code** tab, Desktop app (**Cloud** environment), terminal, cloud scheduled tasks.

```bash
claude --cloud "Fix the authentication bug in src/auth/login.ts"
```

Q: «The older `--remote` spelling still works as a deprecated alias for `--cloud`.»
Q: «The cloud VM clones your current directory's GitHub remote at your current branch, not your local checkout, so push first if you have local commits.»
Q: «`--cloud` creates cloud sessions. `--remote-control` is unrelated»
Sandbox: Q: "By default, a cloud session runs its shell commands and file edits in an isolated, Anthropic-managed VM."
Credentials: "git credentials and signing keys stay outside the sandbox, and a proxy authenticates on the session's behalf with scoped credentials."
Platform: cloning and PR creation "require GitHub"; GitHub Enterprise Server "supported for Team and Enterprise plans".
Auto-fix PRs: `/autofix-pr`, or **Auto-fix** toggle in the session's **Changes** card; needs the Claude GitHub App.
Org switch: Owners enable/disable cloud sessions org-wide at https://claude.ai/admin-settings/claude-code ; "Cloud sessions have no per-device managed settings key."
URL: https://code.claude.com/docs/en/claude-code-on-the-web , https://code.claude.com/docs/en/managed-settings#keys-only-a-managed-source-can-set

**Network access levels (per environment)**

| Level | Outbound connections |
| :- | :- |
| **None** | No outbound network access through the session's network |
| **Limited** | default allowlist of package registries, GitHub, and cloud SDKs while **Allow package managers** is checked, plus listed domains |
| **Full** | Any domain |

Q: «A new environment starts at **Limited** with **Allow package managers** checked»
Still reachable at any level: GitHub (separate proxy), enabled MCP connectors, network-secret hosts, and "The Anthropic API, for Claude Code's own requests, even at **None**".
URL: https://code.claude.com/docs/en/cloud-environments#network-access
NOTE: the Limited row is abridged; the first and third rows are verbatim.

**Cloud scheduled tasks (formerly "routines")**
Q: «A cloud scheduled task, formerly a routine, is a saved Claude Code configuration: a prompt, one or more repositories, and a set of [connectors](https://code.claude.com/docs/en/mcp.md), packaged once and run automatically.»
Q: «Scheduled tasks are in research preview. Behavior, limits, and the API surface may change.»
Q: «Scheduled tasks are available on Pro, Max, Ultra, Team, and Enterprise plans. Create and manage them at [claude.ai/code/routines](https://claude.ai/code/routines), or from the CLI with `/schedule`.»
Triggers: **Schedule** (presets or cron; "Expressions that run more often than once per hour are rejected."), **API** (HTTP POST to the task's endpoint with a bearer token), **GitHub** (repository events, e.g. `pull_request.opened`).

```text
/schedule tomorrow at 9am, summarize yesterday's merged PRs
```

Q: «The command is also available under the alias `/routines`.»
Ownership: Q: "Scheduled tasks belong to your individual claude.ai account. They are not shared with teammates" ; "Commits and pull requests carry your GitHub user".
Permission mode: runs use auto mode by default (comparison table in scheduled-tasks, row "Permission prompts", Cloud column: Auto mode «by default»).
Admin off-switch: "**Scheduled tasks (Was Routines)** or **Routines** toggle at [**Organization settings > Capabilities > Remote sessions**](https://claude.ai/admin-settings/capabilities)".
Limits: scheduled runs "100 per hour" per account.
URL: https://code.claude.com/docs/en/routines

**Three scheduling options** (Cloud / Desktop / `/loop`): cloud "Requires machine on: No", min interval "1 hour"; Desktop scheduled tasks and `/loop` run on your machine; `/loop` needs an open session, min interval "1 minute".
URL: https://code.claude.com/docs/en/scheduled-tasks#compare-scheduling-options

**Local background agents**: `claude --bg "..."` and `claude agents` (agent view, "Research preview"); see section 1.
URL: https://code.claude.com/docs/en/cli-reference , https://code.claude.com/docs/en/agents

---

## 11. AGENTS.md

**Read natively: yes, since v2.1.277, but only when no CLAUDE.md is present (default).**

Q: «Claude Code can read [`AGENTS.md`](https://code.claude.com/docs/en/glossary#agents-md) as your project instructions, so a repository already set up for other coding agents works without adding a `CLAUDE.md`, an import, or a setting.»

| Your repository has | Claude reads |
| :- | :- |
| An `AGENTS.md`, and no `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it | Your `AGENTS.md` |
| An `AGENTS.md` and a `CLAUDE.md` or `CLAUDE.local.md` in your working directory or above it | Your `CLAUDE.md` files only |
| A `CLAUDE.md` that already [imports `AGENTS.md`](#share-one-file-with-other-coding-tools) | Your `CLAUDE.md`, with `AGENTS.md` included through the import |

Q: «Reading `AGENTS.md` directly requires Claude Code v2.1.277 or later.»
Q: «**Not read**: `AGENTS.local.md`, `AGENTS.override.md`, or anything under a `.agents/` directory»
URL: https://code.claude.com/docs/en/memory#agents-md

Setting ("Project instructions" in `/config`): values `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md`, `managed-only`.

```json
{
  "pluginConfigs": {
    "cc-plugin-agents-md@builtin": {
      "options": { "instructionFiles": "claude-md-and-agents-md" }
    }
  }
}
```

Q: «Claude Code reads the entry from `~/.claude/settings.json`, a `--settings` file, or [managed settings](https://code.claude.com/docs/en/managed-settings.md), and ignores it in project and local settings files.»
URL: https://code.claude.com/docs/en/memory#choose-which-instruction-files-load

Import form (still documented, for repos that also have a `CLAUDE.md`, or for older versions):

```markdown
@AGENTS.md

## Claude Code

Use plan mode for changes under `src/billing/`.
```

```bash
ln -s AGENTS.md CLAUDE.md
```

Q: «if you or anyone who clones the repository works on Windows, use the `@AGENTS.md` import instead.»
URL: https://code.claude.com/docs/en/memory#share-one-file-with-other-coding-tools

---

## 12. Headless mode

```bash
claude -p "Find and fix the bug in auth.py" --allowedTools "Read,Edit,Bash"
```

Q: «Add the `-p` (or `--print`) flag to any `claude` command to run it non-interactively.»
URL: https://code.claude.com/docs/en/headless

CLI reference rows (flag | docs example):

| Flag | Example from the CLI reference |
| - | - |
| `--print`, `-p` | `claude -p "query"` |
| `--allowedTools`, `--allowed-tools` | `"Bash(git log *)" "Bash(git diff *)" "Read"` |
| `--disallowedTools`, `--disallowed-tools` | `"Bash(git log *)" "Bash(git diff *)" "Edit"` |
| `--tools` | `"Bash,Edit,Read"` |
| `--max-turns` | `claude -p --max-turns 3 "query"` |
| `--max-budget-usd` | print mode only |
| `--output-format` | `claude -p "query" --output-format json` |
| `--permission-mode` | accepts `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`, `manual` |
| `--bare` | `claude --bare -p "query"` |
| `--json-schema` | print mode only |
| `--dangerously-skip-permissions` | "Equivalent to `--permission-mode bypassPermissions`" |

Q: «Limit the number of agentic turns (print mode only). No limit by default.»
Q: «Specify output format for print mode (options: `text`, `json`, `stream-json`)»
Q: «Tools that execute without prompting for permission» (`--allowedTools`) ; «To restrict which tools are available, use `--tools` instead.»
URL: https://code.claude.com/docs/en/cli-reference

More examples from the headless page:

```bash
claude -p "Run the test suite and fix any failures" \
  --allowedTools "Bash,Read,Edit"
```

```bash
claude -p "Look at my staged changes and create an appropriate commit" \
  --allowedTools "Bash(git diff *),Bash(git log *),Bash(git status *),Bash(git commit *)"
```

```bash
claude -p "Apply the lint fixes" --permission-mode acceptEdits
```

```bash
claude --bare -p "Summarize README.md" --allowedTools "Read"
```

Q: «The space before `*` is important: without it, `Bash(git diff*)` would also match `git diff-index`.»
CI baseline: `dontAsk` mode = "Locked-down CI and scripts" (anything that would prompt is denied).
Bare mode: "Claude Code never reads OAuth credentials or the system keychain", so it needs `ANTHROPIC_API_KEY` or `apiKeyHelper`.
URL: https://code.claude.com/docs/en/headless , https://code.claude.com/docs/en/permission-modes#available-modes

---

## UNCONFIRMED / changed vs expectation

**Changed vs what the task expected**

1. `Bash(npm run test:*)`: the docs now write the space form, `Bash(npm run *)`. The `:*` suffix is still accepted but only as a trailing wildcard ("only recognized at the end of a pattern"). The action repo's `examples/claude.yml` still shows `Bash(npm run test:*)` in a comment.
2. `--remote` is "Deprecated alias for `--cloud`". Use `claude --cloud "..."`.
3. "Routines" are now "cloud scheduled tasks"; the old name survives in `claude.ai/code/routines`, the `/routines` alias, and the API. Still "research preview".
4. Action input `allowed_tools` is deprecated; use `claude_args` with `--allowedTools`. Same for `max_turns`, `model`, `mcp_config`, `custom_instructions`, `direct_prompt`, `mode`.
5. `AGENTS.md` is read natively from Claude Code v2.1.277, but by default only when there is no `CLAUDE.md` / `CLAUDE.local.md` in the working directory or above. `@AGENTS.md` import remains the documented way when both files exist.
6. `managed-mcp.json` cannot be delivered through server-managed settings (file only); `allowedMcpServers` / `deniedMcpServers` / `managedMcpServers` can.
7. Enterprise is now a single seat with usage billed at API rates; "Standard/Premium" on Enterprise and "Chat / Chat + Claude Code" are legacy seat types. Team keeps Standard and Premium seats, and every Team seat includes Claude Code.
8. Server-managed settings are on Team as well as Enterprise; per-group configurations are Enterprise only.
9. Managed Code Review is enabled under **Organization settings > Claude Ship** and its check run never fails (neutral). New neighbours: PR Steward, Claude Approvals, Ultrareview.
10. Hook handler types are now five (`command`, `http`, `mcp_tool`, `prompt`, `agent`) and the event list is much longer than PreToolUse/PostToolUse/Stop (34 headings).
11. Consumer plan names now include "Ultra" ("Ultra is the new name for the Max 20x plan, and Max is the new name for Max 5x").
12. Legacy Windows path `C:\ProgramData\ClaudeCode\managed-settings.json` is no longer read; current path is `C:\Program Files\ClaudeCode\managed-settings.json`.

**Sources that disagree with each other (quote both, do not merge)**

- Domain capture / role-based access on Team:
  - Team plan article lists under Team: "Single-Sign-On (SSO) and Domain Capture" and "Role-based permissioning". (https://support.claude.com/en/articles/9266767-what-is-the-team-plan)
  - Pricing page table: Domain capture = Team "No"; Role-based access = Team "No". (https://claude.com/pricing)
  - Claude Code auth page: "**Claude for Enterprise**: adds domain capture, role-based permissions, and the compliance API." (https://code.claude.com/docs/en/authentication)
  - Domain-claim article: "Domain claiming is supported on Claude Enterprise plans only." Team can verify a domain and restrict org creation. (https://support.claude.com/en/articles/14625619-claim-and-migrate-accounts-on-your-domain)
  - Safe wording for a handout: Team = SSO + domain verification + JIT; Enterprise adds domain capture/claiming, SCIM, custom roles, groups, audit logs, Compliance API.
- Per-user spend limits on Team: the Team article says "for individual users where available"; the usage-credits article says they "aren't available to every Team organization". Pricing page lists "Admins set user and org spend limits" under Enterprise. Group spend limits are Enterprise only.
- Cloud sessions on Enterprise: Claude Code docs say "premium seats or Chat + Claude Code seats", which are legacy seat names per the Enterprise plan article. How this maps to the new single Enterprise seat is not stated on the pages read: UNCONFIRMED.

**UNCONFIRMED**

- Whether SSO on Team/Enterprise supports OIDC as a first-class setup path: the SSO article names SAML guides and mentions "OpenID Connect" only in the certificate/secret rotation section. Treat "SAML, with OIDC connections also existing" as the confirmed extent.
- Pricing-page matrix cells were read from rendered text, not a structured table; column order assumed from the header.
- `anthropics/claude-code-security-review`: whether a run fails/blocks on findings is not stated in the README portion read. Its README still defaults `claude-model` to `claude-opus-4-1-20250805` and pins `actions/checkout@v4`, i.e. it looks less maintained than `claude-code-action`.
- Exact pinned version to recommend for `claude-code-action`: docs say `@v1`; `v1.0.290` is the newest numbered tag seen via the GitHub API today, not a docs statement.
- `agent-view`, `agent-teams`, `workflows`, `pr-steward`, `approvals`, `ultrareview` pages were not read in full; only cross-references from the pages cited above are used.
- "Anthropic does not train on commercial data" is quoted from the Claude Code data-usage page; anthropic.com commercial terms / privacy center pages were not fetched.
- Console organization-level spend limit page (https://platform.claude.com/docs/en/api/rate-limits#setting-your-own-spend-limit) is linked from the workspaces page but was not fetched.
