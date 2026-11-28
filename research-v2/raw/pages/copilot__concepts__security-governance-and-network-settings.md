# Security, governance, and network settings for GitHub Copilot

Understand how to control access to GitHub Copilot, protect data, isolate agent execution, and configure network access.

## Links

* [Content exclusion for GitHub Copilot](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/content-exclusion)

  You can prevent Copilot from accessing certain files.

* [About GitHub Copilot session data](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/session-data)

  Understand what session data is, where it is stored, who can access it, and how it is managed.

* [About local sandboxing for GitHub Copilot](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/about-cloud-and-local-sandboxes)

  Local sandboxes provide isolated execution environments that let Copilot safely interact with code, tools, filesystem, and network resources securely on your local machine.

* [Understanding filesystem policies for local sandboxing in GitHub Copilot CLI](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/understanding-local-sandboxing)

  When local sandboxing is enabled, Copilot CLI runs each sandboxed process or operation under a filesystem policy that controls which files and directories it can read and write. Learn how that policy is built and how to check the access it grants.

* [About cloud sandboxes for GitHub Copilot](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)

  Cloud sandboxes are isolated environments that GitHub hosts, where Copilot runs your cloud sessions without using your machine.

* [Risks and mitigations for GitHub Copilot cloud agent](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)

  How do Copilot cloud agent's built-in security protections mitigate known risks?

* [Network settings for GitHub Copilot](/en/enterprise-cloud@latest/copilot/concepts/security-governance-and-network-settings/network-settings)

  You can connect to GitHub Copilot through an HTTP proxy and use custom certificates.