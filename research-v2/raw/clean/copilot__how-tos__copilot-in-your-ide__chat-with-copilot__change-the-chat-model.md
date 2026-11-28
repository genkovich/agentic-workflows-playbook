# Changing the AI model for GitHub Copilot Chat
Learn how to switch between models for Copilot Chat.
Choose from a selection of models, each with its own particular strengths. You may have a favorite model that you like to use, or you might prefer to use a particular model for inquiring about a specific subject.
To view the available models per client, see [Supported AI models in GitHub Copilot](/en/enterprise-cloud@latest/copilot/reference/ai-models/supported-models#supported-ai-models-per-client).
> [!NOTE] The models available to you depend on your Copilot plan and where you're using Copilot, such as GitHub.com or an IDE. Different models consume AI credits at different rates based on their token pricing. For details, see [Models and pricing for GitHub Copilot](/en/enterprise-cloud@latest/copilot/reference/copilot-billing/models-and-pricing).
Copilot allows you to change the model during a chat and have the alternative model used to generate responses to your prompts.
If you access Copilot Chat through a Copilot Business or Copilot Enterprise subscription, your organization or enterprise must grant members the ability to switch to a different model. See [Managing policies and features for GitHub Copilot in your organization](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies) or [Managing policies and features for GitHub Copilot in your enterprise](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies).
Changing the model used by Copilot Chat does not affect the model used for Copilot inline suggestions. See [Changing the AI model for GitHub Copilot inline suggestions](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/change-the-completion-model).
## Changing the AI model
These instructions are for Visual Studio Code. For instructions on different clients, click the appropriate tab at the top of this page.
> [!NOTE]
>
> * If you use Copilot Extensions, they may override the model you select.
> * Experimental pre-release versions of the models may not interact with all filters correctly, including the setting to block suggestions matching public code (see [Managing GitHub Copilot policies as an individual subscriber](/en/enterprise-cloud@latest/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)).
1. Open Copilot Chat by clicking the chat icon in the title bar of Visual Studio Code.
2. At the bottom of the chat view, select the **CURRENT-MODEL** [icon] dropdown menu, then click the AI model of your choice.
> [!NOTE]
> If you select **Copilot Fusion** and then an effort level, Copilot Fusion will select the best model and execution pattern based on the task. See [About GitHub Copilot Fusion](/en/enterprise-cloud@latest/copilot/concepts/models/copilot-fusion).
## Adding more models
You can expand the model options that are available to power Copilot Chat. You can add models from:
* **A model provider**—such as Anthropic, Gemini, OpenAI, and others.
* **The AI Toolkit for Visual Studio Code**.
> [!NOTE] Using the AI Toolkit for VS Code is in public preview and subject to change.
### Prerequisites
* Depending on the provider or model you choose, you may need to supply an API key, or model ID, from the provider, or a GitHub personal access token (PAT).
* To add models from the AI Toolkit for Visual Studio Code, you must install the AI Toolkit extension.
* If you are on a Copilot Business or Copilot Enterprise plan and want to use third-party models in a supported IDE, the **Bring Your Own Language Model Key in Select IDEs** policy must be enabled. For more information, see [Managing policies and features for GitHub Copilot in your organization](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies) or [Managing policies and features for GitHub Copilot in your enterprise](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies).
### Adding models
1. In the Copilot chat view, click the **CURRENT-MODEL** [icon] dropdown menu.
2. Click **Manage Models**.
 ![Screenshot of the 'Manage Models' option, highlighted with a dark orange outline.](/assets/images/help/copilot/vsc-manage-models-option.png)
 A list of providers is displayed.
 If you have installed the AI Toolkit, then additional providers, added via the AI Toolkit, are also listed.
 ![Screenshot of the 'Manage Language Models' list.](/assets/images/help/copilot/vsc-manage-models-list.png)
3. Click the provider whose model(s) you want to add.
4. Depending on which provider you selected, you may be prompted to enter a GitHub PAT, an API key for the provider, or a model ID for a specific model.
 Enter the required information, then press Enter.
 A list of available models is displayed.
5. Select the model(s) you want to add, then click **OK**.
The models you selected are now available in the model picker in the chat view.
If you added a model from a provider via the AI Toolkit then the first time you use the model, you will be prompted to download it. You may also be prompted to authenticate with the provider.
## Changing the AI model
These instructions are for Visual Studio. For instructions on different clients, click the appropriate tab at the top of this page.
To use multi-model Copilot Chat, you must use Visual Studio 2022 version 17.12 or later. See the [Visual Studio downloads page](https://visualstudio.microsoft.com/downloads/).
> [!NOTE]
>
> * If you use Copilot Extensions, they may override the model you select.
> * Experimental pre-release versions of the models may not interact with all filters correctly, including the setting to block suggestions matching public code (see [Managing GitHub Copilot policies as an individual subscriber](/en/enterprise-cloud@latest/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)).
1. In the Visual Studio menu bar, click **View**, then click **GitHub Copilot Chat**.
2. In the bottom right of the chat view, select the **CURRENT-MODEL** [icon] dropdown menu, then click the AI model of your choice.
> [!NOTE]
> If you select **Auto**, auto model selection will select the best model based on the task. See [About GitHub Copilot auto model selection](/en/enterprise-cloud@latest/copilot/concepts/models/auto-model-selection).
## Changing the AI model
These instructions are for the JetBrains IDEs. For instructions on different clients, click the appropriate tab at the top of this page.
> [!NOTE]
>
> * If you use Copilot Extensions, they may override the model you select.
> * Experimental pre-release versions of the models may not interact with all filters correctly, including the setting to block suggestions matching public code (see [Managing GitHub Copilot policies as an individual subscriber](/en/enterprise-cloud@latest/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)).
For reasoning models that support configurable thinking effort, you can control how much reasoning the model applies to each request.
1. Click the **[icon]** icon in the status bar.
2. In the popup menu, click **Open GitHub Copilot Chat**.
3. In the bottom right of the chat view, select an AI model of your choice from the **CURRENT-MODEL** [icon] dropdown menu.
4. Optionally, hover over a reasoning model that supports configurable thinking effort.
 1. In the **Thinking Effort** submenu, select an effort level. Nonreasoning models do not display the **Thinking Effort** submenu.
> [!NOTE]
> If you select **Copilot Fusion** and then an effort level, Copilot Fusion will select the best model and execution pattern based on the task. See [About GitHub Copilot Fusion](/en/enterprise-cloud@latest/copilot/concepts/models/copilot-fusion).
> [!TIP]
> Model selection is also available when using Copilot as an agent in Jetbrains Air. For more information, see [GitHub Copilot in IDEs](/en/enterprise-cloud@latest/copilot/concepts/copilot-surfaces/copilot-in-ides).
## Changing the AI model
These instructions are for the Eclipse IDE. For instructions on different clients, click the appropriate tab at the top of this page.
> [!NOTE]
>
> * If you use Copilot Extensions, they may override the model you select.
> * Experimental pre-release versions of the models may not interact with all filters correctly, including the setting to block suggestions matching public code (see [Managing GitHub Copilot policies as an individual subscriber](/en/enterprise-cloud@latest/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)).
1. Click the **[icon]** icon in the status bar.
2. In the popup menu, click **Open Chat**.
3. In the bottom right of the chat panel, click the currently selected AI model, then select an alternative model from the popup menu.
> [!NOTE]
> If you select **Auto**, auto model selection will select the best model based on the task. See [About GitHub Copilot auto model selection](/en/enterprise-cloud@latest/copilot/concepts/models/auto-model-selection).
## Changing the AI model
These instructions are for Xcode. For instructions on different clients, click the appropriate tab at the top of this page.
To use multi-model Copilot Chat, you must install the GitHub Copilot for Xcode extension. See [Installing the GitHub Copilot extension in your environment](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension).
> [!NOTE]
>
> * If you use Copilot Extensions, they may override the model you select.
> * Experimental pre-release versions of the models may not interact with all filters correctly, including the setting to block suggestions matching public code (see [Managing GitHub Copilot policies as an individual subscriber](/en/enterprise-cloud@latest/copilot/how-tos/manage-your-account/manage-policies#enabling-or-disabling-suggestions-matching-public-code)).
1. To open the chat view, click **Editor** in the menu bar, then click **[icon] Copilot** then **Open Chat**. Copilot Chat opens in a new window.
2. In the bottom right of the chat view, select the **CURRENT-MODEL** [icon] dropdown menu, then click the AI model of your choice.
> [!NOTE]
> If you select **Auto**, auto model selection will select the best model based on the task. See [About GitHub Copilot auto model selection](/en/enterprise-cloud@latest/copilot/concepts/models/auto-model-selection).
## Further reading
* [Changing the AI model for GitHub Copilot inline suggestions](/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/change-the-completion-model)
* [AI model comparison](/en/enterprise-cloud@latest/copilot/reference/ai-models/model-comparison)
* [AI language models in VS Code](https://code.visualstudio.com/docs/copilot/language-models#_bring-your-own-language-model-key) in the Visual Studio Code documentation.
