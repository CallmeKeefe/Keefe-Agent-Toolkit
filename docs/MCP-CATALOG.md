# MCP Catalog

MCP provides tool access; it is not the same thing as a skill or plugin. A connected server may read or modify external data depending on its tools and credentials.

## Recommended starting point

### Playwright

Upstream: https://github.com/microsoft/playwright-mcp

- License checked: Apache-2.0.
- Use for browser exploration, interaction, screenshots, and web UI testing.
- Upstream requires Node.js 20+.
- Upstream documents Claude Code and Cline configuration.
- Upstream also points coding agents toward Playwright CLI + skills as a potentially more token-efficient option than MCP.

Example Claude Code command from upstream documentation:

```powershell
claude mcp add playwright npx @playwright/mcp@latest
```

This command installs/configures an MCP server; it does not install the browser binaries or prove that your application tests pass. Review the current upstream docs before running it.

### GitHub MCP

Upstream: https://github.com/github/github-mcp-server

- License checked: MIT.
- Use for repository, issue, pull request, and Actions context.
- Prefer the hosted OAuth flow when supported by the host.
- If using a token, use the narrowest permissions that fit the task and store it in the host's secure credential facility.
- Keep read-only access as the default. Enable write actions only when needed.

Hosted endpoint documented by GitHub:

```json
{
  "type": "http",
  "url": "https://api.githubcopilot.com/mcp/"
}
```

The host must support remote MCP and the applicable OAuth or token authentication. Do not paste credentials into this example.

## MCP review checklist

Before connecting any server:
1. Confirm the publisher and canonical repository.
2. Read its license, security policy, and installation instructions.
3. Inspect the tool list and whether tools can write, delete, deploy, or access private data.
4. Check whether the server executes local code or downloads packages at runtime.
5. Use least privilege and a separate account/token where practical.
6. Test on a non-production repository first.
7. Disconnect it when no longer needed.

Never add a random MCP server because an agent recommends it. Verify its source and permissions first.
