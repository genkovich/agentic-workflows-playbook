# Using the GitHub MCP Server from Copilot Chat
Perform GitHub tasks—like creating branches, merging pull requests, and searching for users—directly from Copilot Chat in GitHub, with no setup required.
The GitHub MCP server is pre-configured in Copilot Chat in GitHub with a limited set of skills, so you can use it immediately. Instruct Copilot Chat to perform tasks like creating branches or merging pull requests on your behalf.
For a full list of available skills, see [GitHub Copilot Chat cheat sheet](/en/enterprise-cloud@latest/copilot/reference/chat-cheat-sheet#mcp-skills). For more about MCP, see [Model Context Protocol (MCP)](/en/enterprise-cloud@latest/copilot/concepts/customizations/mcp).
## Use the GitHub MCP server
1. Navigate to [https://github.com/copilot](https://github.com/copilot).
2. Type a request and press **Enter**. For example:
 Create a new branch called \[BRANCH-NAME] in the repository \[OWNER/REPO-NAME].[icon][icon]
 Merge the pull request \[PR-NUMBER] in the repository \[OWNER/REPO-NAME].[icon][icon]
3. Click **Allow** to confirm the action.
4. Copilot Chat performs the action and shows the result.
## Limitations
The GitHub MCP server in Copilot Chat in GitHub supports a limited set of skills. If a requested action is not supported, Copilot Chat provides guidance but cannot perform it directly.
To access the full set of tools, set up the GitHub MCP server in your IDE. See [Using the GitHub MCP Server in your IDE](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server).
You can also use the GitHub MCP server with Copilot cloud agent. It is enabled with read-only access by default and can be customized for wider access. See [Configure MCP servers for your repository](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers#customizing-the-built-in-github-mcp-server).
## Further reading
* [Enhancing GitHub Copilot agent mode with MCP](/en/enterprise-cloud@latest/copilot/tutorials/enhance-agent-mode-with-mcp)