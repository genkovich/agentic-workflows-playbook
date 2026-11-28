# Using Copilot cloud agent in your IDE
Start and track Copilot cloud agent sessions from Visual Studio Code, JetBrains IDEs, Eclipse, and Visual Studio.
## Starting a session
1. Install the [GitHub Pull Requests extension](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) for Visual Studio Code.
2. Open GitHub Copilot Chat in Visual Studio Code.
3. Type a prompt explaining what you want Copilot to do.
 For example, `Put backticks around file names and variables in output`
 > [!TIP]
 > To help Copilot, you can select the relevant line(s) of code before submitting your prompt.
4. Submit your prompt by clicking the [icon] **Delegate this task to the GitHub Copilot cloud agent** button, next to the [icon] **Send** button
5. If you have local changes, a dialog will be displayed asking if you want to push those changes so Copilot can start from your current state. Click **Include changes** to push your changes, or **Ignore changes** to ask Copilot to start its work from your repository's default branch.
 Copilot will start a new session and respond with a link to the pull request it creates. It will work on the task and push changes to the pull request, and then add you as a reviewer when it has finished, triggering a notification.
## Tracking your sessions
You can see a list of your running and past agent sessions for a specific repository in Visual Studio Code with the [GitHub Pull Requests extension](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github).
Once you've installed the extension, you can see Copilot's sessions by clicking the **GitHub** button in the sidebar.
For each session listed, you can see its status at a glance, or click on it to navigate to the pull request within Visual Studio Code.
To view the session logs, click on the pull request in the list, then click **View Session**.
To directly open agent sessions in VS Code, click the **Open in VS Code** option on the agents tab.
> [!NOTE]
> Opening a session in VS Code is currently only available in VS Code Insiders.
> [!NOTE]
> Copilot cloud agent in JetBrains IDEs is in public preview, and subject to change.
## Starting a session
1. Enable Copilot cloud agent in your JetBrains IDE.
 1. Open **Settings**.
 2. In the sidebar, click **Tools**, then **Copilot**, then **Chat**.
 3. Select **Enable Cloud Agent**.
2. If you use Copilot Business or Copilot Enterprise, ask your administrator to enable the Editor preview features policy.
3. Open Copilot Chat in your JetBrains IDE.
4. Type a prompt explaining what you want Copilot to do.
 For example, `Put backticks around file names and variables in output`
5. Click the **Delegate to Cloud Agent** button next to the **Send** button.
 Copilot will start a new session and respond with a link to the pull request it creates. It will work on the task and push changes to the pull request, and then add you as a reviewer when it has finished, triggering a notification from GitHub and in the IDE.
## Tracking your sessions
You can see a list of your running and past agent sessions for a project in JetBrains IDEs with the Copilot Chat extension. See [Installing the GitHub Copilot extension in your environment](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension?tool=jetbrains).
Cloud agent sessions appear in the unified sessions view in the Copilot Chat panel alongside local and Copilot CLI sessions.
You can open the unified sessions view by clicking the **GitHub Cloud Agent Jobs** button in the sidebar or by clicking the **Open Job List** button after delegating a task to Copilot from Copilot Chat.
You can filter sessions by agent type or status to find the session you want.
For each session listed, you can see its status at a glance. Click **Open in Browser** to open the pull request in your browser, or right-click on a running job then click **Cancel Job** to cancel.
Copilot will also notify you when an agent job has started and finished.
> [!NOTE]
> Copilot cloud agent in Eclipse is in public preview, and subject to change.
## Starting a session
1. Open GitHub Copilot Chat in Eclipse.
2. Type a prompt explaining what you want Copilot to do.
 For example, `Put backticks around file names and variables in output`
3. Click **[icon]** next to the **Send** button.
4. In the dialog box that opens, select the repository you want Copilot to work in, then click **Continue**.
 Copilot will start a new session and respond with a link to the pull request it creates. It will work on the task and push changes to the pull request, and then add you as a reviewer when it has finished, triggering a notification from GitHub and in the IDE.
## Tracking your sessions
You can see a list of your running and past agent sessions for a project in Eclipse with the GitHub Copilot Chat extension. See [Installing the GitHub Copilot extension in your environment](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension?tool=eclipse).
You can see all of Copilot's sessions by clicking **[icon]** at the top right of the chat window, or by clicking the **Open Job List** button after delegating a task to Copilot from GitHub Copilot Chat.
For each session listed, you can see its status at a glance. Click **Open in Browser** to open the pull request in your browser, or right-click on a running job then click **Cancel Job** to cancel.
Copilot will also notify you when an agent job has started and finished.
> [!NOTE] To use Copilot cloud agent in Visual Studio, you'll need to be running at least [December Update 18.1.0](https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes#github-copilot-1) of Visual Studio 2026.
## Starting a session
1. Enable Copilot cloud agent support in Visual Studio.
 1. Open the **Tools** menu, then click **Options**.
 2. In the sidebar, select **GitHub**.
 3. Check the **Enable Copilot Cloud agent (preview)** box.
 4. Restart Visual Studio.
2. Open GitHub Copilot Chat in Visual Studio.
3. Enter a prompt, giving details of what you want Copilot to change.
 For example, `Put backticks around file names and variables in log output.`
4. Submit your prompt by clicking the [icon] **Delegate this task to the GitHub Copilot cloud agent** button, next to the [icon] **Send** button.
 Copilot asks you to confirm that you want to use the cloud agent to create a pull request.
5. Click **Confirm**.
 Copilot will start a new session and respond with a link to the pull request it creates. It will work on the task and push changes to the pull request, and then add you as a reviewer when it has finished, triggering a notification.
## Further reading
* [Managing agent sessions](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/use-copilot-agents/manage-and-track-agents)
* [Best practices for using GitHub Copilot to work on tasks](/en/enterprise-cloud@latest/copilot/tutorials/cloud-agent/get-the-best-results)
* [Troubleshooting GitHub Copilot cloud agent](/en/enterprise-cloud@latest/copilot/how-tos/use-copilot-agents/cloud-agent/troubleshoot-cloud-agent)