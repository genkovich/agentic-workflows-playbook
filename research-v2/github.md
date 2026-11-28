# GitHub / GitHub Copilot facts, verified against primary GitHub sources (retrieved 2026-11-28)

## How this was sourced (read first)

- Quotes were extracted from the docs source repository `github/docs` (the repo docs.github.com is built from), commit `6dd875c27b0a1262bb71679e979059c80ff8de72`, dated Fri Nov 27 2026, with `{% data variables... %}` / `{% data reusables... %}` expanded locally, and from rendered pages via `https://docs.github.com/api/article/body?pathname=/en/enterprise-cloud@latest/...` (REST pages are rendered-only).
- Cross-check done on 2026-11-28: every docs page cited below was then fetched rendered from docs.github.com, and 505 of 527 quoted lines were matched against the rendered text. The 22 not matched are: `product:` / `permissions:` frontmatter strings (not part of the article-body API; 5 of them were spot-checked on the rendered HTML and match, the rest are taken from the docs source only), lines containing `[AUTOTITLE](/path)` (the site renders the link title instead), two lines that exist only in the free-pro-team version (marked below), and the training-policy reusable (1.6).
- Formatting differences vs the site: `[AUTOTITLE](/path)` is an unexpanded link title; octicons are shown as `[gear]`, `[copilot]` etc.; numbered steps are all written `1.` in the source.
- "Which plans" strings are the `product:` frontmatter of each page (this is what the site shows in the "Who can use this feature?" box).
- `gh` flag descriptions come from cli.github.com/manual (official GitHub CLI manual, but NOT one of the four requested domains; flagged where used).
- github.com/features/copilot/plans: the "For businesses" tab and the REST docs "GitHub CLI" example tab are client-rendered; both were read with a real browser (Playwright) on 2026-11-28.
- Every fenced snippet is verbatim. Lines starting with `>>` inside this file are my notes, not quotes.

---

## 0. Big changes vs. a 2025-era mental model

1. Billing: "premium requests" are legacy. Since June 1, 2026 Copilot uses usage-based billing in **GitHub AI Credits** (1 AI credit = $0.01 USD).
2. Naming: "Copilot coding agent" was renamed **Copilot cloud agent** (April 2026). On top of that there is a newer umbrella experience called **Copilot in the cloud** (paid plans, from October 28, 2026). Docs use both names today.
3. Where the agent runs: no longer only GitHub Actions. Three environments: **Cloud** (cloud sandbox), **Actions**, **Environments** (remote custom). Cloud is the default only in the new Copilot in the cloud experience; in the older cloud agent experience web entry points default to Actions, and issue assignment runs on Actions. `copilot-setup-steps.yml`, self-hosted/larger runners apply to **Actions** sessions only.
4. Plans: new individual plan **Copilot Max** ($100), and an enterprise billing model called **Copilot access** ($0 seat for GHEC-licensed users, no included credits).
5. Copilot code review: still "Comment" by default, but approvals can now be switched on (off by default).
6. Rulesets: new default-on setting **Require an additional approval for unattributed Copilot pull requests** (public preview).
7. Actions: **workflow dependency lockfiles** are now documented as stronger than SHA pinning.

---

## 1. Copilot plans: Business vs Enterprise, admin controls

### 1.1 Plans and prices

URL: https://docs.github.com/en/copilot/get-started/plans

```
**GitHub Copilot Business**: [Subscribe to Copilot Business](https://github.com/github-copilot/purchase).
* Made for organizations and enterprises, this plan offers centralized management and Copilot policy control for organization members.
```
```
**GitHub Copilot Enterprise**: [Subscribe to Copilot Enterprise](https://github.com/github-copilot/purchase).
* Designed for enterprises using GitHub Enterprise Cloud. This plan includes all the features of Copilot Business, offers a larger monthly pool of AI credits, plus additional enterprise-grade capabilities.
```
```
**Copilot access**: Available to eligible enterprises.
* Provides the same feature and model eligibility as Copilot Enterprise, with a $0 seat charge for users with a GitHub Enterprise Cloud license or $10 USD per user per month for Copilot Standalone. Metered usage is billed separately, with no included allowance.
```
```
> Copilot is not currently available for GitHub Enterprise Server.
```

Table "GitHub AI Credits allowance by plan" (same page, section "Organization and enterprise plans"):

| Plan | Price per granted seat per month | GitHub AI Credits per user per month |
| --- | --- | --- |
| Copilot Business | $19 USD | 1,900 |
| Copilot Enterprise | $39 USD | 3,900 |

```
These licenses contribute credits to a shared pool, and usage beyond the pool is charged at $0.01 USD per AI credit.
```
```
* **With included credits**: Copilot Business and Copilot Enterprise charge a monthly fee per seat and include a shared pool of AI credits. Copilot Enterprise includes more credits per seat and priority access to new models and features. Usage beyond the shared pool is billed separately.
```

Marketing page https://github.com/features/copilot/plans, tab "For businesses" (read in a browser; one card line per row):
```
Business
For teams that want pooled credits and control.
Access control, budget control, and governance
IP indemnity and data privacy
1,900 credits per user
```
```
Enterprise
For org-wide rollout and larger pooled credits.
Everything in Business and:
Priority access to new models and features
2,000 more credits per user
```
>> "Compare features" table on that tab, group `Policies and management`: rows `Public code filter with code referencing`, `Enterprise-grade security`, `IP indemnity`, `User management in github.com`, `Usage metrics`, `SAML SSO authentication` are all "Included" for both Business and Enterprise. No row differs between the two plans except credits. `Pooled usage` row: `Included AI credits are shared org-wide with admin controls for spending.`

>> docs.github.com plans page feature matrix (sections "Agents", "Customization", "Other features") shows NO feature difference between "Copilot Business" and "Copilot Enterprise and Copilot access": every row is a check for both. Rows, verbatim names: `Copilot in the cloud`, `Agent mode`, `Copilot code review`, `Model Context Protocol (MCP)`, `Third-party Agents (public preview)`, `Repository and personal custom instructions`, `Organization custom instructions`, `Prompt files`, `Block suggestions matching public code`, `Exclude specified files from Copilot`, `Organization-wide policy management`, `Copilot pull request summaries`, `Audit logs`, `Content exclusion`, `Copilot CLI`, `The Copilot app`. In the overview table the "Models" column differs: Business = `Access to premium models`, Enterprise = `Priority access to premium models`.
>> For individual plans the same page shows `Organization-wide policy management`, `Content exclusion`, `Exclude specified files from Copilot`, `Organization custom instructions` = not included on Free/Student/Pro/Pro+/Max.

### 1.2 Policy management

URL: https://docs.github.com/en/copilot/concepts/enterprise/policies

```
You will find policies for GitHub Copilot on your enterprise's **[copilot] AI controls** tab or in your organization's settings. Policies control which GitHub Copilot features, agents, and models your users can access, and how they can use those features. For example, a policy controls whether users can use Copilot CLI.
```
```
In an enterprise, policies are set at the enterprise level first. For most policies, enterprise administrators can either explicitly enable or disable a policy, or let organizations decide.
```
```
Generally, policies only apply to users on your Copilot plan. A user is governed by the policies of the enterprise or organization where they receive a Copilot Business or Copilot Enterprise license.
```
```
A user's individual plan is cancelled when they are added to a Copilot Business or Copilot Enterprise plan, so a user's personal policies cannot conflict with an enterprise's or organization's.
```

Menu path (enterprise). URL: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies
Who can use: `permissions: Enterprise owners`, `product: 'Copilot Enterprise or Copilot Business'`

```
1. At the top of the page, click **[copilot] AI controls**.
1. Navigate to the page containing the policies you want to manage:
   * To view policies for **AI agents**, in the sidebar, click [agent] **Agents**.
   * To view administration, privacy, model, billing, and usage policies for **Copilot**, in the sidebar, click [copilot] **Copilot**.
   * To view policies for **Copilot** features and clients, in the sidebar, click [copilot] **Copilot**, then, under "Features & clients," click **Configure features & clients**.
   * To view policies for **Model Context Protocol (MCP)**, in the sidebar, click [mcp] **MCP**.
```

### 1.3 Content exclusion

URL: https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion
Who can use (enterprise-cloud version): `Organizations and enterprises with a Copilot Business or Copilot Enterprise plan.`

```
You can configure content exclusion to make Copilot ignore certain files. When you exclude content from Copilot:

* Inline suggestions will not be available in the affected files.
* The content in affected files will not inform inline suggestions in other files.
* The content in affected files will not inform Copilot's responses.
* Affected files will not be reviewed in a Copilot code review.
```
```
Content exclusion is not a filesystem security boundary and cannot guarantee prevention of every form of file access. It is a guardrail for the tools that GitHub controls, and is not guaranteed to be respected by third-party MCP servers or clients.
```
>> Support table on that page lists `Copilot in the cloud` and `Copilot code review` as supported under "Chat and agent support".

How to set. URL: https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot
```
1. In the sidebar, under "Code, planning, and automation", click **[copilot] Copilot** then click **Content exclusion**.
```
```
1. In the box following "Paths to exclude in this repository," enter the paths to files from which Copilot should be excluded.
```
```yaml
# Ignore all files whose names begin with `secret` anywhere in this repository.
- "secret*"

# Ignore files whose names end with `.cfg` anywhere in this repository.
- "*.cfg"

# Ignore all files in or below the `/scripts` directory of this repository.
- "/scripts/**"
```
Organization level (same page):
```
1. In the left sidebar, click **[copilot] Copilot** then click **Content exclusion**.
1. In the box following "Repositories and paths to exclude," enter the details of files from which Copilot should be excluded.
```
```yaml
"*":
  - "**/.env"
```

### 1.4 Audit logs

URL: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs
Who can use: `product: 'Copilot Business or Copilot Enterprise'`, `permissions: Enterprise owners or users with the "Read enterprise audit logs" custom role`

```
You can use the audit log to review actions taken in your enterprise. The audit log includes a record of:

* Changes to your Copilot plan, such as changes to settings and policies or a user losing or receiving a license
* Agent activity on the GitHub website

The audit log does **not** include client session data, such as the prompts a user sends to Copilot locally. A custom solution is required to access this data: for example, some companies use custom hooks to send Copilot CLI events to their own logging service.
```
```
Use the `action:copilot` search term to view all events related to your Copilot plan.
```
```
To view a record of agent activity, use the `actor:Copilot` search term. See [AUTOTITLE](/copilot/reference/enterprise-administrators/agentic-audit-log-events).
```
```
The audit log retains events for the last 180 days. We recommend streaming the audit log to a Security Information and Event Management (SIEM) platform, where you can view long-term history and set up alerts for anomalous activity.
```

### 1.5 Usage metrics (dashboard + API)

Concept URL: https://docs.github.com/en/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics
```
Use the dashboards to explore trends across your enterprise and organizations:

* The usage metrics dashboard shows adoption and engagement trends.
* The code generation dashboard breaks down code generated by users and agents.
* The impact dashboard connects adoption depth with pull request output.
```
```
For custom reporting or long-term storage, use the usage metrics APIs and NDJSON exports. The APIs provide enterprise- and organization-scoped reports with repository- and user-level detail.
```

Dashboard URL: https://docs.github.com/en/copilot/how-tos/administer-copilot/view-usage-and-adoption (title: `Viewing the Copilot usage metrics dashboard`)
```
To access Copilot usage metrics, the **"Copilot usage metrics"** policy must be enabled:
```
```
1. Click the **Insights** tab.
1. In the left sidebar, click **Copilot usage**.
```

API URL: https://docs.github.com/en/rest/copilot/copilot-usage-metrics (title: `REST API endpoints for Copilot usage metrics`)
```
To enable these endpoints, the "Copilot usage metrics" policy must be set to **Enabled everywhere** for the enterprise.
```
```
GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-1-day
```
>> Endpoint headings on that page: `Get Copilot enterprise usage metrics for a specific day`, `Get Copilot enterprise usage metrics`, `Get Copilot enterprise repository report for a specific day`, `Get Copilot enterprise user-teams report for a specific day`, `Get Copilot users usage metrics for a specific day`, `Get Copilot users usage metrics`, `Get Copilot usage records for an enterprise`, `Get Copilot organization usage metrics for a specific day`, `Get Copilot organization usage metrics`, `Get Copilot organization repository report for a specific day`, `Get Copilot organization user-teams report for a specific day`, `Get Copilot organization users usage metrics for a specific day`, `Get Copilot organization users usage metrics`.

### 1.6 "Not used for training" statement

URL: https://docs.github.com/en/copilot/reference/ai-models/model-hosting
```
GitHub does not use Copilot Business or Copilot Enterprise customer data to train AI models.
```
Same page, individual plans (changed in 2026):
```
When these models are cloud hosted, GitHub may use Copilot interaction data for individual subscribers—that is, users on Copilot Free, Copilot Pro, Copilot Pro+, and Copilot Max plans—to train and improve AI models, in accordance with our [AUTOTITLE](/free-pro-team@latest/site-policy/privacy-policies/github-general-privacy-statement) and applicable user settings. This may include prompts (inputs), suggestions (outputs), and code snippets generated during Copilot sessions.
```
Docs reusable `data/reusables/copilot/model-training-policy.md` (in the docs source it is included by one page, https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies, free-pro-team version; not re-checked on the rendered site):
```
> GitHub does not use Copilot Business or Copilot Enterprise customer data to train AI models. Copilot Business and Copilot Enterprise customers' data is protected under GitHub's Data Protection Agreement, which prohibits such use without customer authorization.
```
```
Starting on April 24, 2026, if you have a **Copilot Free**, **Copilot Pro**, **Copilot Pro+**, or **Copilot Max** plan, GitHub may use your interactions with GitHub features and services—including inputs, outputs, code snippets, and associated context—to train and improve AI models.
```
Marketing page https://github.com/features/copilot/plans (FAQ):
```
In addition, for Individual subscribers only: GitHub may use Copilot interaction data — including prompts (inputs), suggestions (outputs), and code snippets generated during Copilot sessions — to train and improve AI models.
```

### 1.7 Model access policies

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models
```
As an enterprise or organization owner, you can enable or disable access to AI models for members with a Copilot Enterprise or Copilot Business seat.
```
>> REST page for this exists in the page list: `/en/rest/copilot/copilot-model-policy-management` (not fetched, endpoints UNCONFIRMED).

### 1.8 Budgets / spending limits (replaces "premium request budgets")

URL: https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets (title: `Budgets for usage-based billing`)
Who can use: `product: 'Copilot Business, Copilot Enterprise, or the Copilot access plan for eligible enterprises'`
```
permissions: 'Enterprise owners and billing managers can set all budget controls. Organization owners can set organization-level budgets.'
```
```
Budget controls govern individual AI credit consumption and metered spending. They let you set per-user limits and spending limits for organizations, cost centers, or your enterprise.
```
```
The user-level budget (ULB) caps how many AI credits a single user can consume in a billing cycle, whether usage is metered or drawn from an included pool. ULBs always enforce a hard stop. A $0 USD ULB immediately blocks features that consume AI credits.
```
```
* **Universal user-level budget:** A default budget applied to every Copilot-licensed user in your enterprise. This is your primary tool for setting a baseline consumption limit.
```
```
* **Individual user-level budget:** A budget set for a specific user, which overrides both the universal default and any cost center user-level budget. Use this for power users who need higher limits, or to restrict specific users to a lower amount.
```
```
Organization budgets are the only budget option available to organization owners. They can only further restrict usage below any budget set by an enterprise admin, and they cannot override a higher-level budget.
```
```
> The enterprise budget does not cap license fees. For example, 400 Copilot Business licenses cost $7,600 USD per month. An enforced $5,000 USD enterprise budget allows up to $12,600 USD in combined license and metered charges, not $5,000 USD, unless cost center exclusion allows additional spending.
```
Where budgets are set. URL: https://docs.github.com/en/billing/how-tos/set-up-budgets
```
1. Click **Budgets and alerts**.
```
```
1. In the "Budgets and alerts" view, click **New budget**.
1. Under "Budget Type" select **Product-level budget**, **SKU-level budget**, or **Bundled AI credits budget**.
```
```
   To stop any usage and further spending once the budget limit is reached, select **Stop usage when budget limit is reached**, if available. This option is not available for user-level budgets, which always enforce a hard stop.
```
```
   >[!IMPORTANT] If you do not select **Stop usage when budget limit is reached**, you will be notified by email if you exceed your budget, but usage **will not** be stopped.
```
>> The page reaches "Budgets and alerts" via **Billing & Licensing** in the enterprise/organization account. Individual user-level budgets can carry an expiry (`expires_at` in the REST API, https://docs.github.com/en/rest/billing/budgets, not fetched).

>> Hard-stop column of the comparison table: user-level budgets = `Always`; cost center / organization budget = `Only if "Stop usage when budget limit is reached" is enabled`.

What is billed. URL: https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing (title: `Usage-based billing for organizations and enterprises`)
```
Each token is priced based on the model used, and the total is converted into AI credits, where 1 AI credit = $0.01 USD.
```
```
The following features consume AI credits:

* Copilot Chat
* Copilot CLI
* Copilot cloud agent
* Copilot Spaces
* Spark
* Third-party coding agents

Inline code completions and next edit suggestions are **not** billed in AI credits and remain unlimited. They remain available when a user has a $0 USD budget or reaches an enforced spending limit.
```
```
The **AI credits paid usage** policy is enabled by default for Copilot Business, Copilot Enterprise, and Copilot access.
```
```
Included AI credits do not carry over between months. Unused credits are forfeited, and the pool resets to the full monthly amount at 00:00:00 UTC on the first day of each calendar month.
```
Legacy status of premium requests. URL: https://docs.github.com/en/copilot/reference/copilot-billing/request-based-billing-legacy/model-multipliers-for-annual-plans
```
Model multipliers are a concept specific to the legacy premium request-based billing system, and **do not apply**
```
>> (sentence continues: "to GitHub's new usage-based billing model."; same page states the move to usage-based billing happened on June 1, 2026.)

### 1.9 Copilot in the cloud / cloud agent availability and policy

URL: https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-copilot-in-the-cloud
```
The **Copilot in the cloud** policy determines:

* Whether users can access the chat interface or assign work to Copilot on the GitHub website and GitHub Mobile
* Whether users can start sessions in cloud sandboxes from local clients (Copilot CLI and the Copilot app)
```
```
Copilot in the cloud is enabled by default for organization members assigned a GitHub Copilot Enterprise or Copilot Business license by your organization.
```
```
* For the "Copilot in the cloud" policy, select "Enabled".
* Optionally, for the "MCP servers on GitHub.com" policy, select "Enabled".
```
```
By default, GitHub's cloud agent is available in all repositories in an organization where **Copilot in the cloud** is enabled. However, you can block the agent from being used in some or all repositories owned by your organization.
```
```
1. In the sidebar, under "Code, planning, and automation", click **[copilot] Copilot**, and then click **Cloud**.
1. Use the "Repository access" control to define which repositories allow the agent.
```
```
Once the agent is enabled for a repository, any user with access to Copilot and write permission for the repository can delegate work to Copilot.
```
From the policies concept page (https://docs.github.com/en/copilot/concepts/enterprise/policies):
```
A small number of policies work differently and govern a setting for everyone. For example, you can block Copilot in the cloud for all users in your enterprise's repositories.
```

### 1.10 Code review availability

URL: https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review
```
Organization members **without a Copilot license** can use Copilot code review on GitHub.com. An enterprise administrator or organization owner must enable it. This capability is available to organizations on **Copilot Business** and **Copilot Enterprise** plans, and to organizations in enterprises that use **Copilot access**. The organization doesn't need to assign any Copilot licenses.
```
```
1. **AI credits paid usage**. Enable this policy first. It allows the enterprise or organization to incur charges for Copilot code review AI credits usage.
1. **Allow members without a Copilot license to use Copilot code review in GitHub.com**. This sub-policy enables Copilot code review for users without a license.
```
(more in section 3)

### 1.11 MCP policy / allowlist / registry

URL: https://docs.github.com/en/copilot/concepts/enterprise/mcp-management (title: `MCP server usage in your company`)
```
The **MCP servers in Copilot** policy defines whether MCP servers can run at all across Copilot clients. We recommend keeping this policy enabled and, if necessary, restricting the MCP servers that users can run to an approved list.
```
```
The recommended method for creating an allowlist is to use your enterprise's `managed-settings.json` file. This allows you to apply settings across clients that users cannot override.

Alternatively, you can host your own MCP registry and restrict access to servers in the registry. However, this method has weaker enforcement than `managed-settings.json`.
```
>> Comparison table there: Custom registry = `Public preview, not prioritized for development`, `Less secure matching, based on name or ID only. Users can bypass the restriction by editing configuration files.`

URL: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist
Who can use: `permissions: Enterprise owners`, `product: 'Copilot Enterprise or Copilot Business'`
```
`allowedMcpServers` and `deniedMcpServers` apply to MCP servers defined in user settings and repository settings, but **don't** apply to MCP servers defined in repository custom agent profiles.
```
```
* If you currently restrict MCP servers to a custom registry, we recommend turning off this restriction to avoid conflicts with your new allowlist and maintain a single source of truth. Set the **Restrict MCP access to registry servers** policy to **Allow all**, and optionally clear the value for **MCP Registry URL**.
```
```
1. Create a `managed-settings.json` file for your enterprise. Most enterprises store this file in a `.github-private` repository. You can also install it directly on users' machines using mobile device management.
```
```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" },
    { "serverCommand": ["npx", "@playwright/mcp@latest"] },
    { "serverCommand": ["cmd", "/c", "uvx", "markitdown-mcp"] }
  ],
  "deniedMcpServers": [
    {
      "serverCommand": [
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/"
      ]
    }
  ]
}
```
Note from the enterprise policies page:
```
> The **MCP servers in Copilot** policy controls use where MCP server support is generally available (GA). This policy does not control access and permissions for the GitHub MCP server in third-party host applications (like Cursor, Windsurf or Claude).
```

### 1.12 SSO / SCIM / EMU come from GitHub Enterprise Cloud, not from the Copilot plan

URL: https://docs.github.com/en/get-started/learning-about-github/githubs-plans (section "GitHub Enterprise")
```
In addition to the features available with GitHub Team, GitHub Enterprise includes:
```
```
* Authentication with SAML single sign-on
* Access provisioning with SAML or SCIM
```
```
* The option to provision and manage the user accounts for your developers, by using Enterprise Managed Users.
```
https://github.com/pricing, "Enterprise" card ($21 USD per user / month), verbatim list items: `Enterprise Managed Users`, `User provisioning through SCIM`, `SAML single sign-on`, `Audit Log API`, `Environment protection rules`, `Repository rules`, `GitHub Copilot access`, `Agent governance`.

URL: https://docs.github.com/en/enterprise-cloud@latest/admin/managing-iam/understanding-iam-for-enterprises/about-saml-for-enterprise-iam
```
> SAML SSO does not replace the normal sign-in process for GitHub. Unless you use Enterprise Managed Users, members will continue to sign into their personal accounts on GitHub.com, and each personal account will be linked to an external identity in your IdP.
```
URL: https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/identity-and-access-management/enterprise-managed-users
```
* Your IdP **provisions new user accounts** on GitHub, with access to your enterprise.
* Users must **authenticate on your IdP** to access your enterprise's resources on GitHub.
```
```
* Managed user accounts **cannot create public content** or collaborate outside your enterprise.
```
Marketing page https://github.com/features/copilot/plans: row `SAML SSO authentication` is "Included" for Business and Enterprise with this footnote (verbatim):
```
Authentication with SAML single sign-on (SSO) available for organizations using GitHub Enterprise Cloud.
```
>> The docs plans page also says Copilot Enterprise is "Designed for enterprises using GitHub Enterprise Cloud" (quoted in 1.1). SCIM is not mentioned on the Copilot plans page at all; it is listed only as a GitHub Enterprise feature (above).

### 1.13 Stopping personal Copilot accounts on the corporate network

Two documented mechanisms. The `X-GitHub-Copilot-...` header approach is NOT in today's docs: a case-insensitive search for `X-GitHub-Copilot` over the whole docs source (content + data) returns 0 hits. (`Copilot-Integration-Id` appears only in two Copilot SDK pages, as an attribution header, not as an access control.)

(a) Copilot subscription-based network routing (firewall allow/block by hostname).
URL: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/manage-network-access (title: `Managing GitHub Copilot access to your enterprise's network`)
Who can use: `permissions: Enterprise owners`, `product: 'Copilot Business, Copilot Enterprise, or the Copilot access plan for eligible enterprises'`
```
On GitHub.com, enterprise and organization owners can use their network firewall to control which GitHub Copilot plans members can use. Allow the endpoints for your organization's or enterprise's plan and block the endpoint for personal plans.
```
```
1. Update your corporate network firewall to include one, or both, of these paths in your allowlist:
    * For a Copilot Business plan, add `*.business.githubcopilot.com`
    * For a Copilot Enterprise plan or the Copilot access billing model, add `*.enterprise.githubcopilot.com`
```
```
1. Update your corporate network firewall to include `*.individual.githubcopilot.com` in your blocklist.
```
```
If your enterprise is hosted on GHE.com, use the data residency domains in that reference instead. Subscription-based network routing is not supported there.
```
Allowlist reference (https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) row for `https://*.githubcopilot.com/*`:
```
Do not add this URL to your allowlist if you are using subscription-based network routing.
```

(b) Enterprise access restrictions via injected header (requires Enterprise Managed Users).
URL: https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/hardening-security-for-your-enterprise/restricting-access-to-githubcom-using-a-corporate-proxy
Who can use: `product: 'Enterprises with Enterprise Managed Users on GitHub.com'`
```
If you use Enterprise Managed Users, you can block users on your network from authenticating to GitHub.com with accounts that are not members of your enterprise. This helps reduce the risk of your company's data being exposed to the public.
```
```
1. Under [gear] **Settings**, click **Authentication security**.
1. In the "Enterprise access restrictions" section, select **Enable enterprise access restrictions**.
```
```text
sec-GitHub-allowed-enterprise: ENTERPRISE-ID
```
>> Supported-endpoints table on that page includes: `*.githubcopilot.com` | `Traffic required for certain GitHub Copilot features`.

---

## 2. Copilot cloud agent (formerly coding agent) / Copilot in the cloud

### 2.1 Official name

Changelog 2026-04-01, https://github.blog/changelog/2026-04-01-research-plan-and-code-with-copilot-cloud-agent/
```
Copilot cloud agent (formerly known as Copilot coding agent) is no longer limited to pull-request workflows, unlocking a broader range of ways to put Copilot to work.
```
Changelog 2026-04-10, https://github.blog/changelog/2026-04-10-copilot-usage-metrics-now-aggregate-copilot-cloud-agent-active-user-counts/
```
Note: We’ve recently renamed Copilot coding agent to Copilot cloud agent.
```
Docs variables (github/docs `data/variables/copilot.yml`): `copilot_cloud_agent: 'Copilot cloud agent'`, `copilot_in_the_cloud: 'GitHub Copilot in the cloud'`.

Second layer, "Copilot in the cloud". URL: https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github
```
> Starting October 28, 2026, the new Copilot in the cloud experience on GitHub.com and GitHub Mobile is available to users with a paid Copilot plan, subject to applicable organization and enterprise policies. Users on Copilot Free plans will continue to use the old Copilot Chat experience.
```
```
This article explains both the newer Copilot in the cloud experience and the older Copilot cloud agent plus Copilot Chat experience.
```
Comparison table on that page (row "Policies"): older = `Separate policies for Copilot features such as cloud agent and Copilot Chat in GitHub.`; new = `A single organization and enterprise policy for Copilot in the cloud on GitHub.com and GitHub Mobile.`
>> Leftovers of the old name: REST path `PUT /enterprises/{enterprise}/copilot/policies/coding_agent` (https://docs.github.com/en/rest/copilot/copilot-coding-agent-management, page title is `REST API endpoints for Copilot cloud agent management`); docs slug `configure-runner-for-coding-agent`.

### 2.2 Where it runs

URL: https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes
```
Copilot can run a session in one of these environments:

* **Cloud**: Copilot runs the session in a cloud sandbox that GitHub hosts.
* **Actions**: Copilot cloud agent runs the session in a GitHub Actions job, on a GitHub-hosted runner or a runner that you configure.
```
```
Where you can choose between **Cloud** and **Actions**, **Cloud** is the default. You choose the environment when the session starts, and you can't change it afterward. To use a different environment, start a new session.
```
```
Choose **Actions** if your repository depends on customizations that only work on GitHub Actions, such as setup steps, larger or self-hosted runners, or a Windows development environment. Otherwise, use **Cloud**.
```
```
A cloud sandbox is an isolated Linux environment that GitHub creates for a Copilot session.
```
Default differs between the two experiences. Comparison table, row "Default environment", https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github (first cell = older "Copilot cloud agent plus Copilot Chat experience", second = "Copilot in the cloud"):
```
| **Default environment** | All web entry points for agents, including a repository's **Agents** tab, default to an GitHub Actions-based environment. | Cloud is the default where an environment choice is offered. Defaults can vary by workflow, so check the selected environment before starting. |
```
```
When starting a session from Copilot Chat, you can't choose an environment; your session runs on GitHub Actions automatically.
```
>> (that last sentence is in the section "The older experience")

From https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github:
```
In Copilot in the cloud, you have three environment choices: Cloud (a cloud sandbox), GitHub Actions-based, and Remote (a connection to a custom environment).
```
```
* **Session duration**: Each Copilot session that runs on GitHub Actions has a maximum execution time of 59 minutes. This limit cannot be extended or bypassed. If a task exceeds the limit, the session stops.
```
```
* **Branches and pull requests**: In GitHub Actions-based sessions and cloud sandbox sessions, Copilot can only work on one branch at a time and can open one pull request per task.
```
>> Issue assignment still runs on Actions. From the MCP page (2.9): "Connectors are not yet supported in sessions running on GitHub Actions, such as those started by assigning an issue to Copilot."

### 2.3 Triggers

URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github (title: `Using Copilot in the cloud on GitHub`)
```
* Your Copilot [home] home page at [github.com/copilot]
```
```
* The **[agent] Agents** tab or panel in a repository.
```
Environment picker (same page):
```
1. Open **[sliders] Environment** to choose where Copilot runs.
   * **Cloud**: (default) Run in a GitHub-hosted cloud sandbox.
   * **Actions**: Run in an GitHub Actions-based environment. If you've previously selected a Chat session context, you cannot select this environment for the session.
   * **Environments**: Expand the list and select one of the listed remote environments.
```
Assign an issue:
```
You can ask Copilot to start working on an issue by assigning the issue to Copilot. Copilot will start working on the task, raise a pull request, then request a review from you when it's finished.
```
```
1. In the right side menu, click **Assignees**.
1. Click **Copilot** from assignees list.
```
```
   > When you assign an issue to Copilot, it gets sent the issue title, description, any comments that currently exist, and any additional instructions you provide. After assigning the issue, Copilot will not be aware of, and therefore won't react to, any further comments that are added to the issue.
```
`@copilot` in a PR:
```
You can mention `@copilot` in a comment on any pull request to ask Copilot to make changes. This works on pull requests created by Copilot and on pull requests you or others created.
```
```
Copilot only responds to comments from people who have write access to the repository.
```
From chat:
```
1. Type `/task` to ask Copilot to create a pull request, and give details of what you want Copilot to change.
```
Dashboard:
```
1. Click the **[agent] Task** button.
```
GitHub CLI. URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-from-cli
```
> The `agent-task` command set is only available in v2.80.0 or later of the GitHub CLI. This command set is a public preview and is subject to change.
```
```
You can start a new Copilot cloud agent session with the `gh agent-task create` command.
```
```
* Provide the prompt (`gh agent-task create "Example prompt"`)
* Choose a base branch, instead of using the repository's default branch (`--base`)
* Select a repository, instead of targeting the current repository (`--repo`)
* Follow the session log in real time (`--follow`)
```
Copilot CLI into a cloud sandbox (about-cloud-sandboxes page):
```shell
copilot --cloud
```
MCP. URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-with-mcp
```
1. Ensure the `create_pull_request_with_copilot` tool is enabled.
```
```
> * This capability is only available on the remote GitHub MCP Server and host applications where remote MCP Servers are supported.
```
Integrations (page titles, all under https://docs.github.com/en/copilot/how-tos/copilot-integrations/): `Integrating Copilot cloud agent with Slack`, `Integrating Copilot cloud agent with Teams`, `Integrating Copilot cloud agent with Jira`, `Integrating Copilot cloud agent with Linear`, `Integrating Copilot cloud agent with Azure Boards`.
Other documented entry points (page list): `use-cloud-agent-via-the-api`, `use-cloud-agent-on-mobile`, `use-cloud-agent-from-raycast`, `use-cloud-agent-in-your-ide`, `create-automations` (schedule / event triggered). Security campaigns can also assign code scanning alerts to Copilot.

### 2.4 `copilot-setup-steps.yml`

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment (title: `Configure the development environment for agents on GitHub Actions`)
```
You can customize Copilot's environment by creating a special GitHub Actions workflow file, located at `.github/workflows/copilot-setup-steps.yml` within your repository.

This customization applies only when Copilot runs on GitHub Actions. It doesn't apply to sessions that run in a cloud sandbox.

A `copilot-setup-steps.yml` file looks like a normal GitHub Actions workflow file, but must contain a single `copilot-setup-steps` job. The steps in this job will be executed in GitHub Actions before Copilot starts working.
```
```
> The `copilot-setup-steps.yml` workflow won't trigger unless it's present on your default branch.
```
```yaml
name: "Copilot Setup Steps"

# Automatically run the setup steps when they are changed to allow for easy validation, and
# allow manual testing through the repository's "Actions" tab
on:
  workflow_dispatch:
  push:
    paths:
      - .github/workflows/copilot-setup-steps.yml
  pull_request:
    paths:
      - .github/workflows/copilot-setup-steps.yml

jobs:
  # The job MUST be called `copilot-setup-steps` or it will not be picked up by Copilot.
  copilot-setup-steps:
    runs-on: ubuntu-latest

    # Set the permissions to the lowest permissions possible needed for your steps.
    # Copilot will be given its own token for its operations.
    permissions:
      # If you want to clone the repository as part of your setup steps, for example to install dependencies, you'll need the `contents: read` permission.
      # If you don't clone the repository in your setup steps, Copilot will do this for you automatically after the steps complete.
      contents: read

    # You can define any steps you want, and they will run before the agent starts.
    # If you do not check out your code, Copilot will do this for you.
    steps:
      # ...
```
```
In your `copilot-setup-steps.yml` file, you can only customize the following settings of the `copilot-setup-steps` job. If you try to customize other settings, your changes will be ignored.

* `steps` (see above)
* `permissions` (see above)
* `runs-on` (see below)
* `services`
* `snapshot`
* `timeout-minutes` (maximum value: `59`)
```
```
If any setup step fails by returning a non-zero exit code, Copilot will skip the remaining setup steps and begin working with the current state of its development environment.
```
Self-hosted runners for the agent (same page):
```
We recommend that you only use Copilot cloud agent with ephemeral, single-use runners that are not reused for multiple jobs. Most customers set this up using ARC (Actions Runner Controller) or the GitHub Actions Runner Scale Set Client.
```
```
2. Disable Copilot cloud agent's integrated firewall in your repository settings. The firewall is not compatible with self-hosted runners. Unless this is disabled, use of Copilot cloud agent will be blocked.
```
```
> Copilot cloud agent is only compatible with Ubuntu x64 and Windows 64-bit runners. Runners with macOS or other operating systems are not supported.
```
>> In the source the numbered step is written `1.` (auto-numbered list); it renders as step 2.

### 2.5 Firewall

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall (title: `Customizing or disabling the firewall for GitHub Copilot`)
```
> Firewall configuration is managed from the "Internet access" settings tab, which covers both Copilot cloud agent and Copilot code review. Previous configurations saved as Actions variables will be maintained on that page.
```
```
By default, Copilot's access to the internet is limited by a firewall.
```
```
The firewall always allows access to a number of hosts that Copilot uses to interact with GitHub. By default, a recommended allowlist is also enabled to allow the agent to download dependencies.
```
```
The recommended allowlist, enabled by default, allows access to:

* Common operating system package repositories (for example, Debian, Ubuntu, Red Hat).
* Common container registries (for example, Docker Hub, Azure Container Registry, AWS Elastic Container Registry).
* Packages registries used by popular programming languages (C#, Dart, Go, Haskell, Java, JavaScript, Perl, PHP, Python, Ruby, Rust, Swift).
* Common certificate authorities (to allow SSL certificates to be validated).
* Hosts used to download web browsers for the Playwright MCP server.
```
Limitations:
```
* **Limited process coverage**: The firewall applies to processes started by the agent through its Bash tool. In cloud sandboxes, it also applies to the built-in Playwright Model Context Protocol (MCP) server and its browser processes, so browser network requests are subject to the configured firewall rules. The firewall does not apply directly to other MCP servers, including repository-configured replacements for the built-in Playwright server, or to processes started in configured Copilot setup steps.
```
```
* **Bypass potential**: Sophisticated attacks may bypass the firewall, potentially allowing unauthorized network access and data exfiltration.

These limitations mean that the firewall provides protection for common scenarios, but should not be considered a comprehensive security solution.
```
Customize (organization):
```
 In the sidebar, under "Code, planning, and automation", click **[copilot] Copilot**, and then click **Internet access**.
```
```
1. Under "Internet access", set the **Enable firewall** setting to **Enabled**, **Disabled**, or **Let repositories decide** (default).
```
```
1. Under "Internet access", set the **Recommended allowlist** setting to **Enabled**, **Disabled**, or **Let repositories decide** (default).
```
```
1. Under "Internet access", set the **Allow repository custom rules** setting to **Enabled** (default) or **Disabled**.
```
```
1. In the "Copilot in the cloud" or "Copilot code review" section, click **Organization custom allowlist**.
```
Customize (repository):
```
1. In the sidebar, under "Code, planning, and automation", click **Copilot** then **Internet access**.
```
```
 * **Domains** (for example, `packages.contoso.corp`). Traffic will be allowed to the specified domain and any subdomains.
```
```
> Disabling the firewall will allow Copilot to connect to any host, increasing risks of exfiltration of code or other sensitive information.
```
Windows (environment page, 2.4):
```
Copilot cloud agent's integrated firewall is not compatible with Windows, so we recommend that you only use self-hosted runners or larger GitHub-hosted runners with Azure private networking where you can implement your own network controls.
```

### 2.6 Built-in guardrails (branch, draft PR, workflow approval, self-approval)

URL: https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations (title: `Risks and mitigations for GitHub Copilot cloud agent`)
```
* **Limits who can trigger the agent.** Only users with write access to the repository can trigger Copilot cloud agent to work. Comments from users without write access are never presented to the agent.
* **Limits the branch the agent can push to.** Copilot cloud agent only has the ability to push to a single branch. When the agent is triggered by mentioning `@copilot` on an existing pull request, Copilot has write access to the pull request's branch. In other cases, a new `copilot/` branch is created for Copilot, and the agent can only push to that branch. The agent is also subject to any branch protections and required checks for the working repository.
* **Limits the agent's credentials.** Copilot cloud agent can only perform simple push operations. It cannot directly run `git push` or other Git commands.
* **Requires human review before merging.** Draft pull requests created by Copilot cloud agent must be reviewed and merged by a human. Copilot cloud agent cannot mark its pull requests as "Ready for review" and cannot approve or merge a pull request.
* **Restricts GitHub Actions workflow runs.** By default, workflows are not triggered until Copilot cloud agent's code is reviewed and a user with write access to the repository clicks the **Approve and run workflows** button. Optionally, you can configure Copilot to allow workflows to run automatically.
```
```
* **Prevents the user who asked Copilot cloud agent to create a pull request from approving it.** This maintains the expected controls in the "Required approvals" rule and branch protection.
```
```
* **Requires an additional approval when a pull request isn't attributed to a person.** When Copilot cloud agent opens a pull request under its own app identity, one more approval is required before it can be merged, as long as the repository already requires at least one approval. This is enabled by default in rulesets, where administrators can turn it off, and always applies to branch protection rules.
```
```
By default, Copilot cloud agent checks code it generates for security issues and gets a second opinion on its code with Copilot code review.
```
```
* **CodeQL** is used to identify code security issues.
* Newly introduced dependencies are checked against the **GitHub Advisory Database** for malware advisories, and for any CVSS-rated High or Critical vulnerabilities.
* **Secret scanning** is used to detect sensitive information such as API keys, tokens, and other secrets.
```
```
To mitigate this risk, GitHub **filters hidden characters before passing user input to Copilot cloud agent**: For example, text entered as an HTML comment in an issue or pull request comment is not passed to Copilot cloud agent.
```
```
* Copilot cloud agent's commits are authored by Copilot, with the developer who assigned the issue or requested the change to the pull request marked as the co-author.
* Copilot cloud agent's commits are signed, so they appear as "Verified" on GitHub.
```
>> (both bullets continue with an explanatory sentence on the page)

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/review-copilot-output
```
> If your repository requires pull request approvals, **your approval of a Copilot pull request won't count** toward the required number. Another reviewer must approve the pull request before it can be merged.
```
```
By default, GitHub Actions workflows will not run automatically when Copilot pushes changes to a pull request.
```
```
To allow GitHub Actions workflows to run, click the **Approve and run workflows** button in the pull request's merge box.
```
Turning that off. URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/configuring-agent-settings
```
> [!WARNING] Allowing GitHub Actions workflows to run without approval may allow unreviewed code written by Copilot to gain write access to your repository or access your GitHub Actions secrets.
```
```
1. On the "Copilot in the cloud" page, in the "Policies" section, disable the **Require approval for workflow runs** setting.
```
Rulesets can block the agent. URL: https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github
```
* **Repository rules**: A ruleset or branch protection rule can prevent Copilot from creating or updating pull requests. Repository administrators can configure a ruleset bypass for Copilot.
```

### 2.7 Repository instructions it reads

URL: https://docs.github.com/en/copilot/reference/custom-instructions-support (section "GitHub.com", row "Copilot cloud agent"; HTML tags stripped)
```
Repository-wide instructions (using the .github/copilot-instructions.md file).
Path-specific instructions (using .github/instructions/**/*.instructions.md files).
Agent instructions (using AGENTS.md, CLAUDE.md or GEMINI.md files).
```
URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
```
  You can create one or more `AGENTS.md` files, stored anywhere within the repository. When Copilot is working, the nearest `AGENTS.md` file in the directory tree will take precedence.
```
```
  Alternatively, you can use a single `CLAUDE.md` or `GEMINI.md` file stored in the root of the repository.
```
```
1. Optionally, to prevent the file from being used by either Copilot cloud agent or Copilot code review, add the `excludeAgent` keyword to the frontmatter block. Use either `"code-review"` or `"cloud-agent"`.
```

### 2.8 Custom agents

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents
```
1. Click [copilot], then click **[plus] Create an agent**. This will open a template agent profile called `my-agent.agent.md` in the `.github/agents` directory of your target repository.
```
```
   > Organization owners can create organization-level custom agents in the organization's `.github` or `.github-private` repository that are available across all repositories within their organization. Enterprise owners can create enterprise-level custom agents in the `.github-private` repository of an organization designated in enterprise settings, available across all organizations in the enterprise.
```
```
1. If you are creating an organization or enterprise-level custom agent, delete the `.github/` portion of the file path to move your template to the root `agents` directory.
```

### 2.9 MCP config location

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers (title: `Configure MCP servers for your repository`)
```
As a repository administrator, you can configure MCP servers for use within your repository. You do this using a JSON-formatted configuration that specifies the details of the MCP servers you want to use. You enter the JSON configuration directly into the settings for the repository on GitHub.com.
```
```
This repository-level MCP configuration is shared by Copilot cloud agent (including automations) and Copilot code review.
```
```
1. In the sidebar, under "Code, planning, and automation", click **Copilot** then **MCP servers**.
1. On the "Model Context Protocol (MCP)" page, add your configuration in the "MCP configuration" section.
```
```
The GitHub MCP server and Playwright MCP server are enabled by default. You can add your own MCP servers alongside these defaults.
```
```
> Once you've configured an MCP server, Copilot will be able to use the tools provided by the server autonomously, and will not ask for your approval before using them.
```
```
1. If your MCP server requires a variable, key, or secret, add an Agents secret or variable with a name prefixed with `COPILOT_MCP_`. Only Agents secrets and variables with names prefixed with `COPILOT_MCP_` will be available to your MCP configuration.
```
```
You configure MCP servers using a special JSON format. The JSON must contain an `mcpServers` object, where the key is the name of the MCP server (for example, `sentry`), and the value is an object with the configuration for that MCP server.
```
```
* For MCP servers configured in repository settings or custom agent profiles, Copilot cloud agent and Copilot code review do not currently support remote servers that use OAuth for authentication and authorization.
```
Plugins for cloud sessions (configuring-agent-settings page):
```
To configure plugins for Copilot in the cloud, add the marketplace and plugin to `.github/copilot/settings.json` in the repository.
```

### 2.10 Plans

`product:` of https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github:
```
Copilot in the cloud is enabled by default for all paid Copilot plans.
The agent is available in all repositories stored on GitHub, except repositories owned by managed user accounts and where it has been explicitly disabled.
```
`product:` of the CLI and MCP pages:
```
Copilot cloud agent is available for all paid Copilot plans.
```
>> Plans page matrix: `Copilot in the cloud` = not included on Copilot Free; included on Student, Pro, Pro+, Max, Business, Enterprise.

### 2.11 Billing

- AI credits: "Copilot cloud agent" is in the list of features that consume AI credits (quoted in 1.8).
- Compute. URL: https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github
```
In the Copilot in the cloud experience, cloud and GitHub Actions compute draw on the same monthly GitHub account allowance, separate from AI credits.
```
URL: https://docs.github.com/en/billing/concepts/product-billing/cloud-and-local-sandboxes
```
A cloud sandbox session incurs charges across three meters:

* **Compute**: the time a cloud sandbox session is running.
* **Memory**: the memory allocated to a cloud sandbox session while it is running.
* **Storage**: snapshot storage for stopped sessions.
```
```
* **Standard GitHub-hosted runners** for private or internal repositories, and **cloud sandbox compute and memory**, on all plans.
```
```
* Self-hosted runners.
```
>> (that last bullet sits under "The following usage remains free independently and does not reduce the included compute usage")

---

## 3. Copilot code review

### 3.1 Requesting

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review
```
1. Under "Reviewers" in the right sidebar, next to **Copilot**, click **Request**.
```
```
To manually request a re-review, click the [sync] button next to Copilot's name in the **Reviewers** menu.
```
GitHub CLI. URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review
```
gh pr create --reviewer @copilot
```
```
gh pr edit PR-NUMBER --add-reviewer @copilot
```

### 3.2 "Comment" review, approvals

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review (same sentence on .../use-code-review)
```
By default, Copilot leaves a "Comment" review, not an "Approve" review or a "Request changes" review. This means that, by default, Copilot's reviews do not count toward required approvals for the pull request. However, if configured to do so, Copilot can leave "Approve" reviews.
```
URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review (section "Pull request approvals from Copilot")
```
Every Copilot code review includes an approval assessment in the overview comment, indicating whether Copilot considers the pull request ready to approve. On its own, this assessment does not count toward merge requirements.

When approvals are enabled, Copilot can submit an approving review that satisfies your repository's required-approval rule the same way a teammate's approval would. If new commits are pushed after Copilot approves, the approval is dismissed, and you can re-request a review.
```
```
Approvals are off by default and can be configured at the enterprise, organization, and repository levels. Repository administrators can also use file paths to control which Copilot approvals count toward merge requirements.
```
>> So "never approves/blocks" is no longer strictly true. Default = Comment only; "Request changes" is never mentioned as an option; approvals are opt-in.

### 3.3 Automatic review via rulesets

URL: https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review (title: `Configuring code review by GitHub Copilot`)
```
1. Click **New ruleset**.
1. Click **New branch ruleset**.
```
```
1. Under "Branch rules," select **Automatically request Copilot code review**.
1. Optionally, if you want Copilot to review all new pushes to the pull request, select **Review new pushes**.

   If this option is not selected, Copilot will only review the pull request once.
1. Optionally, if you want Copilot to review pull requests while they are still drafts, select the **Review draft pull requests**.
```
REST rule type (https://docs.github.com/en/rest/repos/rules): `copilot_code_review` with parameters `review_on_push`, `review_draft_pull_requests`.
```
    Request Copilot code review for new pull requests automatically if the author has access to Copilot code review and AI credits.
```
Per-user setting (same configure-code-review page):
```
1. In the sidebar, under **[copilot] Copilot**, click **Code review**.
1. Enable **Automatic Copilot code review**.
```
```
> Configuring automatic code review is available on the Copilot Pro, Copilot Pro+, and Copilot Max plans, and with a Copilot Business or Copilot Enterprise license. It is not available for managed user accounts.
```
```
A pull request can qualify for automatic review from several independent sources: your user settings, repository rulesets, or organization rulesets. These sources are evaluated separately. If more than one source applies, Copilot still posts a single review.
```
Review effort levels (same page): `**Lite**`, `**Balanced**`, `**Max**`, `**Adaptive**` (Adaptive: `currently in public preview`).

### 3.4 Instruction files

URL: https://docs.github.com/en/copilot/reference/custom-instructions-support (section "GitHub.com", row "Copilot code review"; HTML tags stripped)
```
Agent instructions (using AGENTS.md, CLAUDE.md, GEMINI.md or REVIEW.md files).
```
>> same row also lists repository-wide `.github/copilot-instructions.md` and path-specific `.github/instructions/**/*.instructions.md`.
URL: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review
```
Copilot code review also reads custom instructions from `CLAUDE.md`, `GEMINI.md`, and `REVIEW.md` files in your repository, if they exist.
```
Environment file:
```
* `.github/workflows/copilot-code-review.yml`: We recommend creating this file if you want to configure Copilot code review's environment independently of Copilot cloud agent. If this file is present in your repository, it is used for Copilot code review instead of `copilot-setup-steps.yml`.
```

### 3.5 Plans and billing

`product:` of https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review:
```
Available for all paid [Copilot plans]
```
>> Plans page: Copilot Free = `Only "Review selection" in VS Code`.
```
Code reviews have two cost components: AI credits for the model interaction (the review itself), and GitHub Actions minutes for the agentic capabilities (context gathering and tool use).
```
```
Copilot code review uses GitHub Actions to run the agentic capabilities, including full project context gathering and passing suggestions to Copilot cloud agent. By default, Copilot code review uses standard GitHub-hosted runners.
```
```
When a repository automatically requests a review billed to a member, AI credits consumption is attributed to the pull request author. If another user manually requests a review, consumption is attributed to that user instead.
```
```
If an administrator has not saved a billing choice, eligible reviews associated with members who have paid Copilot licenses are billed to the organization that owns the repository.
```

---

## 4. Rulesets / branch protection

### 4.1 Availability

URL: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
```
Rulesets are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, and GitHub Enterprise Cloud.
```
Push rulesets (https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets; enterprise-cloud version of the sentence):
```
Push rulesets are available for the GitHub Enterprise Cloud plan in internal and private repositories, forks of repositories that have push rulesets enabled, and organizations in your enterprise.
```
free-pro-team version of the same sentence:
```
Push rulesets are available for the GitHub Team plan in internal and private repositories, and forks of repositories that have push rulesets enabled.
```
```
A ruleset is a named list of rules that applies to a repository or to multiple repositories in an organization for customers on GitHub Team and GitHub Enterprise plans. You can have up to 75 rulesets per repository, and 75 organization-wide rulesets.
```
From the available-rules page (section "Metadata restrictions", https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets):
```
Organizations on a GitHub Enterprise plan can access additional rules to control how commit metadata must be formatted.
```

### 4.2 Rule names (H2 headings of "Available rules for rulesets", verbatim)

`Restrict creations`, `Restrict updates`, `Restrict deletions`, `Require linear history`, `Require merge queue`, `Require deployments to succeed before merging`, `Require signed commits`, `Require a pull request before merging`, `Require status checks to pass before merging`, `Block force pushes`, `Require secret scanning alerts are resolved`, `Require code scanning results`, `Require code quality results`, `Require license compliance results before merging`, `Restrict code coverage`, `Require workflows to pass before merging`, `Metadata restrictions`, `Restrict file paths`, `Restrict file path length`, `Restrict file extensions`, `Restrict file size`.

```
If selected, only users with bypass permissions can delete branches or tags whose name matches the pattern you specify. This rule is selected by default.
```
```
You can prevent users from force pushing to the targeted branches or tags. This rule is enabled by default.
```

"Require a pull request before merging" sub-settings. The rulesets page names only some of them in bold; the rest are prose:
```
> [!NOTE] If you select **Dismiss stale pull request approvals when new commits are pushed** and/or **Require approval of the most recent reviewable push**, manually creating the merge commit for a pull request and pushing it directly to a protected branch will fail, unless the contents of the merge exactly match the merge generated by GitHub for the pull request.
```
```
Optionally, you can choose to require reviews from code owners. If you do, any pull request that modifies content with a code owner must be approved by that code owner before the pull request can be merged into the protected branch. Note that if code has multiple owners, an approval from _any_ of the code owners will be sufficient to meet this requirement.
```
```
Optionally, you can require all comments on the pull request to be resolved before it can be merged to a branch.
```
```
**Require an additional approval for unattributed Copilot pull requests** is enabled by default, for both new and existing rulesets. When Copilot opens a pull request that isn't attributed to a person, the ruleset requires one more approval than the number you configured.
```
```
Optionally, you can require review or approval from specific teams when a pull request changes certain files or directories. You can specify up to 15 different teams, and for each team you can require a certain number of approvals from team members.
```
>> Exact UI labels "Required approvals", "Require review from Code Owners", "Require conversation resolution before merging" as *ruleset* checkbox labels: UNCONFIRMED in ruleset docs ("Required approvals" appears only as `the "Required approvals" rule` on the Copilot risks page and `Required approvals can be set from 0 (zero) to 10.` for required reviewers). They ARE the documented labels in classic branch protection (4.5). Use the REST parameter names (4.4) for anything that must be exact.

Merge queue:
```
> * This rule is not available for rulesets created at the organization level.
```
URL: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue
```
Pull request merge queues are available in any public repository owned by an organization, or in private repositories owned by organizations using GitHub Enterprise Cloud.
```

Push rules:
```
Prevent commits that include changes in specified file paths from being pushed to the repository. Limit is 200 entries and up to 200 characters in each entry.
```
```
Prevent commits that include files with specified file extensions from being pushed to the repository. Limit is 200 entries and up to 200 characters in each entry.
```
```
Prevent commits that exceed a specified file size limit from being pushed to the repository.
```
Push rulesets overview (reusable shown on https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets):
```
With push rulesets, you can block pushes to a private or internal repository and that repository's entire fork network based on file extensions, file path lengths, file and folder paths, and file sizes.

Push rules do not require any branch targeting because they apply to every push to the repository.
```

### 4.3 Bypass list

Source: reusable `data/reusables/repositories/rulesets-bypass-step.md`, shown on https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository
```
* Repository admins, organization owners, and enterprise owners
* The maintain or write role, or custom repository roles based on the write role
```
```
* GitHub Apps
* Dependabot.
```
```
* Copilot cloud agent.
```
```
1. To grant bypass permissions for the ruleset, in the "Bypass list" section, click **[plus] Add bypass**.
1. In the "Add bypass" modal dialog that appears, search for the role, team, or app you would like to grant bypass permissions, then select the role, team, or app from the "Suggestions" section and click **Add Selected**.
```
>> "Copilot cloud agent" bypass entry is in the enterprise-cloud version of the page only (`ifversion ghec`).

### 4.4 REST: create a ruleset

URL: https://docs.github.com/en/rest/repos/rules#create-a-repository-ruleset
```
POST /repos/{owner}/{repo}/rulesets
```
Documented example, "GitHub CLI" tab of the code example (client-rendered tab; captured in a browser on 2026-11-28):
```shell
gh api \
  --method POST \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2026-03-10" \
  /repos/OWNER/REPO/rulesets \
  --input - <<< '{
  "name": "super cool ruleset",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [
    {
      "actor_id": 234,
      "actor_type": "Team",
      "bypass_mode": "always"
    }
  ],
  "conditions": {
    "ref_name": {
      "include": [
        "refs/heads/main",
        "refs/heads/master"
      ],
      "exclude": [
        "refs/heads/dev*"
      ]
    }
  },
  "rules": [
    {
      "type": "commit_author_email_pattern",
      "parameters": {
        "operator": "contains",
        "pattern": "github"
      }
    }
  ]
}'
```
Same example, "cURL" tab (as returned by the docs article API, which omits the standard headers):
```curl
curl -L \
  -X POST \
  https://api.github.com/repos/OWNER/REPO/rulesets \
  -d '{
  "name": "super cool ruleset",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [
    {
      "actor_id": 234,
      "actor_type": "Team",
      "bypass_mode": "always"
    }
  ],
  "conditions": {
    "ref_name": {
      "include": [
        "refs/heads/main",
        "refs/heads/master"
      ],
      "exclude": [
        "refs/heads/dev*"
      ]
    }
  },
  "rules": [
    {
      "type": "commit_author_email_pattern",
      "parameters": {
        "operator": "contains",
        "pattern": "github"
      }
    }
  ]
}'
```
Schema facts from the same page:
```
* `target`: string, enum: `branch`, `tag`, `push`, `repository`
```
```
* `enforcement`: required, string, enum: `disabled`, `active`, `evaluate`
```
```
  * `bypass_mode`: string, enum: `always`, `pull_request`, `exempt`, default: `"always"`
```
`pull_request` rule parameters (verbatim names and descriptions):
```
      - **`dismiss_stale_reviews_on_push`** (boolean) (required)
        New, reviewable commits pushed will dismiss previous pull request review approvals.
```
```
      - **`require_code_owner_review`** (boolean) (required)
        Require an approving review in pull requests that modify files that have a designated code owner.
      - **`require_extra_approval_for_unattributed_changes`** (boolean)
        When Copilot opens a pull request without a human collaborator, require one more approving review if a non-zero approval count is required.
      - **`require_last_push_approval`** (boolean) (required)
        Whether the most recent reviewable push must be approved by someone other than the person who pushed it.
      - **`required_approving_review_count`** (integer) (required)
        The number of approving reviews that are required before a pull request can be merged.
      - **`required_review_thread_resolution`** (boolean) (required)
        All conversations on code must be resolved before a pull request can be merged.
```
Other rule `type` values on the page: `required_status_checks` (param `strict_required_status_checks_policy`), `non_fast_forward` (`Prevent users with push access from force pushing to refs.`), `merge_queue`, `required_signatures`, `copilot_code_review`, `file_path_restriction`, `file_extension_restriction`, `max_file_size`.
>> The docs body example uses a `commit_author_email_pattern` rule. A body with a `pull_request` rule is not shown as an example; build it from the parameter names above (all five `(required)` booleans/integer must be present).

### 4.5 Classic branch protection labels

URL: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
Bold labels on that page: `**Require a pull request before merging**`, `**Require approvals**`, `**Required number of approvals before merging**`, `**Dismiss stale pull request approvals when new commits are pushed**`, `**Require review from Code Owners**`, `**Restrict who can dismiss pull request reviews**`, `**Require approval of the most recent reviewable push**`, `**Require status checks to pass before merging**`, `**Require branches to be up to date before merging**`, `**Require conversation resolution before merging**`, `**Require signed commits**`, `**Require linear history**`, `**Require merge queue**`, `**Require deployments to succeed before merging**`, `**Lock branch**`, `**Do not allow bypassing the above settings**`, `**Restrict who can push to matching branches**`, `**Allow force pushes**`, `**Allow deletions**`.
```
Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations. Protected branches are also available in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server.
```

---

## 5. CODEOWNERS

URL: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
```
To use a CODEOWNERS file, create a new file called `CODEOWNERS` in the `.github/`, root, or `docs/` directory of the repository, in the branch where you'd like to add the code owners. If `CODEOWNERS` files exist in more than one of those locations, GitHub will search for them in that order and use the first one it finds.
```
```
To trigger review requests, pull requests use the version of `CODEOWNERS` from the base branch of the pull request.
```
```
CODEOWNERS files must be under 3 MB in size. A CODEOWNERS file over this limit will not be loaded, which means that code owner information is not shown and the appropriate code owners will not be requested to review changes in a pull request.
```
```
A CODEOWNERS file uses a pattern that follows most of the same rules used in [gitignore](https://git-scm.com/docs/gitignore#_pattern_format) files. The pattern is followed by one or more GitHub usernames or team names using the standard `@username` or `@org/team-name` format. Users and teams must have explicit `write` access to the repository, even if the team's members already have access.
```
```
CODEOWNERS paths are case sensitive, because GitHub uses a case sensitive file system.
```
```
If any line in your CODEOWNERS file contains invalid syntax, that line will be skipped.
```
Last match wins (from the example file on the page):
```
*       @global-owner1 @global-owner2

# Order is important; the last matching pattern takes the most
# precedence. When someone opens a pull request that only
# modifies JS files, only @js-owner and not the global
# owner(s) will be requested for a review.
*.js    @js-owner #This is an inline comment.
```
```
Code owners are not automatically requested to review draft pull requests.
```
Protecting CODEOWNERS itself:
```
To protect a repository fully against unauthorized changes, you also need to define an owner for the CODEOWNERS file itself. The most secure method is to define a CODEOWNERS file in the `.github` directory of the repository and define the repository owner as the owner of either the CODEOWNERS file (``/.github/CODEOWNERS @owner_username``) or the whole directory (``/.github/ @owner_username``).
```
Workflows directory. URL: https://docs.github.com/en/actions/reference/security/secure-use (section "Using `CODEOWNERS` to monitor changes")
```
You can use the `CODEOWNERS` feature to control how changes are made to your workflow files. For example, if all your workflow files are stored  `.github/workflows`, you can add this directory to the code owners list, so that any proposed changes to these files will first require approval from a designated reviewer.
```
>> Docs give no literal line for workflows. Following the documented syntax, the lines would be `/.github/workflows/ @org/platform-team` and `/.github/CODEOWNERS @org/platform-team` (my construction from the documented patterns `/.github/ @owner_username` and `/docs/ @doctocat`).
Availability:
```
You can define code owners in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server.
```

---

## 6. Secret scanning and push protection

### 6.1 Packaging

URL: https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security
```
You must be on a GitHub Team or GitHub Enterprise plan in order to purchase GitHub Code Security or GitHub Secret Protection.
```
```
You get the following features with GitHub Secret Protection:

* **Secret scanning**: Detect secrets, for example keys and tokens, that have been checked into a repository and receive alerts.
```
```
* **Custom patterns**: Detect and prevent leaks for organization-specific secrets.
* **Delegated bypass for push protection** and **Delegated alert dismissal**:  Implement an approval process for better control over who in your enterprise can perform sensitive actions, supporting governance at scale.
```
Availability table "GitHub Secret Protection" (columns: Public repository without Secret Protection / Private repository without / Public or private with):

| | Public, without | Private, without | With Secret Protection |
| --- | --- | --- | --- |
| Secret scanning | yes | no | yes |
| Push protection | yes | no | yes |
| AI-detected secrets | no | no | yes |
| Custom patterns | no | no | yes |
| Delegated bypass for push protection | no | no | yes |
| Security campaigns | no | no | yes |
| Security overview | no | no | yes |

"GitHub Code Security" list on the same page, verbatim bullets start with: `**Code scanning**`, `**CodeQL CLI**`, `**Copilot Autofix**`, `**AI Scan**`, `**Security campaigns**`, `**Custom auto-triage rules for Dependabot**`, `**Dependency review**`, `**Security overview**`.
```
GitHub has many features that help you improve and maintain the quality of your code. Some of these are included in all plans, such as dependency graph and Dependabot alerts.
```

### 6.2 Enabling

Repository. URL: https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection
```
1. If you have not already enabled Secret Protection, to the right of "Secret Protection", click **Enable**.
1. In the "Secret Protection" section, to the right of "Push protection", click **Enable**.
```
>> Preceding step on GitHub.com/GHEC reads: In the "Security and quality" section of the sidebar, click **Advanced Security** (the source has a version switch `Security and quality` / `Security`; the `security-and-quality-tab` flag is on for fpt and ghec).

Organization, via security configurations. URL: https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/create-custom-configuration
Who: `permissions: 'Organization owners, security managers, and organization members with the **admin** role'`
```
1. In the "Security" section of the sidebar, select the **[codescan] Advanced Security** dropdown menu, then click **Configurations**.
1. In the "Security configurations" section, click **New configuration**.
1. To configure groups of security features for your repositories, click **Custom configuration**.
```
```
    * **Push protection**. To learn about push protection, see [AUTOTITLE](/code-security/concepts/secret-security/push-protection).
```
```
    * **Prevent direct alert dismissals**.
```
Applying it. URL: https://docs.github.com/en/code-security/how-tos/secure-at-scale/configure-organization-security/establish-complete-coverage/apply-custom-configuration
```
1. Click the **Repositories** tab.
```
```
     * After selecting the current page of repositories, "25 of NUMBER selected", to select _all_ repositories in your organization that match any filters you have applied, click **Select all**.
1. Select the **Apply configuration** [triangle-down] dropdown menu, then click **YOUR-CONFIGURATION-NAME**.
```
```
> The default security configuration for an organization is only automatically applied to new repositories created in your organization. If a repository is transferred into your organization, you will still need to apply an appropriate security configuration to the repository manually.
```
>> The "GitHub-recommended configuration" page was not located in the current docs tree: UNCONFIRMED whether that name still exists.

### 6.3 Delegated bypass

URL: https://docs.github.com/en/code-security/how-tos/secure-your-secrets/manage-bypass-requests/enable-delegated-bypass
```
Delegated bypass for push protection lets you define who can push commits containing secrets and adds an approval process for other contributors.
```
```
1. Under "Push protection," to the right of "Who can bypass push protection for secret scanning," select the dropdown menu, then click **Specific roles or teams**.
1. Under "Bypass list," click **Add role or team**.
```
```
> If an organization or enterprise owner configures delegated bypass at the organization or enterprise level, the repository-level settings are disabled.
```

### 6.4 Custom patterns

URL: https://docs.github.com/en/code-security/concepts/secret-security/custom-patterns
```
Custom patterns for secret scanning are defined as regular expressions, and can be created at the enterprise, organization, or repository level. You can also enable push protection for custom patterns, stopping those secrets from ever reaching your repository.
```

### 6.5 Push protection for users

URL: https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/manage-user-push-protection
Who: `product: 'Push protection for users is on by default for public repositories'`
```
1. In the "Security" section of the sidebar, click **[codescan] Code security**.
1. Under "User", to the right of "Push protection for yourself", update your settings.
```
Concept. URL: https://docs.github.com/en/code-security/concepts/secret-security/push-protection
```
Push protection is a secret scanning feature designed to prevent hardcoded credentials, such as secrets or tokens, from ever being pushed to your repository. Rather than alerting you to credential leaks after the fact, push protection blocks pushes that contain secrets _before_ they reach your repository.
```

---

## 7. Actions security

### 7.1 `GITHUB_TOKEN` default permissions

Repository setting. URL: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository
```
1. Under "Workflow permissions", choose whether you want the `GITHUB_TOKEN` to have read and write access for all permissions (the permissive setting), or just read access for the `contents` and `packages` permissions (the restricted setting).
```
```
By default, when you create a new repository in your personal account, `GITHUB_TOKEN` only has read access for the `contents` and `packages` scopes. If you create a new repository in an organization, the setting is inherited from what is configured in the organization settings.
```
```
1. Under "Workflow permissions", use the **Allow GitHub Actions to create and approve pull requests** setting to configure whether `GITHUB_TOKEN` can create and approve pull requests.
```
```
By default, when you create a new repository in your personal account, workflows are not allowed to create or approve pull requests.
```
Exact option labels (enterprise policy page). URL: https://docs.github.com/en/enterprise-cloud@latest/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise
```
* **Read and write permissions:** The default permissions for the `GITHUB_TOKEN` depend on when the enterprise or organization was created:
  * **Created on or after February 2, 2023** – Defaults to **read-only** access for all scopes.
  * **Created before February 2, 2023** – Defaults to **read and write** access for all scopes.
* **Read repository contents and packages permissions:** By default, `GITHUB_TOKEN` has only read access for the `contents` and `packages` scopes. The more permissive setting cannot be chosen as the default for individual organizations or repositories.
```
```
**Allow GitHub Actions to create and approve pull requests** is disabled by default. If you enable this setting, `GITHUB_TOKEN` can create and approve pull requests.
```
Organization menu path (https://docs.github.com/en/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization):
```
1. In the left sidebar, click **[play] Actions**, then click **General**.
```

### 7.2 `permissions:` key

URL: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax (section `permissions`)
```
You can use `permissions` to modify the default permissions granted to the `GITHUB_TOKEN`, adding or removing access as required, so that you only allow the minimum required access.
```
```
For each of the available permissions, shown in the table below, you can assign one of the access levels: `read` (if applicable), `write`, or `none`. `write` includes `read`. If you specify the access for any of these permissions, all of those that are not specified are set to `none`.
```
```
permissions: read-all
```
```
permissions: {}
```
Minimal `contents: read` example as documented (dependency review workflow, see section 9):
```yaml
permissions:
  contents: read
```
New 2026 behaviour. URL: https://docs.github.com/en/actions/concepts/security/github_token
```
* `pull_request` events with the `opened`, `synchronize`, or `reopened` activity types: when a workflow using `GITHUB_TOKEN` creates or updates a pull request, the resulting `pull_request` event creates workflow runs in an **approval-required** state. The pull request displays a banner in the merge box, and a user with write access to the repository can start the runs by selecting **Approve workflows to run**.
```
>> This bullet is behind the docs feature flag `actions-github-token-pull-request-approval`; it is present on the rendered enterprise-cloud version of the page (checked 2026-11-28).

### 7.3 `pull_request_target`

Warning shown under `pull_request_target` at https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target
```
> [!WARNING]
> Running untrusted code on the `pull_request_target` trigger may lead to security vulnerabilities. These vulnerabilities include cache poisoning and granting unintended access to write privileges or secrets.
```
URL: https://docs.github.com/en/actions/reference/security/secure-use
```
The `pull_request_target` and `workflow_run` workflow triggers, when used with the checkout of an untrusted pull request, expose the repository to security compromises. These workflows are privileged, which means they share the same cache of the main branch with other privileged workflow triggers, and may have repository write access and access to referenced secrets.
```
```
* Avoid using the `pull_request_target` workflow trigger if it's not necessary. For privilege separation between workflows, `workflow_run` is a better trigger. Only use these workflow triggers when the workflow actually needs the privileged context.
```
Dedicated page: https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target

### 7.4 Fork PR workflow approval

URL: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository
```
1. Under **Approval for running fork pull request workflows from contributors**, choose which subset of users will require approval before running workflows on their pull requests.
```
```
   * **Require approval for first-time contributors who are new to GitHub**. Only users who are both new on GitHub and who have never had a commit or pull request merged into this repository will require approval to run workflows.  
   * **Require approval for first-time contributors**. Only users who have never had a commit or pull request merged into this repository will require approval to run workflows.
   * **Require approval for all external contributors** All users that are not a member or owner of this repository and not a member of the organization will require approval to run workflows.
```
```
By default, all first-time contributors require approval to run workflows.
```
Private repositories:
```
* **Require approval for fork pull request workflows** - Workflow runs on pull requests from collaborators without write permission will require approval from someone with write permission before they will run.
```

### 7.5 Pinning actions

URL: https://docs.github.com/en/actions/reference/security/secure-use (section "Using third-party actions")
```
The best measure is to **lock your workflow dependencies** with a lockfile. This records the exact commit for every action your workflows depend on, including transitive dependencies, and verifies the identity of each source repository at run time. This is the strongest protection available, and supersedes SHA pinning for repositories that adopt it.
```
```
* **Pin actions to a full-length commit SHA**

  Pin references to actions to a commit SHA in your workflow files. This helps mitigate the risk of a bad actor adding a backdoor to the action's repository, as they would need to generate a SHA-1 collision for a valid Git object payload.
```
```
When selecting a SHA, you should verify it is from the action's repository and not a repository fork.
```
```
* **Pin actions to a tag only if you trust the creator**
```
Policy (repository page of 7.1; same setting on the organization and enterprise pages):
```
When you enable **Require actions to be pinned to a full-length commit SHA**, all actions must be pinned to a full-length commit SHA to be used.
```
```
> * Locked dependencies satisfy **Require actions to be pinned to a full-length commit SHA** without changes to the workflow file. Dependencies that aren't in the lockfile still need a full-length SHA.
```
>> Lockfile docs: https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles (docs flag `actions-workflow-lockfiles`: fpt and ghec only, "Not currently scheduled for GHES"). File name seen in docs: `.github/workflows/actions.lock`.

### 7.6 OIDC

URL: https://docs.github.com/en/actions/concepts/security/openid-connect
```
* **No cloud secrets:** You won't need to duplicate your cloud credentials as long-lived GitHub secrets. Instead, you can configure the OIDC trust on your cloud provider, and then update your workflows to request a short-lived access token from the cloud provider through OIDC.
```
```
* **Rotating credentials:** With OIDC, your cloud provider issues a short-lived access token that is only valid for a single job, and then automatically expires.
```
Reusable `oidc-permissions-token` (shown on the cloud-provider OIDC how-to pages):
```
The job or workflow run requires a `permissions` setting with [`id-token: write`](/actions/tutorials/authenticate-with-github_token#modifying-the-permissions-for-the-github_token) to allow GitHub's OIDC provider to create a JSON Web Token for every run.
```
AWS example (https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws):
```yaml
permissions:
  id-token: write   # This is required for requesting the JWT
  contents: read    # This is required for actions/checkout
```

### 7.7 Environments / required reviewers

URL: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
```
Use required reviewers to require a specific person or team to approve workflow jobs that reference the environment. You can list up to six users or teams as reviewers. The reviewers must have at least read access to the repository. Only one of the required reviewers needs to approve the job for it to proceed.
```
```
You also have the option to prevent self-reviews for deployments to protected environments. If you enable this setting, users who initiate a deployment cannot approve the deployment job, even if they are a required reviewer.
```
Free-pro-team version of the page only (https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments; the note is absent from the enterprise-cloud version):
```
> If you are on a GitHub Free, GitHub Pro, or GitHub Team plan, required reviewers are only available for public repositories.
```
Setup. URL: https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments
```
1. In the left sidebar, click **Environments**.
1. Click **New environment**.
```
```
   1. Select **Required reviewers**.
   1. Enter up to 6 people or teams. Only one of the required reviewers needs to approve the job for it to proceed.
   1. Optionally, to prevent users from approving workflows runs that they triggered, select **Prevent self-review**.
```
```
Environments, environment secrets, and deployment protection rules are available in public repositories for all current GitHub plans.
```

---

## 8. Runners

URL: https://docs.github.com/en/actions/concepts/runners/github-hosted-runners
```
With the exception of single-CPU runners, each GitHub-hosted runner is a new virtual machine (VM) hosted by GitHub. Single-CPU runners are hosted in a container on a shared VM
```
URL: https://docs.github.com/en/actions/get-started/understand-github-actions
```
Each workflow run executes in a fresh, newly-provisioned virtual machine.
```
URL: https://docs.github.com/en/actions/reference/security/secure-use
```
**GitHub-hosted** runners execute code within ephemeral and clean isolated virtual machines, meaning there is no way to persistently compromise this environment, or otherwise gain access to more information than was placed in this environment during the bootstrap process.
```
Self-hosted on public repos (same page; fpt/ghec branch of the sentence):
```
As a result, self-hosted runners should almost [never be used for public repositories](/actions/reference/security/secure-use) on GitHub, because any user can open pull requests against the repository and compromise the environment.
```
```
cautious when using self-hosted runners on private or internal repositories, as anyone who can fork the repository and open a pull request (generally those with read access to the repository) are able to compromise the self-hosted runner environment, including gaining access to secrets and the `GITHUB_TOKEN` which, depending on its settings, can grant write access to the repository.
```
Ephemeral self-hosted. URL: https://docs.github.com/en/actions/reference/runners/self-hosted-runners
```
GitHub recommends implementing autoscaling with ephemeral self-hosted runners; autoscaling with persistent self-hosted runners is not recommended.
```
```
To add an ephemeral runner to your environment, include the `--ephemeral` parameter when registering your runner using `config.sh`. For example:
```
```shell
./config.sh --url https://github.com/octo-org --token example-token --ephemeral
```
```
Alternatively, you can create ephemeral, just-in-time runners using the REST API.
```
```
Actions Runner Controller (ARC) is the reference implementation of GitHub's scale set APIs and the recommended Kubernetes-based solution for autoscaling self-hosted runners.
```
URL: https://docs.github.com/en/actions/concepts/runners/actions-runner-controller
```
Actions Runner Controller (ARC) is a Kubernetes operator that orchestrates and scales self-hosted runners for GitHub Actions.
```

---

## 9. Dependency review action

URL: https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/customize-dependency-review-action
```yaml
name: 'Dependency review'
on:
  pull_request:
    branches: [ "main" ]

permissions:
  contents: read

jobs:
  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - name: 'Checkout repository'
        uses: actions/checkout@v6
      - name: 'Dependency Review'
        uses: actions/dependency-review-action@v4
```
>> `actions/checkout@v6` is the current value of the docs variable used on that line.
```yaml
      - name: 'Dependency Review'
        uses: actions/dependency-review-action@v4
        with:
          fail-on-severity: moderate
          deny-licenses: LGPL-2.0, BSD-2-Clause
```
>> Other documented option on that page: `fail-on-scopes`.
```
You can block code containing vulnerable dependencies from ever being merged by setting the dependency review action to required.
```
Availability (`product:` of https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review, enterprise-cloud version):
```
* Public repositories on GitHub.com
* Organization-owned repositories on GitHub Team or GitHub Enterprise Cloud with [GitHub Code Security](/get-started/learning-about-github/about-github-advanced-security) enabled
```
Dependabot version updates, minimal `dependabot.yml` for GitHub Actions. URL: https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates (excerpt of the page's "Basic `dependabot.yml` file" example: header lines plus the GitHub Actions entry; the npm and Docker entries in between are omitted)
```yaml
version: 2
updates:
```
```yaml
  # Enable version updates for GitHub Actions
  - package-ecosystem: "github-actions"
    # Workflow files stored in the default location of `.github/workflows`
    # You don't need to specify `/.github/workflows` for `directory`. You can use `directory: "/"`.
    directory: "/"
    schedule:
      interval: "weekly"
```
File location (same page):
```
1. Create a `dependabot.yml` configuration file in the `.github` directory of your repository. You can use the snippet below as a starting point.
```
>> "dependency graph and Dependabot alerts" are "included in all plans" (quoted in 6.1). Dependabot can also be put on a ruleset bypass list (4.3).

---

## 10. PR template, `gh pr`, auto-merge

PR template. URL: https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository
```
    * To make your pull request template visible in the repository's root directory, name the pull request template `pull_request_template.md`.
    * To make your pull request template visible in the repository's `docs` directory, name the pull request template `docs/pull_request_template.md`.
    * To store your file in a hidden directory, name the pull request template `.github/pull_request_template.md`.
```
>> Multiple templates: subdirectory `.github/PULL_REQUEST_TEMPLATE/` plus the `template` query parameter.

`gh pr create --draft` is on docs.github.com (https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request):
```shell
gh pr create --draft
```
`--fill`, `gh pr checks --watch`, `gh pr merge --auto` flag text is NOT on docs.github.com. Source below is the official CLI manual (outside the four requested domains):
https://cli.github.com/manual/gh_pr_create
```
--draft
	Mark pull request as a draft
```
```
--fill
	Use commit info for title and body
```
https://cli.github.com/manual/gh_pr_checks
```
--watch
	Watch checks until they finish
```
```
--required
	Only show checks that are required
```
```
--fail-fast
	Exit watch mode on first check failure
```
```
Additional exit codes:
	8: Checks pending
```
https://cli.github.com/manual/gh_pr_merge
```
--auto
	Automatically merge only after necessary requirements are met
```
```
When targeting a branch that requires a merge queue, no merge strategy is required.
If required checks have not yet passed, auto-merge will be enabled.
If required checks have passed, the pull request will be added to the merge queue.
To bypass a merge queue and merge directly, pass the --admin flag.
```
docs.github.com does contain one `--auto` usage (https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/automate-dependabot-with-actions):
```
        run: gh pr merge --auto --merge "$PR_URL"
```
Auto-merge setting. URL: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository
```
1. Toward the bottom of the page under "Pull Requests", select or deselect **Allow auto-merge**.
```
```
The **Allow auto-merge** setting doesn't apply to branches that require a merge queue. On those branches, **Merge when ready** can enable auto-merge for a pull request even when this setting is disabled.
```

---

## 11. DORA-style metrics from GitHub

No docs page uses the term "DORA" (string absent from the docs source). There is no official "PR cycle time" product. What IS documented is PR lifecycle data inside Copilot usage metrics.

URL: https://docs.github.com/en/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics
```
| Pull request lifecycle | Pull request creation and merge counts, time to merge, and review activity. | How does adoption relate to pull request throughput and delivery flow? |
```
```
Look for patterns across these signals rather than treating any single number as a measure of productivity.
```
```
These comparisons show associations, not proof that adoption caused a change in productivity.
```
```
* Repository insights shows pull request activity and Copilot code review outcomes for an organization-owned repository.
```
Fields. URL: https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics (section "Pull request activity fields")
```
The `pull_requests` object appears in aggregated enterprise and organization reports, and in repository-level reports. It captures daily pull request creation, review, merge, and suggestion activity, including activity performed by Copilot cloud agent and Copilot code review.
```
Field names (verbatim): `pull_requests.total_created`, `pull_requests.total_reviewed`, `pull_requests.total_merged`, `pull_requests.median_minutes_to_merge`, `pull_requests.total_suggestions`, `pull_requests.total_applied_suggestions`, `pull_requests.total_created_by_copilot`, `pull_requests.total_reviewed_by_copilot`, `pull_requests.total_merged_created_by_copilot`; repository-level also `pull_request_review_times`, `copilot_code_review`.
```
| `pull_requests.median_minutes_to_merge` | `number` | Yes | Median time, in minutes, between pull request creation and merge for pull requests merged on this specific day.
```
API endpoints: section 1.5. From the REST page:
```
Reports are available starting from October 10, 2025, and historical data can be accessed for up to 1 year from the current date.
```
>> Deployment frequency, change failure rate, time to restore: nothing documented as a GitHub metric. "GitHub Insights" as a product name: UNCONFIRMED (not found). The documented surfaces are the enterprise/organization **Insights** tab → **Copilot usage**, and "Repository insights" (https://docs.github.com/en/copilot/how-tos/administer-copilot/view-repository-insights).

---

## UNCONFIRMED / changed vs expectation

Changed vs expectation (confirmed by quotes above):
1. "Premium requests / premium request budgets" → legacy. Now **GitHub AI Credits**, usage-based billing since June 1, 2026. Budgets: user-level (universal / cost center / individual, always hard stop), cost center, organization, enterprise. Enterprise owners and billing managers set all; organization owners only organization budgets.
2. "Copilot coding agent" → **Copilot cloud agent**, inside the newer **Copilot in the cloud** experience (Oct 28, 2026, paid plans). The org policy is now called "Copilot in the cloud"; REST path still says `coding_agent`.
3. "Runs in a GitHub Actions-powered ephemeral environment" → only one of three options. In the new Copilot in the cloud experience the default is a **cloud sandbox** and Actions is opt-in per session; in the older cloud agent experience (and for issue assignment, and tasks started from Copilot Chat there) sessions run on Actions. `copilot-setup-steps.yml`, runners, Windows: Actions sessions only. Actions sessions capped at 59 minutes.
4. Firewall settings moved to **Copilot → Internet access** (org and repo), no longer Actions variables. Firewall incompatible with self-hosted runners and Windows.
5. Workflows-need-approval rule: still default, but can be disabled per repo via **Require approval for workflow runs**.
6. Copilot code review: "Comment" by default, but **approvals can be enabled** (off by default). It reads `REVIEW.md`, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` in addition to `.github/copilot-instructions.md`. Usable by members without a Copilot license if enabled. Billed in AI credits plus Actions minutes.
7. Cloud agent reads `CLAUDE.md` / `GEMINI.md` (root) as well as `AGENTS.md`.
8. MCP allowlisting: recommended method is enterprise `managed-settings.json` (`allowedMcpServers` / `deniedMcpServers`); the MCP registry method is "Public preview, not prioritized for development". Repo MCP config lives in **Settings → Copilot → MCP servers** (shared by cloud agent and code review).
9. Business vs Enterprise: docs matrix shows identical admin features; difference is price ($19 vs $39), included credits (1,900 vs 3,900), "priority access" to models/features, and Enterprise requires GitHub Enterprise Cloud. New "Copilot access" billing model and "Copilot Max" individual plan exist.
10. Individual plans (Free/Pro/Pro+/Max): interaction data may be used for training since April 24, 2026 (opt-out). Business/Enterprise: not used.
11. Rulesets: new default-on "Require an additional approval for unattributed Copilot pull requests"; new rules "Require code quality results", "Require license compliance results before merging", "Restrict code coverage"; Copilot cloud agent can be added to a ruleset bypass list (GHEC docs).
12. Actions: workflow dependency lockfiles documented as superseding SHA pinning; PRs created with `GITHUB_TOKEN` now create approval-required workflow runs (flagged feature).
13. Copilot cloud agent is not available in "repositories owned by managed user accounts"; automatic code review user setting "is not available for managed user accounts".

UNCONFIRMED:
- `X-GitHub-Copilot-...` proxy header for blocking personal Copilot accounts: not in current docs. Documented alternatives: hostname-based subscription-based network routing, and the EMU-only `sec-GitHub-allowed-enterprise` header.
- Exact ruleset UI checkbox labels "Required approvals", "Require review from Code Owners", "Require conversation resolution before merging" (documented only for classic branch protection; rulesets page describes them in prose).
- A docs example of a ruleset body containing a `pull_request` rule (the only documented body uses `commit_author_email_pattern`).
- "GitHub-recommended security configuration" naming in current docs.
- "GitHub Insights" product and any DORA metric other than PR time-to-merge.
- REST endpoints for model policy / feature policy management (`/rest/copilot/copilot-model-policy-management`, `/rest/copilot/copilot-feature-policy-management` exist in the page list, not fetched).
- Slack/Jira/Linear/Teams/Azure Boards integration details beyond page titles and intros.
- REST budgets endpoint (`/rest/billing/budgets`) not fetched.
- Not every `product:` / `permissions:` ("Who can use this feature?") string was re-checked on rendered HTML; 5 sampled ones matched the docs source exactly.
