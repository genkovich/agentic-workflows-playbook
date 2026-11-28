# Cursor + CodeRabbit: facts from primary vendor docs

Fetched 2026-11-28 with curl from `cursor.com/docs/*.md`, `cursor.com/pricing`, `cursor.com/security`, `cursor.com/data-use`, `docs.coderabbit.ai/*.md`. Raw copies: `research-v2/raw/cur/`, `research-v2/raw/cr/`.
Everything inside code fences is copied verbatim from the fetched page (one doc line per fence line; lines are selected, not contiguous). Single exception: the YAML in 8.7 is assembled by me and labelled so. A script (`research-v2/tools/verify.py`) checked every fenced line as a substring of the raw pages. Text outside fences is my reading. URLs are the canonical page (the `.md` twin was what was fetched).

Context that changes the plan picture: Cursor plans are now sold as "The X Subscription" (individual: Free, Plus, Premium, Super, Ultra; business: Teams, Enterprise). Pro / Pro+ / Business names are gone from the pricing page; "Legacy Teams seats" still exist.

---

## 1. Cursor plans: Teams vs Enterprise

### 1.0 Pricing-page comparison table (authoritative for gating)

Source: https://cursor.com/pricing ("Compare features across plans", section "Team management"). Parsed from HTML; row labels verbatim, columns reduced to Teams / Enterprise.

| Row label (verbatim) | Teams | Enterprise |
|---|---|---|
| Centralized billing and administration | yes | yes |
| Usage analytics | yes | yes |
| Team-wide privacy settings | yes | yes |
| Custom Chat data retention | yes | yes |
| SAML/OIDC SSO | yes | yes |
| Mix and match seat types | yes | yes |
| Invoice/PO billing | no | yes |
| SCIM seat management | no | yes |
| Granular spend controls | no | yes |
| Group-level settings and spend limits | no | yes |
| Auto-run, browser, and network controls | no | yes |
| Repository, model, and MCP access controls | no | yes |
| Audit logs and service accounts | no | yes |
| Priority support | no | yes |
| Cloud agents & automations | yes | yes |
| AI code reviews via Bugbot | yes | yes |
| Team marketplace for internal rules, skills, and plugins | yes | yes |

Docs summary of the same split, https://cursor.com/docs/account/teams/pricing :

```
There are two business plans: Teams and Enterprise (Custom).
- Team-wide privacy mode enforcement and custom Chat data retention
- SAML/OIDC SSO
We recommend Teams for any customer that is happy self-serving. We recommend [Enterprise](https://cursor.com/docs/enterprise.md) for customers that need priority support, pooled usage, invoicing, SCIM, or advanced security controls. [Contact sales](https://cursor.com/contact-sales?source=docs-teams-pricing) to get started.
```

### 1.1 SSO (SAML/OIDC): Teams + Enterprise

https://cursor.com/docs/account/teams/sso

```
SAML 2.0 SSO is available at no additional cost on Teams and Enterprise plans. Use your existing identity provider (IdP) to authenticate team members without separate Cursor accounts.
Navigate to the [Single Sign-On (SSO) settings](https://cursor.com/dashboard/team-settings#single-sign-on-sso) with a team admin account.
Click "Configure" next to "SSO-Provider Connection Settings" to start SSO setup and follow the wizard.
```

Note: the SSO doc page says "SAML 2.0"; "OIDC" appears only as the pricing-table label `SAML/OIDC SSO`. OIDC setup steps: UNCONFIRMED in docs.

### 1.2 Domain verification: part of SSO setup (Teams + Enterprise)

https://cursor.com/docs/account/teams/sso

```
Click "Configure" next to "Domain Verification Settings" to verify your users' domain.
```

### 1.3 SCIM: Enterprise only, requires SSO

https://cursor.com/docs/account/teams/scim

```
SCIM 2.0 provisioning automatically manages your team members and directory groups through your identity provider. Available on Enterprise plans with SSO enabled, [contact sales](https://cursor.com/contact-sales?source=docs-scim) to get access.
- SSO configured first. **SCIM requires an active SSO connection**
Set different per-user spend limits for each directory group. Directory group limits take precedence over team-level limits. Users in multiple groups receive the highest applicable spend limit.
```

### 1.4 Enforced Privacy Mode (team-wide): Teams + Enterprise

See section 2. Plan gating: pricing row `Team-wide privacy settings` = Teams + Enterprise; docs line `Team-wide privacy mode enforcement and custom Chat data retention` listed under Team plans (https://cursor.com/docs/account/teams/pricing). Default-on only for Enterprise:

https://cursor.com/docs/enterprise/privacy-and-data-governance

```
Privacy Mode is on by default for Enterprise teams. See [Privacy Overview](https://cursor.com/privacy-overview) for details.
```

### 1.5 Audit logs: Enterprise only

https://cursor.com/docs/account/teams/dashboard

```
**Audit Log** is available exclusively on [Enterprise](https://cursor.com/docs/enterprise.md) plans and can only be viewed by admins.
```

https://cursor.com/docs/enterprise/compliance-and-monitoring

```
View audit logs in the [team dashboard](https://cursor.com/dashboard/audit-log). This requires an Enterprise plan and admin access. Filter by date range, event type, actor, or application, then export the filtered result to CSV. The export includes Application and User ID columns.
```

Admin API endpoint for the same data: `GET /teams/audit-logs` (https://cursor.com/docs/account/teams/admin-api#get-audit-logs).

### 1.6 Admin dashboard / analytics / Admin API / Analytics API

Usage analytics dashboard: Teams + Enterprise. https://cursor.com/docs/account/teams/analytics

```
Usage Analytics are available for Team and Enterprise customers.
The Cursor [Web Dashboard](https://cursor.com/dashboard/analytics) provides usage analytics so you can understand how your team is using Cursor.
See our [Admin API documentation](https://cursor.com/docs/account/teams/analytics-api.md) to access analytics data programmatically. Available only for Enterprise customers.
```

Analytics API: Enterprise only. https://cursor.com/docs/account/teams/analytics-api

```
- **Availability**: Only for enterprise teams
```

Admin API: https://cursor.com/docs/account/teams/admin-api

```
The Admin API lets you programmatically access your team's data, including member information, usage metrics, spending details, Team directory groups, model access, and Grok Bot.
```

Admin API endpoints explicitly marked `**Availability**: Enterprise only` on that page: "Set User Spend Limit", "Set User Spend Limits in Bulk (Preview)", "Remove Team Member".

Conflict inside the docs (flag it, do not resolve): https://cursor.com/docs/account/teams/dashboard says

```
Access Cursor's REST API endpoints for programmatic integration. All API endpoints are available on both Team and [Enterprise](https://cursor.com/docs/enterprise.md) plans, except for the [AI Code Tracking API](https://cursor.com/docs/account/teams/ai-code-tracking-api.md) which requires Enterprise plan.
```

while the Analytics API page itself says enterprise-only (quote above). Safe wording for the handout: Admin API on Teams and Enterprise with some Enterprise-only endpoints; Analytics API and AI Code Tracking API Enterprise only.

Dashboard "Cursor Admin API Keys" (Teams & Enterprise settings section), https://cursor.com/docs/account/teams/dashboard :

```
Create and manage API keys for programmatic access to Cursor's admin features.
```

### 1.7 Usage / spend limits

Teams (and Enterprise) baseline, https://cursor.com/docs/account/teams/pricing :

```
Admins set one monthly additional usage limit for the whole team (no limit or a fixed amount), plus a default monthly limit per member and per-member overrides from the Members page. When the team limit is reached, paid additional usage pauses until next month or until an admin raises it, even if prepaid credit remains.
Additional usage stops when the prepaid balance is empty or the team's monthly additional usage limit is reached, whichever comes first. Manage the balance, Auto Top-up, and the limit under **Additional usage credits** at [grok.com/dashboard/billing](https://grok.com/dashboard/billing). Only admins can change these settings.
```

Exact names found: **Monthly additional usage limit** (team; under **Additional usage credits**), "default monthly limit per member", "per-member overrides", **Auto Top-up**. Legacy Teams seats use the older terms "on-demand usage" and "team-wide spend limit" (same page, section "Legacy Teams seats").

Members page, admin capabilities, https://cursor.com/docs/account/teams/members :

```
- Set the team's monthly additional usage limit, the default per-member limit, and per-member overrides
```

Help-center page (outside the listed doc roots, linked from the Enterprise docs), https://cursor.com/help/account-and-billing/spend-limits :

```
2. Under **Additional usage credits**, find **Monthly additional usage limit** and click **Edit**
**The X Subscription, Teams:** Admins set one monthly additional usage limit for the whole team, fixed or per seat.
**Enterprise plans:** Set both team-level and member-level limits. Member limits can be configured through:
1. Member overrides in the [Members tab](https://cursor.com/dashboard/members)
2. Group overrides in the [Groups tab](https://cursor.com/dashboard/members?subtab=active-directory)
3. Team general spend limit in the [Spending tab](https://cursor.com/dashboard/spending)
On legacy Teams and Enterprise plans, whether team members can enable or disable on-demand usage and change the team-level spend limit depends on the **Only Admins Can Edit Usage Settings** toggle under **Permissions** in the [Spending tab](https://cursor.com/dashboard/spending):
```

Dashboard section names, https://cursor.com/docs/account/teams/dashboard :

```
### Usage-Based Pricing Settings
Enable usage-based pricing and set spending limits. Configure monthly team
spending limits. Control whether only admins can modify these settings.
### Enhanced Spend Limits
Set individual spending limits for each team member. Configure member-level overrides, group-based limits via directory sync, or default per-member caps.
```

"Usage-Based Pricing Settings" sits under the heading `## Teams & Enterprise Settings`; "Enhanced Spend Limits" sits under `## Enterprise-Only Settings`. The sources disagree on per-member limits for plain Teams: the pricing doc and members page give Teams a default per-member limit plus per-member overrides; the help page gives Teams one team limit ("fixed or per seat") and reserves member-level limits for Enterprise; the dashboard doc lists "Enhanced Spend Limits" as Enterprise-only. Pricing-table rows `Granular spend controls` and `Group-level settings and spend limits` are Enterprise only. Group (SCIM directory group) limits are unambiguously Enterprise.

### 1.8 Model allow/block lists: Enterprise only

https://cursor.com/docs/enterprise/model-and-integration-management#model-access-control

```
Enterprise admins control which AI models team members can use. If you're not on Enterprise, [contact sales](https://cursor.com/contact-sales?source=docs-model-controls). Model access control helps you manage costs, keep usage appropriate, and comply with organizational policies.
1. **Team Settings → Models** in the [team dashboard](https://cursor.com/docs/account/teams/dashboard.md) (Enterprise only). Turn models on or off under **Cursor Models** and **Other Models**, set defaults for new providers and models under **Model Defaults**, and control whether members can use their own API keys under **Personal API Keys (BYOK)**. This is the team baseline.
```

Dashboard name: `### Model Access Control` (under Enterprise-Only Settings). Not literally an "allow/block list": per-model on/off toggles plus defaults.

### 1.9 Repository blocklist: Enterprise only

https://cursor.com/docs/enterprise/model-and-integration-management#git-repository-blocklist

```
Add repository URLs or patterns in the [team dashboard](https://cursor.com/docs/account/teams/dashboard.md) under "Repository Blocklist" (Enterprise only). Cursor will refuse to index or work with blocked repositories. This applies to the editor and CLI, not to Cloud Agents, Automations, or Bugbot.
```

Related, Teams + Enterprise: Protected Git Scopes (same page):

```
Protect or remove a scope from the [Integrations](https://cursor.com/dashboard/integrations) tab of your dashboard (Teams and Enterprise). Claiming a scope requires a Cursor team admin who is also a Git provider admin. Works with cloud and self-hosted GitHub and GitLab.
```

### 1.10 MCP allowlist: Enterprise only

https://cursor.com/docs/enterprise/model-and-integration-management

```
Enterprise teams can control which MCP servers team members are allowed to use. Configure this in the [team dashboard](https://cursor.com/docs/account/teams/dashboard.md) under "MCP Configuration" (Enterprise only).
You can also distribute `~/.cursor/permissions.json` through MDM to set the per-user MCP auto-run allowlist from a managed file.
In that file, `mcpAllowlist` must be a JSON array of strings using `server:tool` syntax:
When an allowlist is active, only servers matching an allowlist entry can run. Servers that don't match are blocked.
The **Team MCP Allowlist** in MCP Configuration has two halves. The **Local list** covers local agents in the Cursor app and CLI. The **Cloud list** covers Cloud Agents and Grok Bot. Each rule applies to **Local only**, **Cloud only**, or **Local and Cloud**. Click **Use one list** to have Cloud Agents follow the Local list again. Group MCP settings can still narrow either list.
```

### 1.11 Sandbox / auto-run admin controls: Enterprise only

Pricing row `Auto-run, browser, and network controls` = Enterprise only. Dashboard heading `### Auto Run Configuration` is under `## Enterprise-Only Settings` (https://cursor.com/docs/account/teams/dashboard).

https://cursor.com/docs/enterprise/llm-safety-and-controls

```
Enterprise teams can configure Run Mode policies in the team dashboard. In Cursor 3.6 and above, end users choose between **Auto-review** (the default), **Allowlist**, and **Run Everything** modes. **Auto-review** runs allowlisted calls, sandboxes shell commands when it can, and routes the rest through an LLM classifier that returns allow or block based on safety and how well the call matches the user's intent. You can create an allowlist of commands that don't require approval, such as `npm install`, `pip install`, `cargo build`, or `make test`.
```

https://cursor.com/docs/agent/security/run-modes

```
Admins can override which modes are available for their users, configure the sandbox networking rules for terminal commands, set a [team read policy](https://cursor.com/docs/agent/security/run-modes.md#team-read-policy), and more. All of these settings are available in the web dashboard.
Team settings take precedence over individual and project configuration. Use them when you want a consistent baseline for everyone. If you enable Auto-review for the team, keep one of the [models the classifier needs](https://cursor.com/docs/agent/security/run-modes.md#auto-review-model-requirements) allowed under [model access control](https://cursor.com/docs/enterprise/model-and-integration-management.md#model-access-control).
Admins on Enterprise plans can set a read policy for the team in [Team Settings > Security & automation](https://cursor.com/dashboard/team-settings?view=extension-security), or for an [organization group](https://cursor.com/docs/enterprise/organization-groups.md#auto-run-and-smart-auto). Turn on **Read Controls**, then pick a mode:
```

Other Enterprise-only dashboard controls (https://cursor.com/docs/enterprise/llm-safety-and-controls): ".cursor Directory Protection", "Browser Controls", "Cursor Ignore Configuration".

### 1.12 "Allowed Team IDs" (block personal accounts on corporate machines)

Policy name: `AllowedTeamId`. Cursor setting it overrides: `cursorAuth.allowedTeamId`. Value: comma-separated string of team IDs. Deployed via MDM: macOS configuration profile, Windows Group Policy (ADMX/ADML), Linux `~/.cursor/policy.json`. Plan: described as enterprise ("enterprises can enforce..."; "Advanced identity controls are available on Enterprise").

https://cursor.com/docs/enterprise/identity-and-access-management#allowed-team-ids

```
The most important MDM policy prevents users from logging into personal Cursor accounts on corporate devices. Device management enforces this policy on the computer. The [tenancy restriction header](https://cursor.com/docs/enterprise/tenancy-restriction.md) limits organizations and teams on traffic from your network.
When you set an allowed team ID policy, Cursor only permits authentication to those specific team IDs. If a user tries to log in with a different team ID (like a personal account), Cursor logs them out.
The `cursorAuth.allowedTeamId` Cursor setting controls which team IDs are permitted to log into Cursor. This setting accepts a comma-separated list of team IDs that are authorized for access.
To centrally manage allowed team IDs for your organization, configure the `AllowedTeamId` policy using your device management solution. This policy overrides the `cursorAuth.allowedTeamId` setting on users' devices. The value of this policy is a string containing the comma-separated list of authorized team IDs.
```

https://cursor.com/docs/enterprise/deployment-patterns#mdm-configuration

```
Cursor supports policies on Windows (Group Policy), macOS (configuration profiles), and Linux (JSON policy files, version 2.0+).
| AllowedTeamId              | Controls which team IDs are allowed to log in. Users with unauthorized team IDs are forcefully logged out. | `cursorAuth.allowedTeamId`         |
<key>AllowedTeamId</key>
<string>1,3,7</string>
The policy file is located at `~/.cursor/policy.json`.
  "AllowedTeamId": "1,3,7",
1. Copy the Policy ADMX and ADML files from `AppData\Local\Programs\cursor\policies`.
For most enterprise deployments, use the production bundle ID: `com.todesktop.230313mzl4w4u92`.
You can find your team ID by clicking on your team name from [https://cursor.com/dashboard](https://cursor.com/dashboard).
```

https://cursor.com/docs/account/teams/dashboard (under `## Enterprise-Only Settings`)

```
**Device-level enforcement:** In addition to dashboard settings, enterprises can enforce policies like allowed team IDs and allowed extensions on user devices through MDM. See [Identity and Access Management](https://cursor.com/docs/enterprise/identity-and-access-management.md#mdm-policies) and [Deployment Patterns](https://cursor.com/docs/enterprise/deployment-patterns.md#mdm-configuration) for details.
```

Other MDM policies in the same table: `AllowedExtensions`, `ExtensionGalleryServiceUrl`, `NetworkDisableHttp2`, `UpdateMode`, `WorkspaceTrustEnabled`. Network-side companion: tenancy restriction header (https://cursor.com/docs/enterprise/tenancy-restriction).

---

## 2. Privacy Mode

Guarantee. https://cursor.com/data-use (https://cursor.com/privacy-overview serves the same page):

```
If you enable “Privacy Mode” in Cursor’s settings: Customer Data will not be used for training by Cursor. Cursor maintains zero data retention (ZDR) agreements with all providers, and AI model providers will not store or train on your data. However, please note that subject to their policies, model providers (including Cursor) may run risk classifiers to detect violations of terms and usage policies, and if your prompts or conversations trigger abuse detectors your data may be stored for investigation and deleted in accordance with their retention policies. Non-ZDR models will be designated as such or require an admin to opt-in to enable the model for your workspace. See documentation from SpaceXAI, OpenAI, Anthropic and Meta for more details about their retention policies.
If you choose to turn off “Privacy Mode”: we may use and store codebase data, prompts, editor actions, code snippets, and other code data and actions to improve our AI features and train our models. Some of our inference providers may temporarily access and store model inputs and outputs to improve our inference performance; this data is deleted after use.
```

https://cursor.com/security

```
Privacy Mode can be enabled in settings or by a team or enterprise admin. Privacy Mode is available to anyone (free or Pro). New team members inherit the team's Privacy Mode settings. When enabled, we will not train on your data. We also implement technical controls and contractual requirements with our model providers to protect your data.
```

Caveats that matter for a handout. https://cursor.com/docs/enterprise/privacy-and-data-governance :

```
**With Privacy Mode enabled** your code is never used for training by Cursor or other AI model providers.
Most models run under Cursor's ZDR agreements, so providers don't store inputs or outputs or train on your data ([read more](https://cursor.com/data-use) about our data use policies). A few models require data retention with the provider and fall outside these agreements. For Enterprise customers, Teams with Privacy Mode enabled, and individual customers with Privacy Mode enabled, Cursor requires admin approval before use.
Cloud Agents are the only feature that requires Cursor to store code. Unlike LLM requests, Cloud Agents need access to your repository over time to make changes.
```

How admins enforce it (same page, section "Privacy Mode enforcement"):

```
Turn on Privacy Mode at the team level so every team member gets ZDR guarantees.
1. Go to your [team dashboard](https://cursor.com/dashboard)
2. Navigate to Settings
3. Enable Privacy Mode for the team
4. Optionally enforce it so members can't disable it
For additional assurance, use the Allowed Team IDs policy. This prevents users from logging into personal accounts (which might not have Privacy Mode enabled) on corporate devices.
```

Dashboard section name (https://cursor.com/docs/account/teams/dashboard): `### Privacy Settings`

```
Control data sharing preferences for your team. Configure whether your data can be used for training, and manage team-wide privacy enforcement.
```

Exact toggle label for the enforce step: UNCONFIRMED (docs describe the step, do not name the switch).

---

## 3. Parallel agents and git worktrees

https://cursor.com/docs/configuration/worktrees

```
The UI-native worktrees feature described on this page is only available in the Agents Window. In the IDE, use the Worktree Skills commands below.
Worktrees let Agent work in isolated Git checkouts. Each task gets its own files, dependencies, and changes while your main checkout stays untouched.
Use worktrees when you want to start several agents on the same repo without conflicts.
When you start or move an agent into a worktree from the Agents Window, Cursor creates a separate checkout for that agent. The agent continues the task inside the worktree, so changes stay isolated from your main checkout.
```

Where worktrees live. https://cursor.com/docs/cli/using#cli-worktrees

```
Pass `-w` or `--worktree [name]` to run the agent in a new Git worktree instead of editing your current checkout directly. Cursor creates these checkouts under `~/.cursor/worktrees/<reponame>/<name>`, alongside worktrees created from the editor. If you omit `name`, Cursor generates one.
```

Setup config `.cursor/worktrees.json`. https://cursor.com/docs/configuration/worktrees

```
You can customize worktree setup with `.cursor/worktrees.json`. Cursor checks this file when it creates a worktree in the Agents Window, the IDE, or the [Cursor CLI](https://cursor.com/docs/cli/using.md#cli-worktrees).
1. In the worktree path
2. In the root path of your project
- **`setup-worktree-unix`**: Commands or a script path for macOS and Linux. This takes precedence over `setup-worktree` on Unix systems.
- **`setup-worktree-windows`**: Commands or a script path for Windows. This takes precedence over `setup-worktree` on Windows.
- **`setup-worktree`**: Generic fallback for all operating systems.
- **An array of shell commands**: executed sequentially in the worktree
- **A string filepath**: path to a script file relative to `.cursor/worktrees.json`
```

```json
{
  "setup-worktree": [
    "npm ci",
    "cp $ROOT_WORKTREE_PATH/.env .env"
  ]
}
```

```
We do not recommend symlinking dependencies into the worktree. This can cause issues in the main worktree. Use a fast package manager such as `bun`, `pnpm`, or `uv` instead.
If you want to debug worktree setup, open the Output panel in the editor and select `Worktrees Setup`.
```

Cleanup limits (same page):

```
Cursor can clean up older worktrees automatically to limit disk usage. Cleanup runs on an interval and keeps the newest worktrees up to the configured machine-wide maximum count across every workspace on the device.
  "cursor.worktreeCleanupIntervalHours": 6,
  "cursor.worktreeMaxCount": 25
- **`cursor.worktreeMaxCount`**: the maximum number of worktrees Cursor keeps before cleaning up older ones. The default cap is 25 worktrees per machine, and all workspaces contribute toward the same limit.
Cursor re-discovers the worktree root on every cleanup pass, so worktrees created outside the manager (for example, worktrees created by `/worktree` skills or `git worktree add`) are eligible for deletion. When creating a worktree would exceed the cap, Cursor debounces bursts of events and starts an immediate cleanup instead of waiting for the next interval.
```

Bringing results back / parallel comparison (same page):

```
After the agent finishes, review the result in the Agents Window. You can keep working in the worktree, create a commit or PR from that checkout, or bring the result back into your main workspace.
In the IDE, you can use the `/worktree` and `/best-of-n` commands to run tasks in isolated worktrees.
If you want to bring the changes into your main checkout to test them, use `/apply-worktree`. When you are done with the isolated checkout, use `/delete-worktree`.
`/best-of-n` runs the same task across multiple models at once. Each run gets its own worktree, so the candidates stay isolated from each other and from your main checkout.
/best-of-n sonnet,gpt,composer fix the flaky logout test
`/best-of-n` compares runs only. It does not merge changes back into your main checkout for you. After you pick a winner, you can commit and push directly from the worktree or use `/apply-worktree` to bring the changes into your main checkout.
```

---

## 4. Cloud agents

Name. https://cursor.com/docs/cloud-agent

```
Cloud Agents were formerly called Background Agents.
```

Triggers (same page):

```
1. **Cursor for iOS**: Start and manage agents from the [Cursor iOS app](https://cursor.com/docs/cloud-agent/mobile.md)
2. **Cursor Web**: Start and manage agents from [cursor.com/agents](https://cursor.com/agents) on any device
3. **Cursor Desktop**: Select **Cloud** in the dropdown under the agent input
4. **Slack**: Use the @cursor command to kick off an agent
5. **GitHub or Bitbucket**: Comment `@cursor` on a GitHub PR or issue, or on a Bitbucket PR, to kick off an agent
6. **Linear**: Use the @cursor command to kick off an agent
7. **API**: Use the API to kick off an agent
```

Also Microsoft Teams and Jira ("multiplayer surfaces"), and Automations. https://cursor.com/docs/cloud-agent/automations

```
Cursor Automations run [cloud agents](https://cursor.com/docs/cloud-agent.md) in the background, either on a schedule or in response to events from GitHub, GitLab, Slack, webhooks, Linear, and more.
```

Automation trigger headings on that page: Scheduled, Source control (GitHub, GitLab, Bitbucket), Slack, Webhook, Linear, Sentry, PagerDuty.

Where they run. https://cursor.com/docs/cloud-agent and https://cursor.com/docs/cloud-agent/security

```
Cloud agents use the same [agent fundamentals](https://cursor.com/learn/agents.md) but run in isolated VMs in the cloud with full development environments instead of on your local machine. The development environment is similar to the setup on your laptop: cloned repos, installed dependencies, secrets, startup commands, and network access.
- **Per-agent VMs.** Every agent gets a dedicated environment, isolated from other agents and other users.
- **MicroVM isolation.** Runtime workspaces run on Firecracker-based microVM infrastructure.
- **Account-level separation.** Cloud Agent VMs run in a separate AWS account from the rest of Cursor's production infrastructure, so the code-execution environment is walled off from Cursor's other services.
5. **Hand off.** The agent pushes its branch and opens a pull request for a human to review before anything merges. Pull requests open ready for review unless you ask for a draft.
```

No approval prompts in the cloud. https://cursor.com/docs/agent/security/run-modes

```
Run Modes apply to local agents. Cloud Agents run inside their own dedicated machine, so the agent never asks you to approve an action.
```

`.cursor/environment.json`. https://cursor.com/docs/cloud-agent

```
You can configure environments with agent-led setup, a saved snapshot, or a Dockerfile in `.cursor/environment.json`. See [Cloud agent setup](https://cursor.com/docs/cloud-agent/setup.md) to get started. [Builds](https://cursor.com/docs/cloud-agent/builds.md) prepare each environment in the background so agents start with repositories and dependencies ready.
```

Samples and semantics, https://cursor.com/docs/cloud-agent/setup :

```json
{
  "snapshot": "snapshot-20260212-00000000-0000-0000-0000-000000000000",
  "install": "npm install"
}
```

```json
{
  "build": {
    "dockerfile": "Dockerfile",
    "context": ".."
  },
  "install": "pnpm install && ./custom_script.sh"
}
```

```
Cursor runs the install script (`install` in `environment.json`) when it creates a [Build](https://cursor.com/docs/cloud-agent/builds.md). The script completes in the background instead of delaying each agent start.
After an agent boots from a Build, Cursor runs the `start` command and then any configured `terminals`. Use these for processes that should stay alive while the agent runs.
To give agents git access to extra repos without cloning them, list them in `repositoryDependencies` in `.cursor/environment.json`. Cursor adds them to the agent's git credentials. Your install script or the agent clones the ones it needs.
The full schema is [defined here](https://www.cursor.com/schemas/environment.schema.json).
If you prefer to keep your environment configuration defined in code, you can commit a `.cursor/environment.json` to your repository. A saved environment uses the file only when its **environment.json location** points at it. See [Environment resolution order](https://cursor.com/docs/cloud-agent/setup.md#environment-resolution-order).
Cloud agents read `AGENTS.md` files. We recommend adding a dedicated section for Cloud-only setup and testing instructions, with a title such as `Cursor Cloud specific instructions`.
```

Full key list from the schema the page links, https://www.cursor.com/schemas/environment.schema.json (fetched; property names verbatim, descriptions shortened by me):

| Key | Type | Meaning |
|---|---|---|
| `name` | string | name of the environment |
| `user` | string | user to run the environment as |
| `install` | string | install script |
| `start` | string | start command |
| `terminals` | array of `{name, command, description}` | terminals to run when the environment is started |
| `ports` | array of `{name, port}` | ports to expose |
| `repositoryDependencies` | array | other repos added to the agent's git credentials |
| `build.dockerfile`, `build.dockerfileContents`, `build.context` | string | Docker build options |
| `image` | string | explicit container image reference |
| `snapshot` | string | snapshot ID, takes precedence over `build` and `image` |
| `agentCanUpdateSnapshot` | boolean | whether the agent can update the snapshot |
| `egressAllowlist` | array | additional outbound domains for this environment |
| `egressMode` | string | how the environment allowlist combines with team/user settings (values seen: `allow_all`, `parent_plus_network_settings`; full enum not copied) |
| `disableAllMcpServers` | boolean | block every user and team MCP server in this environment |
| `mcpServerAllowlist` | array of `{name, serverUrl, command, toolAllowlist}` | MCP servers allowed by this environment |
| `clone` | object (`depth`, `shallowSince`, `singleBranch`, `tags`, `filter`, `bundleUri`, `extraArgs`) | how Cursor clones the repositories |
| `chromeExecutablePath` | string | Chrome path for browser testing |
| `enable_testing` | boolean | whether agents may run cloud testing (computer use) |

So the egress allowlist can also be pinned in the repo (`egressAllowlist` / `egressMode`), not only in the dashboard.

Internet access / egress allowlist. https://cursor.com/docs/cloud-agent/security-network#network-access

```
3. The agent has internet access by default. You can configure [network egress controls](https://cursor.com/docs/cloud-agent/security-network.md#network-access) for users, teams, and saved environments to restrict the domains the agent can access.
4. The agent auto-runs all terminal commands, letting it iterate on tests. This differs from the foreground agent, which requires user approval for every command. Auto-running introduces data exfiltration risk: attackers could execute prompt injection attacks, tricking the agent to upload code to malicious websites. See [OpenAI's explanation about risks of prompt injection for cloud agents](https://platform.openai.com/docs/codex/agent-network#risks-of-agent-internet-access).
| **Allow all network access** | Cloud Agents can reach any external host. No domain restrictions apply.                                                                                      |
| **Default + allowlist**      | Cloud Agents can reach the [default domains](https://cursor.com/docs/agent/security/run-modes.md#network-access) plus any domains you add to your allowlist. |
| **Allowlist only**           | Cloud Agents can only reach the domains you explicitly add to your allowlist.                                                                                |
Even in **Allowlist only** mode, a small set of domains remain accessible so Cloud Agents can function. These include Cursor's own services and source control management (SCM) providers.
Control which network resources your Cloud Agents can reach. These settings are available on the [Cloud Agents dashboard](https://cursor.com/dashboard/cloud-agents) for individual users, saved environments, and team admins. They apply to Cursor-hosted Cloud Agents. Runs on [Self-Hosted Machines](https://cursor.com/docs/cloud-agent/self-hosted.md#environments-on-self-hosted-machines) use the machine's own network, firewall, and proxy.
Locking is available for Enterprise teams only.
Enterprise team admins can lock the network access setting using the **Lock Network Access Policy** option. When locked:
- Users cannot override the locked setting from their own dashboard.
```

Precedence without the lock (same page): environment setting, then user setting, then team default. So on Teams a member can override the team default; only Enterprise can lock.

Secrets. https://cursor.com/docs/cloud-agent/security-network#secret-protection

```
Secrets provided to Cloud Agents are encrypted at rest and in transit. They are not visible to anyone other than the Cloud Agent user.
Secrets can be set as Environment Variables, Runtime Secrets, or Build Secrets.
Previously, Runtime Secrets were called Redacted Secrets.
Secrets set with type `Runtime Secret` are still loaded as environment variables, but their contents are redacted from the agent's tool call results, chat transcript, commits, and commit messages, and replaced with the placeholder string `[REDACTED]`. These are best used for sensitive credentials that should not be exposed to the agent and should never be committed to the repository.
Secrets set with type `Build Secret` are only available to the [Docker build process](https://cursor.com/docs/cloud-agent/security-network.md#manual-setup-with-dockerfile-advanced) (if you have configured one) and are not exposed to the running agent's environment. These are best used for private package registries or build-time credentials that should not be exposed to the agent.
```

Where to add them (https://cursor.com/docs/cloud-agent/setup): Secrets tab at https://cursor.com/dashboard/cloud-agents; "Environment-scoped secrets" exist per saved environment.

GitHub permissions. https://cursor.com/docs/integrations/github

```
Requires Cursor admin access and GitHub org admin access.
3. Choose **All repositories** or **Selected repositories**
| **Repository access**              | Clone your code and create working branches                                  |
| **Pull requests**                  | Create PRs and leave review comments                                         |
| **Issues**                         | Track bugs and tasks discovered during reviews                               |
| **Checks and statuses**            | Report on code quality and test results                                      |
| **Actions and workflows**          | Monitor CI/CD pipelines and trigger CI re-runs from pull requests            |
| **Administration**                 | Read branch protection and required check rules to determine PR mergeability |
| **Custom repository roles**        | Determine user access levels so the correct merge and review options appear  |
| **Organization custom properties** | Surface organization-defined repository metadata in filtering                |
These are the Cursor GitHub App's permissions. Inside a Cloud Agent's VM, `git` and `gh` use a separate, narrower token that can't dispatch or re-run workflows. If the agent needs to, add a GitHub personal access token as a [personal secret](https://cursor.com/docs/cloud-agent/security-network.md#runtime-secrets) named `GH_TOKEN`.
```

https://cursor.com/docs/cloud-agent/security-network and https://cursor.com/docs/cloud-agent/security

```
1. Grant read-write privileges to our GitHub app for repos you want to edit. We use this to clone the repo and make changes.
- **Access is inherited, never widened.** A Cloud Agent can only reach repositories the triggering user could already reach. Starting an agent never grants access to a repository the user didn't already have.
```

The docs table does not print read vs write per permission; exact GitHub scope levels: UNCONFIRMED beyond "read-write privileges ... for repos you want to edit".

Self-hosted. https://cursor.com/docs/cloud-agent/self-hosted

```
Self-Hosted Machines moves Cloud Agent tool execution to a machine you manage. Your team still uses Cloud Agents through the desktop app, [cursor.com](https://cursor.com/agents), and [mobile](https://cursor.com/docs/cloud-agent/mobile.md). Cursor runs the agent loop, inference, and planning. Your worker performs file edits and terminal commands. It also runs computer-use tools and local MCP servers.
Use the Cursor CLI to start a worker on your machine. `agent worker start` opens a long-lived outbound HTTPS connection to Cursor's backend, and Cursor sends agent tool calls over that connection. Cursor never connects into your network: the outbound connection from your machine to Cursor is all that's required.
1. **My Machines.** Best for personal workflows and one-offs: your devbox, a spare VM, or a machine with state you don't want to recreate. Connect a machine to your account. Multiple agents can run on the same machine. See [My Machines](https://cursor.com/docs/cloud-agent/self-hosted/my-machines.md).
Team Pools require an Enterprise plan. Talk to sales about worker fleets, private connectivity, and rollout.
```

Team switches named on that page: **Allow Personal Machines**, **Allow Self-Hosted Machines**, **Require Self-Hosted Machines**.

Plans and billing. https://cursor.com/docs/cloud-agent

```
- You need a plan that includes Cloud Agents: Premium and higher, Teams, Enterprise, or a legacy paid plan. Free and Plus don't include them.
Cloud Agents use your plan's usage like other agent work, at the selected model's [rate](https://cursor.com/docs/models-and-pricing.md#model-pricing). On [legacy request-based plans](https://cursor.com/docs/account/pricing/request-based-legacy.md), they're priced at API rates plus the [Max Mode](https://cursor.com/help/ai-features/max-mode.md) upcharge against your included requests. You can select the context window size, and a larger context window can increase token usage and costs. You'll be asked to set a spend limit when you first start using them.
```

Automations billing (https://cursor.com/docs/cloud-agent/automations):

```
Automations create cloud agents and are billed based on cloud agent usage. See [cloud agent pricing](https://cursor.com/docs/models-and-pricing.md#model-pricing) for details.
- **Service account**: Usage is billed to the team's usage pool. The automation runs as its own dedicated service account, so it does not use any member's personal usage.
```

Hooks in the cloud (https://cursor.com/docs/cloud-agent):

```
Cloud agents run command-based hooks from `.cursor/hooks.json` in your repository. On Enterprise plans, they also run team hooks and enterprise-managed hooks.
```

---

## 5. Rules and instructions

https://cursor.com/docs/rules

```
Stored in `.cursor/rules`, version-controlled and scoped to your codebase.
Team-wide rules managed from the dashboard. Available on Team and [Enterprise](https://cursor.com/docs/enterprise.md) plans.
Each rule is an `.mdc` file that you can name anything you want. Project rules must use the `.mdc` extension. A plain `.md` file in `.cursor/rules` is ignored by the rules system because it has no frontmatter to specify `description`, `globs`, and `alwaysApply`. If you prefer plain markdown, use [AGENTS.md](https://cursor.com/docs/rules.md#agentsmd) instead.
```

Frontmatter fields: `description`, `globs`, `alwaysApply`. Rule types in the UI: `Always Apply`, `Apply Intelligently`, `Apply to Specific Files`, `Apply Manually`.

Team Rules (same page):

```
Team and [Enterprise](https://cursor.com/docs/enterprise.md) plans can create and enforce rules across their entire organization from the [Cursor dashboard](https://cursor.com/dashboard/team-content). Admins can configure whether or not each rule is required for team members.
- **Enable this rule immediately**: When checked, the rule is active as soon as you create it. When unchecked, the rule is saved as a draft and does not apply until you enable it later.
- **Enforce this rule**: When enabled, the rule is required for all team members and cannot be disabled in Customize. When not enforced, team members can toggle the rule off under **Team Rules** in Customize.
- **Precedence**: Rules are applied in this order: **Team Rules → Project Rules → User Rules**. All applicable rules are merged; earlier sources take precedence when guidance conflicts.
Some teams use enforced rules as part of internal compliance workflows. While this is supported, AI guidance should not be your only security control.
```

AGENTS.md (same page): yes, Cursor reads it.

```
`AGENTS.md` is a simple markdown file for defining agent instructions. Place it in your project root as an alternative to `.cursor/rules` for straightforward use cases.
Cursor supports AGENTS.md in the project root and subdirectories.
Nested `AGENTS.md` support in subdirectories is now available. You can place `AGENTS.md` files in any subdirectory of your project, and they will be automatically applied when working with files in that directory or its children.
Instructions from nested `AGENTS.md` files are combined with parent directories, with more specific instructions taking precedence.
```

Bugbot is an exception: project rules do not apply there (see section 7).

---

## 6. Agent safety in the editor / CLI

### 6.1 Run modes (the old "auto-run" settings)

https://cursor.com/docs/agent/security/run-modes

```
In the desktop application, go to **Settings > Agents > Approvals & Execution**.
| **Auto-review**    | Allowlisted calls run immediately. Other shell commands run in the sandbox when possible. Calls that do not use the sandbox go to the Auto-review classifier. | Yes, for shell commands      | Yes        | You want fewer prompts with a safety review before higher-risk calls run.   |
| **Allowlist**      | Actions in your allowlist run without approval. With sandboxing enabled, supported shell commands can run in the sandbox.                                     | Optional, for shell commands | No         | You want deterministic behavior with a small set of trusted repeat actions. |
| **Run Everything** | Every tool call runs automatically.                                                                                                                           | No                           | No         | You accept the risk and want zero prompts.                                  |
The classifier can make mistakes. It can allow a call you would have blocked, or block a call you would have allowed.
| **3.6**        | May 29, 2026 | [Auto-review](/changelog/auto-review) shipped as the recommended default.                                                                                                                                         |
| **3.5**        | May 22, 2026 | **Ask Every Time** was deprecated. New users cannot choose it. Use **Allowlist** with an empty allowlist for the same behavior. **Run in Sandbox** was folded into **Allowlist** with sandboxing enabled.         |
```

Defaults for file access. https://cursor.com/docs/agent/security

```
Reading files and searching code don't require approval. Use [.cursorignore](https://cursor.com/docs/reference/ignore-file.md) to block agent access to specific files. Actions that could expose sensitive data require your explicit approval.
Agents can modify workspace files without approval, except for configuration files. Changes save immediately to disk. Always use version control so you can revert changes. Configuration files (like workspace settings) need your approval first.
By default, terminal commands need your approval. To let trusted calls run without prompting, configure [Run Modes](https://cursor.com/docs/agent/security/run-modes.md). They range from a simple allowlist to the **Auto-review** classifier, and they're best-effort guardrails rather than a hard security boundary.
```

### 6.2 Allowlist / denylist files

Allowlist file: `~/.cursor/permissions.json` and `<project-dir>/.cursor/permissions.json`. https://cursor.com/docs/enterprise/deployment-patterns and https://cursor.com/docs/agent/security/run-modes

```
The file path is `~/.cursor/permissions.json`. Users can layer a per-repo file at `<workspace>/.cursor/permissions.json`; entries from both files are concatenated.
| `terminalAllowlist` | `string[]` | No       | Terminal commands that may run without approval. With sandboxing enabled, supported terminal commands outside the allowlist can run in the sandbox. Each entry is matched against the full command string.                                                                                           |
| `mcpAllowlist`      | `string[]` | No       | MCP tools that may run without approval. MCP tools do not run inside the local sandbox. Each entry uses `server:tool` syntax.                                                                                                                                                                        |
Teams can also define a global Auto-review configuration in the dashboard. When a team configuration is defined, it takes priority and Cursor ignores the user-level and project-level files.
```

```json
{
  "autoRun": {
    "allow_instructions": [],
    "block_instructions": [
      "Every AWS CLI command should go through approval first.",
      "Every command that modifies Kubernetes resources should go through approval first."
    ]
  }
}
```

`permissions.json` has exactly three top-level fields. https://cursor.com/docs/reference/permissions

```
All fields are optional. Unknown keys are ignored.
| `mcpAllowlist`      | `string[]` | not set | MCP tools that can run without approval. When set, overrides the in-app MCP allowlist.                                                                                    |
| `terminalAllowlist` | `string[]` | not set | Terminal commands that can run without approval. When set, overrides the in-app terminal allowlist.                                                                       |
| `npm:install*` | `npm install`, `npm install express`, etc. The `:` separates the base command from an args glob. |
Matching is case-sensitive and uses prefix semantics: `git` matches `git status` but not `gitk`.
Each entry is a free-form sentence. Write the instruction the way you would tell a teammate what to watch for. Calls that match an `allow_instructions` entry still go through the safety check; calls that match a `block_instructions` entry can still be approved when Cursor insists. Treat both as steering, not enforcement.
```

So the editor has no deterministic command denylist (checked: reference/permissions, agent/security/run-modes, enterprise/deployment-patterns). Hard denies exist in three places: hooks (6.5), network `deny` in `sandbox.json` (6.3), and `permissions.deny` in the CLI config (6.6). Warning to carry over (https://cursor.com/docs/enterprise/llm-safety-and-controls):

```
The allowlist is best-effort, not a security boundary. Determined agents or prompt injection might bypass it. Always combine allowlists with other security controls like hooks.
```

### 6.3 Sandbox

https://cursor.com/docs/agent/security/run-modes#sandboxing

```
Sandboxing lets Cursor run terminal commands without giving them full machine access. A sandboxed command can work in your project, but it cannot freely read protected files, write outside approved paths, or contact arbitrary network destinations.
`permissions.json` steers which calls Auto-review runs automatically and which it reviews. `sandbox.json` controls what a sandboxed command can reach, like network domains and extra readable or writable paths. You don't need either file to get started.
| `~/.cursor/sandbox.json`             | Applies to all project directories on your machine.                                               |
| `<project-dir>/.cursor/sandbox.json` | Applies to one project directory. Commit it when the project should share the same sandbox rules. |
If both files exist, Cursor merges them with the project-level file taking priority. Team-admin policies and Cursor's hardcoded security rules layer on top, so local files cannot weaken those protections.
Cursor uses Seatbelt through `sandbox-exec`. A generated sandbox profile limits file access, network access, and other process behavior for the full subprocess tree.
Cursor uses Landlock and seccomp. Landlock applies filesystem restrictions. Seccomp blocks unsafe syscalls.
| **sandbox.json Only**       | Network is limited to domains in your `sandbox.json` allowlist. Cursor defaults are not added.                      |
| **sandbox.json + Defaults** | Your allowlist plus Cursor's built-in defaults for common package managers and language tools. This is the default. |
| **Allow All**               | All network access is allowed in the sandbox, regardless of `sandbox.json`.                                         |
| **File-Deletion Protection** | Prevents the agent from automatically deleting files, including `rm` commands.                     |
| **External-File Protection** | Prevents the agent from automatically creating, modifying or deleting files outside the workspace. |
```

`sandbox.json` reference, https://cursor.com/docs/reference/sandbox :

```
| `type`                     | string                      | `"workspace_readwrite"` | Sandbox mode. `"workspace_readwrite"` gives read/write access in the workspace. `"workspace_readonly"` restricts to read-only. `"insecure_none"` disables the sandbox entirely.                                                                                                                                                                              |
| `default` | `"allow"` \| `"deny"` | `"deny"` | Action when no allow/deny rule matches.                                                       |
| `deny`    | `string[]`            | `[]`     | Patterns to deny. Highest priority; always blocks, even if a pattern also appears in `allow`. |
Both files are optional. When both exist, they are merged with per-repo settings taking priority. Enterprise team-admin policies and Cursor's hardcoded security rules layer on top and cannot be weakened by either file.
```

Read boundary (Cursor 3.23+): **Settings > Agents > Approvals & Execution > Read Access**, modes **System** (default) / **Workspace**; `sandbox.json` keys `readBoundary`, `additionalReadPaths`. Windows sandbox mechanism: UNCONFIRMED (checked: agent/security/run-modes describes only macOS Seatbelt and Linux Landlock/seccomp; reference/sandbox mentions Windows only for temp folders).

### 6.4 `.cursorignore`

https://cursor.com/docs/reference/ignore-file

```
Cursor blocks access to files listed in `.cursorignore` from:
- Code accessible by [Agent](https://cursor.com/docs/agent/overview.md) and Tab
- Code accessible via [@ mention references](https://cursor.com/docs/agent/prompting.md)
The terminal and MCP server tools used by Agent cannot block access to code
governed by `.cursorignore`
**Security**: Restrict access to API keys, credentials, and secrets. While Cursor blocks ignored files, complete protection isn't guaranteed due to LLM unpredictability.
Create a `.cursorignore` file in your root directory using `.gitignore` syntax.
```

https://cursor.com/docs/enterprise/llm-safety-and-controls#cursorignore

```
`.cursorignore` is not a security boundary. It's a convenience feature to exclude files from AI processing, but:
- Users can manually read ignored files
- Agents might find ways to access ignored content
- Terminal commands and MCP tools can still read ignored files
For true security, use file system permissions or encrypt sensitive data.
```

Default ignore list includes `.env*` and lock files (ignore-file page). Admin-pushed patterns: dashboard "Cursor Ignore Configuration" (Enterprise only).

### 6.5 Hooks

https://cursor.com/docs/hooks

```
Create a `hooks.json` file. You can create it at the project level (`<project>/.cursor/hooks.json`) or in your home directory (`~/.cursor/hooks.json`). Project-level hooks apply only to that specific project, while home directory hooks apply globally.
- `sessionStart` / `sessionEnd` - Session lifecycle management
- `preToolUse` / `postToolUse` / `postToolUseFailure` - Generic tool use hooks (fires for all tools)
- `subagentStart` / `subagentStop` - Subagent (Task tool) lifecycle
- `beforeShellExecution` / `afterShellExecution` - Control shell commands
- `beforeMCPExecution` / `afterMCPExecution` - Control MCP tool usage
- `beforeReadFile` / `afterFileEdit` - Control file access and edits
- `beforeSubmitPrompt` - Validate prompts before submission
- `preCompact` - Observe context window compaction
- `stop` - Handle agent completion
- `afterAgentResponse` / `afterAgentThought` - Track agent responses
- `beforeTabFileRead` - Control file access for Tab completions
- `afterTabFileEdit` - Post-process Tab edits
- `workspaceOpen` - Fires when Cursor opens a workspace and on every workspace folder change. Can return additional plugin paths to load for the current workspace.
```

```json
{
  "version": 1,
  "hooks": {
    "afterFileEdit": [{ "command": ".cursor/hooks/format.sh" }]
  }
}
```

```
Priority order (highest to lowest): Enterprise → Team → Project → User
  - macOS: `/Library/Application Support/Cursor/hooks.json`
  - Linux/WSL: `/etc/cursor/hooks.json`
  - Windows: `C:\\ProgramData\\Cursor\\hooks.json`
- **Team** (Cloud-distributed, enterprise only):
| `failClosed` | boolean                   | `false`          | When `true`, hook failures (crash, timeout, non-zero exit code, no output) block the action instead of allowing it through. Permission hooks block on invalid JSON or an invalid response even when this is `false`. Useful for security-critical hooks. |
Define hooks in a `hooks.json` file. Configuration can exist at multiple levels. All matching hooks from every source run, and Cursor merges their responses: any `deny` wins over `ask`, and `ask` wins over `allow`, regardless of source. `user_message` and `agent_message` values are concatenated. For other fields, such as `followup_message`, the last response wins. Responses merge in the priority order below, so for those fields a lower-priority source overrides a higher-priority one:
Cursor supports loading hooks from third-party tools like Claude Code. See [Third Party Hooks](https://cursor.com/docs/reference/third-party-hooks.md) for details on compatibility and configuration.
```

Note the default: `failClosed` is `false`, so a crashing hook lets the action through unless set.

### 6.6 Cursor CLI permissions

https://cursor.com/docs/cli/reference/permissions and https://cursor.com/docs/cli/reference/configuration

```
Configure what the agent is allowed to do using permission tokens in your CLI configuration. Permissions are set in `~/.cursor/cli-config.json` (global) or `<project>/.cursor/cli.json` (project-specific).
**Format:** `Shell(commandBase)`
**Format:** `Read(pathOrGlob)`
**Format:** `Write(pathOrGlob)`
**Format:** `WebFetch(domainOrPattern)`
**Format:** `Mcp(server:tool)`
- Deny rules take precedence over allow rules
- Use `command:args` (e.g., `curl:*`) to match both command and arguments with globs
Only permissions can be configured at the project level. All other CLI
| `approvalMode`                        | string  | Approval mode: `allowlist`, `auto-review`, or `unrestricted`                                                           |
| `sandbox.mode`                        | string  | Sandbox mode override                                                                                                  |
| `sandbox.networkAccess`               | string  | Network access setting for sandbox mode                                                                                |
```

```json
{
  "permissions": {
    "allow": [
      "Shell(ls)",
      "Shell(git)",
      "Read(src/**/*.ts)",
      "Write(package.json)",
      "WebFetch(docs.github.com)",
      "WebFetch(*.github.com)",
      "Mcp(datadog:*)"
    ],
    "deny": [
      "Shell(rm)",
      "Read(.env*)",
      "Write(**/*.key)",
      "WebFetch(malicious-site.com)"
    ]
  }
}
```

CLI binary name in current docs is `agent` (examples: `agent --worktree ...`, `agent worker start`), https://cursor.com/docs/cli/using .

---

## 7. Bugbot

https://cursor.com/docs/bugbot

How enabled:

```
Configure Bugbot in [Automations](https://cursor.com/automations/from-cursor/bugbot).
Connect your repositories through the Cursor dashboard to start using Bugbot.
On GitHub, connecting turns Bugbot on for the repositories you grant access to. Repositories stay off when someone who isn't a team admin connects an enterprise team, or a team that already has Bugbot on. On GitLab, Bitbucket, Azure DevOps, and Origin, turn Bugbot on per repository.
Team users and admins can enable Bugbot per repository, configure allow/deny lists for reviewers, and set:
```

Triggers:

```
Bugbot analyzes PR diffs and leaves comments with explanations and fix suggestions. It runs automatically on each PR update or manually when triggered.
- Runs **automatic reviews** on every PR update
- **Manual trigger** by commenting `cursor review` or `bugbot run` on any PR. Bugbot ignores these commands when a bot account or GitHub App posts them.
- Run **only when mentioned** by commenting `cursor review` or `bugbot run`
- **Enable reviews on draft PRs** to include draft pull requests in automatic reviews
```

Blocking or not: comments plus a check that is non-blocking by default.

```
Bugbot publishes a status for each review run. On GitHub, this appears as a check named `Cursor Bugbot`. On Bitbucket, this appears as a build status with the key `cursor-bugbot`. On Azure DevOps, this appears as a status with the context `cursor-bugbot/review`. The status uses these conclusions:
- `success`: Bugbot found no issues, and there are no unresolved Bugbot comments from earlier runs.
- `neutral`: Bugbot found issues, the run was cancelled by a newer commit, or Bugbot hit an internal error. This is the default conclusion when Bugbot reports findings.
- `failure`: Bugbot found issues and the check is configured to fail on unresolved issues.
If you use branch protection, require the Bugbot check or build status to make sure Bugbot runs before merge. Requiring the status alone does not block merges on findings because findings default to `neutral`. If fail-on-unresolved-issues behavior is available for your organization, enable it to make unresolved findings produce a failing status. Bugbot does not emit a `skipped` conclusion.
```

Exact name/location of the "fail on unresolved issues" switch: UNCONFIRMED ("If ... available for your organization").

Rules file:

```
Guide reviews with team rules, repository rules, and project `.cursor/BUGBOT.md` files.
Create `.cursor/BUGBOT.md` files to provide project-specific context for reviews. Bugbot always includes the root `.cursor/BUGBOT.md` file and any additional files found while traversing upward from changed files.
Cursor [project rules](https://cursor.com/docs/rules.md) (`*.mdc` files in `.cursor/rules/`) do not apply to Bugbot runs.
When Team Rules, repository rules, and project rule files all apply, Bugbot merges them into one review-rules block. Order of inclusion: Team Rules → project .cursor/BUGBOT.md (including nested files) → learned rules → manual rules.
```

Repo config file (new vs expectation):

```yaml
# .cursor/config/bugbot.yaml
version: 1

triggers:
  drafts: false
  frequency: everyPush # everyPush | oncePerPr

review:
  effort: default # low | default | high | smart
  smartPrompt: ""
  incremental: true

prSummary:
  mode: comment # disabled | description | comment
  riskScore: true

autofix:
  mode: disabled # disabled | newBranch | existingBranch
```

```
Bugbot reads `.cursor/config/bugbot.yaml` at the repo root from the PR's base branch, the branch the PR merges into. The file must be committed and pushed to the repo, and its settings apply only to that repo. Bugbot does not read the PR head version, so a PR cannot change how Bugbot reviews itself. Use code review and `CODEOWNERS` to control who can change this file.
```

Autofix:

```
Bugbot Autofix automatically spawns a [Cloud Agent](https://cursor.com/docs/cloud-agent.md) to fix bugs found during PR reviews.
- **Off** — autofix is disabled; use manual "Fix in Cursor" or "Fix in Web" links
- **Create New Branch** (Recommended) — Push fixes to a new branch
- **Commit to Existing Branch** — Push fixes to your branch (max 3 attempts per PR to prevent loops)
Autofix uses Cloud Agent credits and is billed at your plan rates. Cloud Agent billing follows your existing [pricing plan](https://cursor.com/docs/models-and-pricing.md).
- Storage enabled (not in Legacy Privacy Mode)
```

Plans / billing:

```
Bugbot uses usage-based billing.
Bugbot pricing changed with the May 2026 pricing update. See the [announcement blog post](https://cursor.com/blog/may-2026-bugbot-changes) for background. If you're still on the old seat-based plan, see [legacy Bugbot pricing](https://cursor.com/docs/bugbot/legacy-pricing.md).
Each review is billed once, to the team or personal account that has Bugbot turned on for the repository. The team the PR author belongs to doesn't change who's billed. [Rule learning](https://cursor.com/docs/bugbot.md#learned-rules) runs also use Bugbot usage.
Bugbot Teams bills from the team's prepaid credit, or from on-demand spend on a legacy Teams plan. See the [pricing page](https://cursor.com/pricing#bugbot) for current rates.
```

Pricing-page row `AI code reviews via Bugbot`: included from Premium up, Teams and Enterprise; not on Free / Plus (https://cursor.com/pricing).

Model controls interaction (https://cursor.com/docs/enterprise/model-and-integration-management):

```
[Bugbot](https://cursor.com/docs/bugbot.md) reviews only with models your team allows. When your model settings block every model Bugbot can use, the review stops instead of running on a blocked model. On a pull request, the [Bugbot check](https://cursor.com/docs/bugbot.md#ci-check-statuses) finishes as `neutral`.
```

---

## 8. CodeRabbit

### 8.1 Install

https://docs.coderabbit.ai/getting-started/quickstart and https://docs.coderabbit.ai/platforms/github-com

```
Use your existing GitHub, GitLab, Azure DevOps, Bitbucket Cloud, or Bitbucket Data Center account to [create your CodeRabbit account](https://app.coderabbit.ai/login?free-trial=). No credit card required!
[Add repositories](https://app.coderabbit.ai/settings/repositories) that CodeRabbit should review. You control exactly which repos have access. For detailed instructions, choose your Git platform below.
If you want to authorize CodeRabbit for repositories in a GitHub organization, you need **organization owner permissions** as well.
**All repositories**: Grants access to all current and future repositories owned by this organization, including public repositories.
**Only select repositories**: Limits access to specific repositories you choose from the list.
* Actions, discussions, members, and metadata
* [Checks](https://docs.github.com/en/rest/checks/runs#create-a-check-run), code, commit statuses, issues, and pull requests
* [Workflows](https://docs.github.com/en/rest/actions/workflows)
Click **Install & Authorize** (for new integrations) or **Save** (for existing integrations).
```

First bullet is under "Read-only access:", the next two under "Read-and-write access:". The install page does not use the words "GitHub App" in the steps; the status-check page does (https://docs.coderabbit.ai/pr-reviews/status-check):

```
The GitHub App installation needs **Checks: Read and write** for [check runs](https://docs.github.com/en/rest/checks/runs#create-a-check-run), or **Commit statuses: Read and write** for [commit statuses](https://docs.github.com/en/rest/commits/statuses#create-a-commit-status).
```

### 8.2 `.coderabbit.yaml` location and schema version

https://docs.coderabbit.ai/configuration/file

```
A `.coderabbit.yaml` file at the root of your repository is the version-controlled way to configure CodeRabbit. Changes go through code review, keep history, and deploy with your code. It is the recommended approach for most teams.
`.coderabbit.yaml` and `.coderabbit.yml` behave the same. A YAML file always wins over the [TypeScript configuration](https://docs.coderabbit.ai/configuration/typescript.md).
| No `version` field | V2 |
| `version: 3` | V3 for hosted reviews of GitHub Cloud repositories on CodeRabbit Cloud |
# yaml-language-server: $schema=https://coderabbit.ai/integrations/schema.v2.json
Unknown V2 keys don't fail the review; the summary lists them as unrecognized properties. V3 treats unknown keys as errors.
```

There are now two schemas. A file without `version` is V2, and V2 is what the keys you listed belong to.

### 8.3 Confirmed V2 keys

All from https://docs.coderabbit.ai/reference/configuration (the reference escapes underscores with backslashes; quoted as fetched).

```
**reviews.profile** `enum` (default: chill)
One of the following: `quiet`, `chill`, `assertive`
**reviews.path\_filters** `array of string`
Specify file patterns to include or exclude in a review using glob patterns (e.g., `!dist/**`, `src/**`). These patterns also apply to 'git sparse-checkout', including specified patterns and ignoring excluded ones (starting with '!') when cloning the repository.
**reviews.auto\_review\.enabled** `boolean` (default: true)
**reviews.auto\_review\.drafts** `boolean` (default: false)
**reviews.auto\_review\.base\_branches** `array of string`
**reviews.auto\_approvals.enabled** `boolean` (default: false)
**Automatic approvals**: Request changes for blocking findings. Automatically approve when required threads are resolved, the latest commit is reviewed, pre-merge checks pass, and configured risk limits are satisfied. In GitLab, required discussions must be resolved.
**reviews.review\_progress** `boolean` (default: true)
**reviews.commit\_status** `boolean` (default: true)
**reviews.fail\_commit\_status** `boolean` (default: false)
**knowledge\_base.code\_guidelines.enabled** `boolean` (default: true)
**knowledge\_base.code\_guidelines.filePatterns** `array of object`
```

Note `reviews.profile` now has three values: `quiet`, `chill`, `assertive`.

V2 to V3 mapping (https://docs.coderabbit.ai/configuration/settings-map and https://docs.coderabbit.ai/configuration/file): `reviews.profile` → `reviews.behavior.profile`; `reviews.path_filters` → `reviews.behavior.path_filters`; `reviews.auto_review.enabled` unchanged; `reviews.auto_approvals.enabled` → `reviews.behavior.auto_approvals.enabled`; `knowledge_base.code_guidelines` → `reviews.behavior.code_guidelines`; `reviews.review_progress` + `reviews.commit_status` → `reviews.behavior.status.progress_updates`; `reviews.fail_commit_status` → `reviews.behavior.status.fail_on_error`.

### 8.4 Which key makes it block ("Request changes") vs only comment

`reviews.request_changes_workflow` is now a legacy alias. Current key: `reviews.auto_approvals.enabled` (default `false`). https://docs.coderabbit.ai/pr-reviews/automatic-approvals

```
With Automatic Approvals, CodeRabbit's review decision follows its feedback. CodeRabbit requests changes for blocking findings and approves the pull request when all [approval requirements](#approval-requirements) are met. Repositories that require approving reviews before merging can count CodeRabbit as one of the reviewers.
Automatic Approvals is off by default. Turn it on for a repository or an organization:
CodeRabbit also reads `reviews.request_changes_workflow` and treats it as `reviews.auto_approvals.enabled`. Use only one of the two keys. If a configuration sets both to different values, CodeRabbit turns off Automatic Approvals for that configuration and reports a configuration error.
With Automatic Approvals enabled, use `min_blocking_severity` to choose which findings cause CodeRabbit to request changes or withhold approval. Leave the setting unset to keep the default behavior, in which actionable findings block automatic approval regardless of severity.
All Platforms (This feature is available on all supported platforms: GitHub, GitLab, Azure DevOps, and Bitbucket.) | Essentials Plan (This feature is available on Essentials (formerly Pro), Team (formerly Pro+), Advanced, and Enterprise. Please refer to our pricing page for more information about our plans and features.)
```

Important side effect: the same switch also makes CodeRabbit **approve** PRs, and that approval counts toward required approvals. The docs do not offer "request changes without auto-approve" as a separate key. An explicit sentence "with it off CodeRabbit only comments": UNCONFIRMED as a quote; it follows from "Automatic Approvals adds only review decisions":

```
Automatic Approvals adds only review decisions. It does not merge the pull request, and your Git provider's other merge requirements still apply. To decide how CodeRabbit's approval combines with human reviews, see [Choose an approval policy](https://docs.coderabbit.ai/pr-reviews/approval-policies.md).
```

### 8.5 Commit status / check behaviour

https://docs.coderabbit.ai/reference/configuration and https://docs.coderabbit.ai/pr-reviews/status-check

```
On GitHub with CodeRabbit Cloud, report each review as a check run named `CodeRabbit` that shows the review's progress and outcome. When disabled, CodeRabbit posts the `CodeRabbit` commit status instead, if `commit_status` is enabled. GitLab, Azure DevOps, Bitbucket, and self-hosted CodeRabbit use the commit status.
Post a commit status named `CodeRabbit` on the pull request's latest commit. It is pending while CodeRabbit reviews and turns successful when the review ends, including when it is skipped or rate limited. Used on GitLab, Azure DevOps, Bitbucket, and self-hosted CodeRabbit, and on GitHub when `review_progress` is disabled. Require it in branch protection to keep pull requests from merging while a review is in progress.
Report a review that stops because of an error as failed, so a required `CodeRabbit` check blocks merging. When disabled, the GitHub check run ends as neutral and the commit status ends as successful, with the error in its description. Rate-limited reviews never fail.
GitHub treats a check that succeeded, was skipped, or ended as neutral as passing. A required `CodeRabbit` check therefore blocks merging while a review is in progress, when a review fails with `fail_commit_status` set to `true`, when a review is cancelled, and while no check exists. It does not block skipped or rate-limited reviews.
In a branch ruleset or branch protection rule, turn on **Require status checks to pass before merging** and add `CodeRabbit`. GitHub lists the check after CodeRabbit has reported it on a recent commit in the repository. If you select an expected source for the check, select the CodeRabbit app. GitHub matches a required check by name, so the requirement is met by the check run and also by the commit status that CodeRabbit posts when check runs are off.
```

Reading: the `CodeRabbit` check says "the review ran", it does not go red on findings. `fail_commit_status` fails it only on review errors. Blocking on findings comes from the request-changes review (8.4) or from Pre-Merge Checks (https://docs.coderabbit.ai/pr-reviews/pre-merge-checks, not read in detail).

### 8.6 Guideline files (AGENTS.md etc.)

Yes, auto-detected, on by default. https://docs.coderabbit.ai/knowledge-base/code-guidelines

```
CodeRabbit scans your repository for well-known AI coding assistant configuration files and uses their content as review criteria. If your team already writes instructions for tools like Cursor, Claude, or Windsurf, CodeRabbit picks those up automatically and enforces the same standards during code review.
| `**/AGENTS.md` | AI agent instructions |
| `**/.cursorrules` | Cursor |
| `.github/copilot-instructions.md` | GitHub Copilot |
| `**/CLAUDE.md` | Claude Code |
| `**/.claude/rules/**/*.md` | Claude Code (rules directory, see [Claude Code rules](#claude-code-rules)) |
| `**/GEMINI.md` | Gemini CLI |
| `**/.cursor/rules/*` | Cursor (rules directory) |
| `**/.windsurfrules` | Windsurf |
By default, a guideline file applies to the directory it lives in and all of its subdirectories. CodeRabbit does not apply guidelines from one part of your repository tree to unrelated paths unless you explicitly map the guideline to source-file patterns with `applyTo` in a `filePatterns` object entry.
> File names are case-sensitive. A file named `claude.md` is not matched by the `**/CLAUDE.md` pattern.
```

### 8.7 Minimal config (ASSEMBLED by me, V2; every key individually confirmed in 8.3, the combination itself is not a vendor example)

```yaml
# yaml-language-server: $schema=https://coderabbit.ai/integrations/schema.v2.json
language: en-US
reviews:
  profile: chill
  auto_review:
    enabled: true
    drafts: false
  path_filters:
    - "!src/generated/**"
  auto_approvals:
    enabled: false
  commit_status: true
  fail_commit_status: false
knowledge_base:
  code_guidelines:
    enabled: true
```

All values shown are the documented defaults except `path_filters`. Setting `auto_approvals.enabled: true` is what turns on request-changes (and approvals).

---

## UNCONFIRMED / changed vs expectation

Changed vs what the brief assumed:

1. Cursor plans and pricing are restructured ("The X Subscription"): individual Free / Plus / Premium / Super / Ultra, business Teams / Enterprise. Team admin dashboard and billing links point at `grok.com/dashboard`. Legacy Teams seats (Standard / Premium) still exist with "on-demand usage" and a "team-wide spend limit".
2. Spend-limit vocabulary changed: "monthly additional usage limit" (team), "default monthly limit per member", "per-member overrides", **Additional usage credits**, **Auto Top-up**. "On-demand usage" is legacy wording.
3. Auto-run is now "Run Modes": **Auto-review** (default since 3.6), **Allowlist**, **Run Everything**. "Ask Every Time" and "Run in Sandbox" are deprecated / folded in (3.5). Settings path: **Settings > Agents > Approvals & Execution**.
4. Allowlists live in files: `~/.cursor/permissions.json` and `<project-dir>/.cursor/permissions.json` (`terminalAllowlist`, `mcpAllowlist`, `autoRun`), sandbox in `sandbox.json`. No deterministic editor denylist documented.
5. Worktrees: UI-native feature is only in the Agents Window; in the IDE it is slash commands `/worktree`, `/best-of-n`, `/apply-worktree`, `/delete-worktree`. `worktrees.json` keys are `setup-worktree`, `setup-worktree-unix`, `setup-worktree-windows`. Cleanup: `cursor.worktreeMaxCount` default 25 per machine, `cursor.worktreeCleanupIntervalHours` 6 in the example. No "Apply" button wording in the docs; the documented term is `/apply-worktree` or "bring the result back into your main workspace".
6. MDM key is `AllowedTeamId` (singular), setting `cursorAuth.allowedTeamId`; "Allowed Team IDs" is only the section heading.
7. CLI: project-level permissions file is `<project>/.cursor/cli.json`, global is `~/.cursor/cli-config.json`; the binary in examples is `agent`.
8. Bugbot: billing is usage-based since May 2026 (seat-based is legacy); new repo file `.cursor/config/bugbot.yaml`; manual triggers are `cursor review` and `bugbot run`; check is `neutral` on findings by default.
9. Cloud agents: internet is open by default; three modes **Allow all network access** / **Default + allowlist** / **Allowlist only**; only Enterprise can **Lock Network Access Policy**. "Redacted Secrets" renamed "Runtime Secrets". Self-hosted exists: "Self-Hosted Machines" (My Machines; Team Pools need Enterprise).
10. CodeRabbit: `reviews.request_changes_workflow` is a legacy alias of `reviews.auto_approvals.enabled`, and that switch also auto-approves. Config has V2 and V3 schemas (V3 only for hosted GitHub Cloud). `reviews.profile` has a third value `quiet`. On GitHub Cloud the default signal is a check run (`reviews.review_progress`), `commit_status` is the fallback.

UNCONFIRMED (looked for, not found; pages checked in brackets):

- OIDC SSO setup steps: only the pricing label `SAML/OIDC SSO` exists; the SSO page speaks of SAML 2.0. [account/teams/sso, enterprise/identity-and-access-management, pricing]
- Exact label of the "enforce Privacy Mode" switch in the dashboard; docs give only the steps. [enterprise/privacy-and-data-governance, account/teams/dashboard, enterprise/security-hardening, cursor.com/security]
- Per-member spend limits on plain Teams: docs disagree (see 1.7). [account/teams/pricing, account/teams/members, account/teams/dashboard, help/account-and-billing/spend-limits, pricing table]
- Analytics API on Teams: docs disagree (see 1.6). [account/teams/dashboard, account/teams/analytics, account/teams/analytics-api]
- Whether the client honours `AllowedTeamId` on a Teams plan: gating is stated only as "enterprises can enforce" and "Advanced identity controls are available on Enterprise". [enterprise/identity-and-access-management, enterprise/deployment-patterns, account/teams/dashboard]
- Per-permission read/write levels of the Cursor GitHub App: the table lists purposes only. [integrations/github, cloud-agent/security-network, cloud-agent/security]
- Windows sandbox mechanism. [agent/security/run-modes, reference/sandbox]
- A deterministic editor command denylist: none documented. [reference/permissions, agent/security/run-modes, enterprise/deployment-patterns]
- Name and location of Bugbot's "fail on unresolved issues" setting. [bugbot]
- A vendor sentence saying CodeRabbit "only comments" when Automatic Approvals is off. [pr-reviews/automatic-approvals, pr-reviews/approval-policies, reference/configuration]
- Full enum of `egressMode` in environment.json: two values seen in the schema description, the rest not copied. [schemas/environment.schema.json]

Not looked at:

- CodeRabbit Pre-Merge Checks (https://docs.coderabbit.ai/pr-reviews/pre-merge-checks) and the V3 reference in detail (V3 key names here come from the settings map and the status-check note).
- cursor.com/changelog; version facts come from the docs pages' own changelog tables.
- Cursor pages for GitLab / Bitbucket / Azure DevOps integrations, Organizations, service accounts.
