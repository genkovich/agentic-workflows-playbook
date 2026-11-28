# Adding personal custom instructions for GitHub Copilot
Customize GitHub Copilot Chat responses to match your personal preferences.
> [!NOTE] Personal custom instructions are only supported for GitHub Copilot Chat in GitHub.
You can layer multiple types of custom instructions to shape GitHub Copilot Chat responses. For an overview, see [Custom instructions for GitHub Copilot](/en/enterprise-cloud@latest/copilot/concepts/prompting-and-context/custom-instructions).
## About personal custom instructions for Copilot Chat
Personal custom instructions apply to every conversation you have on the GitHub website, so Copilot always responds in your preferred language, tone, and style.
Examples of instructions you can add:
* `Always respond in Spanish.`
* `Use a helpful, collegial tone. Keep explanations brief, but provide enough context to understand the code.`
* `Always provide examples in TypeScript.`
Multiple types of custom instructions can apply to a request sent to Copilot. Personal instructions take the highest priority. Repository instructions come next, and then organization instructions are prioritized last. However, all sets of relevant instructions are provided to Copilot.
Whenever possible, try to avoid providing conflicting sets of instructions. If you are concerned about response quality, you can temporarily disable repository instructions. See [Adding repository custom instructions for GitHub Copilot](/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions?tool=webui).
## Adding personal custom instructions
To add personal custom instructions on GitHub:
1. Open [Copilot Chat](https://github.com/copilot).
2. In the bottom left corner, click your profile picture. Then click **[icon] Personal instructions**.
3. Add natural language instructions to the text box.
 Use any format. For example, a single block of text, each instruction on a new line, or instructions separated by blank lines.
4. Optionally, use a template for common instructions. Click [icon] and select a template.
 When you select a template, placeholder text appears. Replace placeholders like `{format}` with your preferences.
5. Click **Save**.
Your instructions are now active and remain active until you change or remove them.
Did you successfully add personal custom instructions?
Yes No
## Further reading
* [Custom instructions](/en/enterprise-cloud@latest/copilot/tutorials/customization-library/custom-instructions)—a curated collection of examples