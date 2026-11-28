# Configuring an MCP server allowlist for your enterprise

Define which MCP servers your users can and cannot use without the need for a private registry.

## About allowlists

You can define an allowlist and denylist to control which MCP servers users in your enterprise can run in Copilot clients and cloud sandboxes. These lists are defined in your enterprise's `managed-settings.json`, which you can store on GitHub. For more information, see [MCP server usage in your company](/en/enterprise-cloud@latest/copilot/concepts/enterprise/mcp-management).

`allowedMcpServers` and `deniedMcpServers` apply to MCP servers defined in user settings and repository settings, but **don't** apply to MCP servers defined in repository custom agent profiles. However, you can prevent use of MCP servers configured in custom agent profiles by ensuring that any required domains to start them are not allowed by the organization or repository-level custom firewall. See [Customizing or disabling the firewall for GitHub Copilot](/en/enterprise-cloud@latest/copilot/how-tos/agents/copilot-coding-agent/customizing-or-disabling-the-firewall-for-copilot-coding-agent).

These controls also apply to Copilot connectors on clients that support MCP managed settings. If you define an allowlist, users can only use connectors whose URLs match an allowlist entry. See [Allowing Copilot connectors](#allowing-copilot-connectors).

## Prerequisites

* For any MCP servers to run, the **MCP servers in Copilot** policy must be enabled for your enterprise or for organizations where MCP servers should be allowed.
* If you currently restrict MCP servers to a custom registry, we recommend turning off this restriction to avoid conflicts with your new allowlist and maintain a single source of truth. Set the **Restrict MCP access to registry servers** policy to **Allow all**, and optionally clear the value for **MCP Registry URL**.

You can find these settings in the <svg version="1.1" width="16" height="16" viewBox="0 0 16 16" class="octicon octicon-mcp" aria-label="MCP" role="img"><path d="M5.52 1.12a3.578 3.578 0 0 1 6.078 2.98 3.578 3.578 0 0 1 2.982 6.08l-3.292 3.293a.252.252 0 0 0 0 .354l.843.843a.749.749 0 1 1-1.06 1.06l-.844-.843a1.75 1.75 0 0 1 0-2.474L13.52 9.12a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0L7.731 9.03A.75.75 0 0 1 6.67 7.97l2.85-2.85a2.08 2.08 0 0 0 0-2.94 2.08 2.08 0 0 0-2.94 0l-4.799 4.8A.75.75 0 0 1 .72 5.92Z"></path><path d="M7.52 3.12a.749.749 0 1 1 1.06 1.06L5.731 7.03A2.079 2.079 0 0 0 8.67 9.97l2.85-2.85a.749.749 0 1 1 1.06 1.06l-2.849 2.85A3.578 3.578 0 0 1 4.67 5.97Z"></path></svg> **MCP** section of your Copilot policies. See [Managing policies and features for GitHub Copilot in your enterprise](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies).

## Defining an allowlist or denylist

1. Create a `managed-settings.json` file for your enterprise. Most enterprises store this file in a `.github-private` repository. You can also install it directly on users' machines using mobile device management. See [Choosing how to deploy enterprise-managed settings to users](/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/deploy-managed-settings#deploying-server-managed-settings).
2. Edit the file to define an allowlist and denylist for MCP servers. You can match by name, server URL, or specific commands. For syntax details, see [allowedMcpServers](/en/enterprise-cloud@latest/copilot/reference/enterprise-administrators/enterprise-managed-settings#allowedmcpservers), and [deniedMcpServers](/en/enterprise-cloud@latest/copilot/reference/enterprise-administrators/enterprise-managed-settings#deniedmcpservers) in "Enterprise managed settings."

   The following example allows servers that match any of the three allowlist entries. The filesystem server configured to access the root filesystem is always blocked, even if it also matches an allowlist entry.

   ```json copy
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

## Allowing Copilot connectors

Copilot connectors are remote MCP servers, so you allow or block them with `serverUrl` entries. If you don't define `allowedMcpServers`, connectors are allowed unless they match a `deniedMcpServers` entry, and you don't need to add them. If you define `allowedMcpServers`, connectors are blocked unless their URLs match an entry.

To allow all connectors, including connectors added in the future, add the following wildcard entry to your existing `allowedMcpServers` list.

```json copy
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.github.com/copilot-connectors/api/v1/connectors/*/mcp" }
  ]
}
```

To allow only specific connectors, add an entry for each connector's URL instead. For the URL of each connector, see [Connector URLs](#connector-urls). For example, the following entries allow the Slack and Sentry connectors.

```json copy
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotslackmcp/mcp" },
    { "serverUrl": "https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotsentrymcp/mcp" }
  ]
}
```

These examples show only the connector entries. Keep the other entries in your allowlist, because any MCP server that doesn't match an entry is blocked.

To block specific connectors, add their URLs to `deniedMcpServers`. Because deny rules take precedence, you can combine the wildcard allowlist entry with denylist entries to allow all connectors except the ones you block. To block all connectors, add the wildcard URL to `deniedMcpServers`.

### Connector URLs

<div class="ghd-tool rowheaders">

| Connector            | MCP server URL                                                                                  |
| -------------------- | ----------------------------------------------------------------------------------------------- |
| Airtable             | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotairtablemcp/mcp`      |
| Amplitude            | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotamplitudemcp/mcp`     |
| Apify                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotapifymcp/mcp`         |
| Atlassian Rovo       | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotatlassianrovomcp/mcp` |
| Azure Data Explorer  | `https://api.github.com/copilot-connectors/api/v1/connectors/kusto/mcp`                         |
| Bitly                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotbitlymcp/mcp`         |
| Box                  | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotboxmcp/mcp`           |
| Buildkite            | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotbuildkitemcp/mcp`     |
| Calendly             | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotcalendlymcp/mcp`      |
| Canva                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotcanvamcp/mcp`         |
| ClickUp              | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotclickupmcp/mcp`       |
| Cloudflare           | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotcloudflaremcp/mcp`    |
| Composio             | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotcomposiomcp/mcp`      |
| Figma                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotfigmamcp/mcp`         |
| Grafana Cloud        | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotgrafanamcp/mcp`       |
| LaunchDarkly         | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotlaunchdarklymcp/mcp`  |
| Linear               | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotlinearmcp/mcp`        |
| Lucid                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotlucidmcp/mcp`         |
| Microsoft Learn Docs | `https://api.github.com/copilot-connectors/api/v1/connectors/microsoftlearndocsmcpserver/mcp`   |
| Miro                 | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotmiromcp/mcp`          |
| Mixpanel             | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotmixpanelmcp/mcp`      |
| Neon                 | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotneonmcp/mcp`          |
| Netlify              | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotnetlifymcp/mcp`       |
| Notion               | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotnotionmcp/mcp`        |
| Port                 | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotportmcp/mcp`          |
| Postman              | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotpostmanmcp/mcp`       |
| Sentry               | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotsentrymcp/mcp`        |
| Slack                | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotslackmcp/mcp`         |
| Statsig              | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotstatsigmcp/mcp`       |
| Supabase             | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotsupabasemcp/mcp`      |
| Vercel               | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotvercelmcp/mcp`        |
| Webflow              | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotwebflowmcp/mcp`       |
| Wix                  | `https://api.github.com/copilot-connectors/api/v1/connectors/githubcopilotwixmcp/mcp`           |
| Work IQ              | `https://api.github.com/copilot-connectors/api/v1/connectors/workiqmcp/mcp`                     |

</div>

## Evaluation rules

Copilot clients evaluate MCP servers in this order:

1. Always allow built-in default servers, such as the built-in GitHub MCP server.
2. Block the server if it matches any entry in `deniedMcpServers`.
3. If `allowedMcpServers` is present, block the server if it does not match an entry.
4. Block the server if its URL or command contains an unresolved variable, such as `${VARIABLE}` or `$VARIABLE`, because the client cannot verify the server.

If a client receives settings from multiple `managed-settings.json` deployment methods, all the settings apply. A deny rule from any source blocks the server, and a server must match an allowlist entry at every layer that defines one.

If an allowlist or denylist is malformed (for example, has invalid JSON), the client treats the policy as an empty `allowedMcpServers` list. This blocks all servers except built-in default servers.

If the client cannot determine a policy layer because of a retrieval or device-discovery error, it retains the previously enforced policy. The effective policy can become more restrictive, but not less restrictive.