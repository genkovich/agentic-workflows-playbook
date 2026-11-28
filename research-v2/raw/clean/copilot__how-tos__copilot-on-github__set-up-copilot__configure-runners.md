# Configuring runners for GitHub Copilot code review
Use self-hosted runners or larger GitHub-hosted runners for Copilot code review.
## About GitHub Actions usage for code review tools
Copilot code review uses GitHub Actions to run the agentic capabilities, including full project context gathering and any capabilities in public preview. By default, Copilot code review uses GitHub-hosted runners. For reviews on private repositories, the cost of Actions usage draws from your account or organization's included compute usage. Additional usage is billed at standard GitHub Actions rates.
If your organization has disabled GitHub-hosted runners, the agentic capabilities will not be available. In this case, code reviews will fall back to a more limited review. Organizations in this situation can use self-hosted runners.
You can also upgrade to larger GitHub-hosted runners for better performance.
## Configure self-hosted runners for code review
Run Copilot code review using self-hosted GitHub Actions runners with ARC (Actions Runner Controller). You must first set up ARC-managed scale sets in your environment. For more information on ARC, see [Actions Runner Controller](/en/enterprise-cloud@latest/actions/concepts/runners/actions-runner-controller).
> [!WARNING]
> ARC is the only officially supported solution for self-hosting Copilot code review. For security reasons, do not use non-ARC self-hosted runners.
Copilot code review is only compatible with Ubuntu x64 Linux runners.
To configure self-hosted runners for Copilot code review:
1. Configure network security controls for your GitHub Actions runners to ensure that Copilot code review does not have open access to your network or the public internet.
 You must configure your firewall to allow connections to the [standard hosts required for GitHub Actions self-hosted runners](/en/enterprise-cloud@latest/actions/reference/runners/self-hosted-runners#accessible-domains-by-function), plus the following hosts:
 * `api.githubcopilot.com`
 * `uploads.github.com`
 * `user-images.githubusercontent.com`
2. In your repository's `.github/workflows/copilot-code-review.yml` file, set the `runs-on` attribute to your ARC-managed scale set name.
 ```yaml
 # ...
 jobs:
 copilot-setup-steps:
 runs-on: arc-scale-set-name
 # ...
 ```
> [!NOTE]
> If your repository does not have a `copilot-code-review.yml` file, Copilot code review will use the `copilot-setup-steps.yml` file instead. For more information about `copilot-setup-steps.yml`, see [Configure the development environment for agents on GitHub Actions](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment#preinstalling-tools-or-dependencies-in-copilots-environment).
## Upgrade to larger GitHub-hosted GitHub Actions runners
By default, Copilot code review runs on a standard GitHub Actions runner. Larger runners provide better performance (CPU and memory), more disk space, and advanced features like Azure private networking. See [Larger runners](/en/enterprise-cloud@latest/actions/concepts/runners/larger-runners).
> [!NOTE]
> Usage of larger GitHub-hosted runners is billed at a higher per-minute rate. For more information, see [GitHub Actions billing](/en/enterprise-cloud@latest/billing/concepts/product-billing/github-actions).
1. Set up larger runners for your organization. See [Managing larger runners](/en/enterprise-cloud@latest/actions/how-tos/manage-runners/larger-runners/manage-larger-runners).
2. If you are using larger runners with Azure private networking, configure your Azure private network to allow outbound access to the following hosts:
 * `api.githubcopilot.com`
 * `uploads.github.com`
 * `user-images.githubusercontent.com`
3. In your repository's `copilot-code-review.yml` file, set the `runs-on` attribute to the label for the larger runners you want Copilot code review to use. See [Running jobs on larger runners](/en/enterprise-cloud@latest/actions/how-tos/manage-runners/larger-runners/use-larger-runners).
 ```yaml
 # ...
 jobs:
 copilot-setup-steps:
 runs-on: ubuntu-4-core
 # ...
 ```
 > [!NOTE]
 > If your repository does not have a `copilot-code-review.yml` file, Copilot code review will use the `copilot-setup-steps.yml` file instead.
## Configure runners at the organization level
Organization owners can set a default runner type for Copilot code review and Copilot cloud agent across all repositories in the organization, and control whether individual repositories can override this default.
> [!NOTE]
> The organization-level runner type applies to both Copilot code review and Copilot cloud agent. Repositories can still override the organization default for code review using `copilot-code-review.yml` (or `copilot-setup-steps.yml`) unless you disable **Allow repositories to customize the runner type**. For more information, see [Configuring runners for GitHub Copilot cloud agent in your organization](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-organization/configure-runner-for-coding-agent#preventing-repositories-from-customizing-the-runner-type).
This is useful if your organization requires all code reviews and cloud agent tasks to run on specific runners, for example, to use larger runners for better performance or self-hosted runners that have access to internal resources.
1. In the upper-right corner of GitHub, click your profile picture, then click **[icon] Organizations**.
2. Select an organization by clicking it.
3. Under your organization name, click **[icon] Settings**. If you cannot see the "Settings" tab, select the **[icon]** dropdown menu, then click **Settings**.
 ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
4. In the sidebar, under "Code, planning, and automation", click **[icon] Copilot**, and then click **Runner type**.
5. Next to "Runner type configuration," click [icon].
6. In the "Edit runner type" dialog, select the runner type to use by default across your organization, then click **Save runner selection**.
 * **Standard GitHub runner**: Copilot code review and Copilot cloud agent will use the standard GitHub-hosted runner.
 * **Labeled runner**: Copilot code review and Copilot cloud agent will use a runner matching the label you specify.
7. Optionally, to prevent individual repositories from overriding the organization-level runner configuration using their `copilot-code-review.yml` or `copilot-setup-steps.yml` file, disable **Allow repositories to customize the runner type**.