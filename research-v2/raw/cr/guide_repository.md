> ## Documentation Index
> Fetch the complete documentation index at: https://docs.coderabbit.ai/llms.txt
> Use this file to discover all available pages before exploring further.

> ## Agent Instructions
> Search and read these docs from your coding agent with the [CodeRabbit documentation MCP server](https://docs.coderabbit.ai/mcp).
> Give your coding agent the [CodeRabbit Agent Skill](https://docs.coderabbit.ai/.well-known/agent-skills/index.json) for configuring reviews, running CLI reviews, coding tasks and API calls.

# Repository setup

> Set up a GitHub test repository and integrate CodeRabbit for automated code reviews

**1. >>> Integrate CodeRabbit into a GitHub repository that you own**

**2. Observe CodeRabbit perform a code review of a pull request that you initiate**

**3. Converse with CodeRabbit about the code review**

**4. Prompt CodeRabbit to generate its own improvements to the pull request**

## Before you begin

Create a new repository on GitHub. Name the new repository `coderabbit-test`, and let it have otherwise default GitHub settings.

## Integrate CodeRabbit with your GitHub account

To integrate CodeRabbit with your GitHub account, follow these steps:

**1. Create an account**

Visit [the CodeRabbit login page](https://app.coderabbit.ai/login?free-trial=). No credit card required!

CodeRabbit takes a moment to set up the integration. After it finishes, the CodeRabbit dashboard appears.

## Add CodeRabbit to your repository

To add CodeRabbit to your test repository, follow these steps:

**2. Access repository settings**

On the CodeRabbit dashboard, click **Add Repositories**. A GitHub repository-access dialog appears.

**3. Grant repository access**

Select the **Only select repositories** radio button.

**4. Select your test repository**

From the **Select repositories** menu, select the `coderabbit-test` repository that you created earlier in this guide.

**5. Install and authorize CodeRabbit**

Click **Install & Authorize**.

> [!NOTE]
>
> CodeRabbit requests read and write access to your repository in order for its code review, issue management, and pull request generation features to work. CodeRabbit does not retain your source code after review, except when [review caching](https://docs.coderabbit.ai/reference/caching.md) is enabled to speed up future reviews. For more information, see [the CodeRabbit Trust Center](https://trust.coderabbit.ai).

**6. Complete signup if prompted**

If a CodeRabbit **Complete your signup** dialog appears, then fill it out with the requested information before continuing.

CodeRabbit is now ready to use with your test repository. The next steps demonstrate its core code-review features.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.