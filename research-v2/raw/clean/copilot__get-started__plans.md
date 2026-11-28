# Plans for GitHub Copilot
Discover the plans available for Copilot.
## GitHub Copilot plans
GitHub offers a variety of plans for Copilot. Choose between them depending on your needs and whether you're using Copilot as an individual or as part of an organization or enterprise.
**Copilot Free**: [Start using Copilot Free](https://github.com/copilot).
* This plan includes limited access to a selection of Copilot features allowing you to try AI-powered coding assistance at no cost.
**Copilot Student**: [Get access to Copilot Student](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students).
* Available to verified students. Get access to Copilot's features for free.
**GitHub Copilot Pro**: [Subscribe to Copilot Pro](https://github.com/github-copilot/pro/signup).
* Designed for individuals who want more flexibility with access to a selection of models and a monthly allowance of AI credits.
**GitHub Copilot Pro+**: [Subscribe to Copilot Pro+](https://github.com/github-copilot/pro-plus/signup).
* Ideal for AI power users who want access to the most advanced capabilities. This paid plan includes everything in GitHub Copilot Pro and a higher monthly allowance of AI credits.
**GitHub Copilot Max**: [Upgrade to Copilot Max](https://github.com/settings/billing/licensing).
* Ideal for sustained, high-volume AI power users who want access to the most AI credits available to them. This paid plan includes everything in Copilot Pro+, plus our highest individual monthly allowance of AI credits.
**GitHub Copilot Business**: [Subscribe to Copilot Business](https://github.com/github-copilot/purchase).
* Made for organizations and enterprises, this plan offers centralized management and Copilot policy control for organization members.
**GitHub Copilot Enterprise**: [Subscribe to Copilot Enterprise](https://github.com/github-copilot/purchase).
* Designed for enterprises using GitHub Enterprise Cloud. This plan includes all the features of Copilot Business, offers a larger monthly pool of AI credits, plus additional enterprise-grade capabilities.
**Copilot access**: Available to eligible enterprises.
* Provides the same feature and model eligibility as Copilot Enterprise, with a $0 seat charge for users with a GitHub Enterprise Cloud license or $10 USD per user per month for Copilot Standalone. Metered usage is billed separately, with no included allowance.
> [!NOTE]
> Copilot is not currently available for GitHub Enterprise Server.
## Copilot plans overview
The table below compares pricing, usage allowances, agents, and models. All plans include Copilot CLI and the Copilot app.
| Plan | Pricing | GitHub AI Credits | Agents | Models |
| --- | --- | --- | --- | --- |
| Copilot Free | Free | An allowance of GitHub AI Credits | Limited | Auto model selection only |
| Copilot Student | Free | An allowance of GitHub AI Credits | [YES]Excludes third-party agents | Auto model selection only |
| Copilot Pro | $10 USD per month(free for some users) | Base: 1,000 | [YES] | A selection of models |
| Copilot Pro+ | $39 USD per month. | Base: 3,900 | [YES] | Access to premium models |
| Copilot Max | $100 USD per month | Base: 10,000 | [YES] | Priority access to premium models |
| Copilot Business | $19 USD per granted seat per month | Total per user per month: 1,900 | [YES] | Access to premium models |
| Copilot Enterprise | $39 USD per granted seat per month | Total per user per month: 3,900 | [YES] | Priority access to premium models |
| Copilot access | $0 for licensed users of GitHub Enterprise Cloud$10 USD per user per month for Copilot Standalone (users with no GitHub Enterprise Cloud license) | No included allowance | [YES] | Priority access to premium models |
For more information about how GitHub AI Credits work, see [Usage-based billing for individuals](/en/enterprise-cloud@latest/copilot/concepts/billing-and-usage/individuals/billing) and [Usage-based billing for organizations and enterprises](/en/enterprise-cloud@latest/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing).
Feature and model availability is subject to administrator policies and spending controls.
For more detail on what's uniquely available in each plan, see the following sections:
* [Individual plans](#individual-plans)
* [Organization and enterprise plans](#organization-and-enterprise-plans)
## Individual plans
The individual plans available are:
* Free plans including Copilot Free and Copilot Student.
* Paid plans including Copilot Pro, Copilot Pro+, and Copilot Max.
With these plans you'll receive access to the following features and capabilities.
> [!NOTE]
>
> * Copilot Free plans are only available to individual developers who don't have access to Copilot through an organization or enterprise.
> * Verified teachers and maintainers of popular open source projects may be eligible for free access to Copilot Pro.
> * Users on paid plans have access to Copilot in the cloud, subject to applicable organization and enterprise policies. Copilot Free users can continue to use Copilot Chat on GitHub.com and GitHub Mobile, and can upgrade to a paid plan to access Copilot in the cloud.
### GitHub AI Credits allowance by plan
The following table shows what's included with each paid plan.
| Plan | Price per month | Base credits | Flex allotment | Total monthly AI credits |
| --- | --- | --- | --- | --- |
| Copilot Pro | $10 USD | 1,000 | 500 | 1,500 |
| Copilot Pro+ | $39 USD | 3,900 | 3,100 | 7,000 |
| Copilot Max | $100 USD | 10,000 | 10,000 | 20,000 |
Copilot Free and Copilot Student both have an allowance of AI credits.
For more information on how GitHub AI Credits work, see [Usage-based billing for individuals](/en/enterprise-cloud@latest/copilot/concepts/billing-and-usage/individuals/billing)
### Inline suggestions and Copilot Chat
Inline suggestions are real-time code suggestions with included models in IDEs and Next edit suggestions.
* Limited to 2000 completions per month on Copilot Free.
**Copilot Chat** features available include:
* Copilot Chat in IDEs
* Inline chat
* Slash commands
* Copilot Chat in GitHub Mobile
* Copilot Chat in GitHub
* Copilot Chat in Windows Terminal
* Copilot Chat skills in IDEs.[^1] (Not available in Copilot Free).
### Models
On Copilot Free and Copilot Student plans, access to models is available through auto model selection only.
| Available models | Copilot Pro | Copilot Pro+ | Copilot Max |
| --- | --- | --- | --- |
| | | | |
| Claude Haiku 4.5 | [YES] | [YES] | [YES] |
| | | | |
| Claude Haiku 5.5 | [YES] | [YES] | [YES] |
| | | | |
| Claude Opus 4.8 | [NO] | [YES] | [NO] |
| | | | |
| Claude Opus 4.8 (fast mode) (preview) | [NO] | [YES] | [YES] |
| | | | |
| Claude Opus 5.5 | [NO] | [YES] | [YES] |
| | | | |
| Claude Fable 5[^claude-fable-5] | [NO] | [YES] | [YES] |
| | | | |
| Claude Fable 5.1[^claude-fable-5] | [NO] | [YES] | [YES] |
| | | | |
| Claude Fable 5.2[^claude-fable-5] | [NO] | [YES] | [YES] |
| | | | |
| Claude Sonnet 4.6 | [YES] | [YES] | [NO] |
| | | | |
| Claude Sonnet 5 | [YES] | [YES] | [YES] |
| | | | |
| Claude Sonnet 5.5 | [YES] | [YES] | [YES] |
| | | | |
| Gemini 3.8 Flash | [YES] | [YES] | [YES] |
| | | | |
| Gemini 4 Argon | [NO] | [YES] | [YES] |
| | | | |
| Gemini 4 Carbon | [NO] | [YES] | [YES] |
| | | | |
| Gemini 4 Hydrogen | [YES] | [YES] | [YES] |
| | | | |
| Gemini 4 Neon | [NO] | [YES] | [YES] |
| | | | |
| GPT-5.3-Codex | [YES] | [YES] | [YES] |
| | | | |
| GPT-5.4 nano[^gpt54nano] | [NO] | [YES] | [YES] |
| | | | |
| GPT-5.6 Luna | [YES] | [YES] | [YES] |
| | | | |
| GPT-5.6 Sol | [NO] | [YES] | [YES] |
| | | | |
| GPT-6 Astra | [NO] | [YES] | [YES] |
| | | | |
| GPT-6 Luna | [YES] | [YES] | [YES] |
| | | | |
| GPT-6 Sol | [NO] | [YES] | [YES] |
| | | | |
| GPT-6.1 Sol | [NO] | [YES] | [YES] |
| | | | |
| GPT-6.1 Terra | [YES] | [YES] | [YES] |
| | | | |
| GPT-6.2 Astra | [NO] | [YES] | [YES] |
| | | | |
| GPT-6.2 Sol | [NO] | [YES] | [YES] |
| | | | |
| Grok 4.5 | [YES] | [YES] | [YES] |
| | | | |
| Grok 4.6 | [YES] | [YES] | [YES] |
| | | | |
| Grok 4.7 | [YES] | [YES] | [YES] |
| | | | |
| Kimi K3 | [YES] | [YES] | [YES] |
| | | | |
| MAI-Code-1.1-Flash | [YES] | [YES] | [YES] |
| | | | |
| MAI Code 2 | [YES] | [YES] | [YES] |
| | | | |
| MAI Code 2 Flash | [YES] | [YES] | [YES] |
| | | | |
### Agents
| Agents | Copilot Free | Copilot Student | Copilot Pro | Copilot Pro+ | Copilot Max |
| --- | --- | --- | --- | --- | --- |
| Copilot in the cloud | [NO] | [YES] | [YES] | [YES] | [YES] |
| Agent mode | [YES] | [YES] | [YES] | [YES] | [YES] |
| Copilot code review | Only "Review selection" in VS Code | [YES] | [YES] | [YES] | [YES] |
| Model Context Protocol (MCP) | [YES] | [YES] | [YES] | [YES] | [YES] |
| Third-party Agents (public preview) | [NO] | [NO] | [YES] | [YES] | [YES] |
### Customization
| Customization | Copilot Free | Copilot Student | Copilot Pro | Copilot Pro+ | Copilot Max |
| --- | --- | --- | --- | --- | --- |
| Repository and personal custom instructions | [YES] | [YES] | [YES] | [YES] | [YES] |
| Organization custom instructions | [NO] | [NO] | [NO] | [NO] | [NO] |
| Prompt files | [YES] | [YES] | [YES] | [YES] | [YES] |
| Model Context Protocol (MCP) | [YES] | [YES] | [YES] | [YES] | [YES] |
| Block suggestions matching public code | [YES] | [YES] | [YES] | [YES] | [YES] |
| Exclude specified files from Copilot | [NO] | [NO] | [NO] | [NO] | [NO] |
| Organization-wide policy management | [NO] | [NO] | [NO] | [NO] | [NO] |
### Other features
| | Copilot Free | Copilot Student | Copilot Pro | Copilot Pro+ | Copilot Max |
| --- | --- | --- | --- | --- | --- |
| Copilot pull request summaries | [NO] | [YES] | [YES] | [YES] | [YES] |
| Audit logs | [NO] | [NO] | [NO] | [YES] | [YES] |
| Content exclusion | [NO] | [NO] | [NO] | [NO] | [NO] |
| Copilot CLI | [YES] | [YES] | [YES] | [YES] | [YES] |
| The Copilot app | [YES] | [YES] | [YES] | [YES] | [YES] |
## Organization and enterprise plans
Organizations and enterprises can centrally manage access, policies, and usage controls with Copilot Business, Copilot Enterprise, or Copilot access for eligible enterprises.
For organizations within an enterprise, enterprise owners make the plan decisions.
### How the billing models differ
There are two billing models:
* **With included credits**: Copilot Business and Copilot Enterprise charge a monthly fee per seat and include a shared pool of AI credits. Copilot Enterprise includes more credits per seat and priority access to new models and features. Usage beyond the shared pool is billed separately.
* **Without included credits**: Copilot access provides the same feature and model eligibility as Copilot Enterprise, but metered usage is billed from the first use.
An enterprise must choose one billing model. Copilot access cannot coexist with Copilot Business or Copilot Enterprise seats in the same enterprise. Organizations within the enterprise cannot choose a different billing model.
Eligible enterprises can provide Copilot access through two options:
* **Through GitHub Enterprise Cloud**: Copilot access has a $0 seat cost for users with a GitHub Enterprise Cloud license.
* **As Copilot Standalone**: Copilot access costs $10 USD per user per month, without requiring a GitHub Enterprise Cloud license for the user.
An enterprise can use both access options. Existing Copilot Business and Copilot Enterprise plans remain supported, and transitioning is voluntary. For eligibility and transition details, see [What's changing with GitHub Enterprise and Copilot billing](/en/enterprise-cloud@latest/copilot/get-started/whats-changing-with-github-enterprise-and-copilot).
### GitHub AI Credits allowance by plan
Copilot access does not include any GitHub AI Credits. Copilot Business and Copilot Enterprise include the following allowances:
| Plan | Price per granted seat per month | GitHub AI Credits per user per month |
| --- | --- | --- |
| Copilot Business | $19 USD | 1,900 |
| Copilot Enterprise | $39 USD | 3,900 |
These licenses contribute credits to a shared pool, and usage beyond the pool is charged at $0.01 USD per AI credit.
For a full explanation of how AI credits work, including pooling, additional usage, and what happens when credits run out, see [Usage-based billing for organizations and enterprises](/en/enterprise-cloud@latest/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing).
### Inline suggestions and GitHub Copilot in the cloud
**Inline suggestions**: Inline suggestion features are available in all plans:
* Real-time code suggestions with included models
* Next edit suggestions
These features are unlimited and do not consume credits, including when a user has a $0 USD budget or reaches an enforced spending limit.
Chat features are available in all plans:
* Copilot in IDEs
* Inline chat
* Slash commands
* Copilot in GitHub
* Copilot in GitHub Mobile
* Copilot in Windows Terminal
* Copilot skills in IDEs[^1]
* GitHub Copilot in the cloud
### Models
| Available models | Copilot Business | Copilot Enterprise and Copilot access |
| --- | --- | --- |
| | | |
| Claude Haiku 4.5 | [YES] | [YES] |
| | | |
| Claude Haiku 5.5 | [YES] | [YES] |
| | | |
| Claude Opus 4.8 | [NO] | [NO] |
| | | |
| Claude Opus 4.8 (fast mode) (preview) | [YES] | [YES] |
| | | |
| Claude Opus 5.5 | [YES] | [YES] |
| | | |
| Claude Fable 5[^claude-fable-5] | [YES] | [YES] |
| | | |
| Claude Fable 5.1[^claude-fable-5] | [YES] | [YES] |
| | | |
| Claude Fable 5.2[^claude-fable-5] | [YES] | [YES] |
| | | |
| Claude Sonnet 4.6 | [NO] | [NO] |
| | | |
| Claude Sonnet 5 | [YES] | [YES] |
| | | |
| Claude Sonnet 5.5 | [YES] | [YES] |
| | | |
| Gemini 3.8 Flash | [YES] | [YES] |
| | | |
| Gemini 4 Argon | [YES] | [YES] |
| | | |
| Gemini 4 Carbon | [YES] | [YES] |
| | | |
| Gemini 4 Hydrogen | [YES] | [YES] |
| | | |
| Gemini 4 Neon | [YES] | [YES] |
| | | |
| GPT-5.3-Codex | [YES] | [YES] |
| | | |
| GPT-5.4 nano[^gpt54nano] | [NO] | [NO] |
| | | |
| GPT-5.6 Luna | [YES] | [YES] |
| | | |
| GPT-5.6 Sol | [YES] | [YES] |
| | | |
| GPT-6 Astra | [YES] | [YES] |
| | | |
| GPT-6 Luna | [YES] | [YES] |
| | | |
| GPT-6 Sol | [YES] | [YES] |
| | | |
| GPT-6.1 Sol | [YES] | [YES] |
| | | |
| GPT-6.1 Terra | [YES] | [YES] |
| | | |
| GPT-6.2 Astra | [YES] | [YES] |
| | | |
| GPT-6.2 Sol | [YES] | [YES] |
| | | |
| Grok 4.5 | [YES] | [YES] |
| | | |
| Grok 4.6 | [YES] | [YES] |
| | | |
| Grok 4.7 | [YES] | [YES] |
| | | |
| Kimi K3 | [YES] | [YES] |
| | | |
| MAI-Code-1.1-Flash | [YES] | [YES] |
| | | |
| MAI Code 2 | [YES] | [YES] |
| | | |
| MAI Code 2 Flash | [YES] | [YES] |
| | | |
[^gpt54nano]: GPT-5.4 nano is currently only available in the Codex Visual Studio Code extension (Copilot Pro+ only) and is not available in Copilot Chat.
### Agents
| Agents | Copilot Business | Copilot Enterprise and Copilot access |
| --- | --- | --- |
| Copilot in the cloud | [YES] | [YES] |
| Agent mode | [YES] | [YES] |
| Copilot code review | [YES] | [YES] |
| Model Context Protocol (MCP) | [YES] | [YES] |
| Third-party Agents (public preview) | [YES] | [YES] |
### Customization
| Customization | Copilot Business | Copilot Enterprise and Copilot access |
| --- | --- | --- |
| Repository and personal custom instructions | [YES] | [YES] |
| Organization custom instructions | [YES] | [YES] |
| Prompt files | [YES] | [YES] |
| Model Context Protocol (MCP) | [YES] | [YES] |
| Block suggestions matching public code | [YES] | [YES] |
| Exclude specified files from Copilot | [YES] | [YES] |
| Organization-wide policy management | [YES] | [YES] |
### Other features
| | Copilot Business | Copilot Enterprise and Copilot access |
| --- | --- | --- |
| Copilot pull request summaries | [YES] | [YES] |
| Audit logs | [YES] | [YES] |
| Content exclusion | [YES] | [YES] |
| Copilot CLI | [YES] | [YES] |
| The Copilot app | [YES] | [YES] |
## Further reading
* To compare feature support across IDEs, see [Copilot feature matrix](/en/enterprise-cloud@latest/copilot/reference/copilot-feature-matrix).
* To compare models supported across plans, features, and IDEs, see [Supported AI models in GitHub Copilot](/en/enterprise-cloud@latest/copilot/reference/ai-models/supported-models).
[^1]: Copilot Chat skills in IDEs is available in Visual Studio Code and Visual Studio.
[^claude-fable-5]: When Claude Fable 5, Claude Fable 5.1, or Claude Fable 5.2 is used, Anthropic retains data, including prompts and outputs, by default to operate safety classifiers that detect harmful use. Customers can request to use Claude Fable 5, Claude Fable 5.1, or Claude Fable 5.2 with zero data retention (ZDR) through the end of 2026 under a time-bound exemption while Anthropic rolls out Enterprise Frontier Safeguards (EFS). After that point, continued use of these models would require EFS, which will enable eligible customers to keep their data under their own control while also enabling automated safety monitoring. For an enterprise that has been approved and configured for this type of access, Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2 requests will use the ZDR endpoint through the end of 2026 when the models are enabled. To learn whether your enterprise is eligible and request access, contact your GitHub account team. Approval for access does not automatically enable Claude Fable 5, Claude Fable 5.1, or Claude Fable 5.2. An enterprise or organization administrator must still enable each model before users can access it. Other Claude models, except for Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2, continue to operate under ZDR. Customers who enable a Fable model with ZDR agree to use this model only for internal operations, including to develop and evaluate products for their own customers. They may not make the model endpoints or outputs available externally. To enable these models, see [Configuring access to AI models in GitHub Copilot](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models).