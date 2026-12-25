# MCP Catalog

MCP provides tool access; it is not the same thing as a skill or plugin. A connected server may read, write, delete, publish, or access external data depending on its tools and credentials.

## Start with the official registry

- Registry overview: https://modelcontextprotocol.io/registry/about
- Registry browser: https://registry.modelcontextprotocol.io/

The registry is a discovery mechanism, not a security certification. Verify the publisher, canonical repository, release, license, permissions, and security policy independently.

## High-value candidates

| Server / service | Primary use | Selection notes |
|---|---|---|
| [GitHub MCP](https://github.com/github/github-mcp-server) | Repositories, issues, PRs, Actions | Start read-only; scope write access narrowly |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Browser interaction and exploratory UI QA | Prefer CLI for token-efficient coding-agent loops; MCP for persistent exploratory sessions |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Browser debugging, performance, network and console | Supports MCP, CLI, and companion skills; use an isolated test profile |
| [Context7](https://github.com/upstash/context7) | Current library documentation | Verify package and host setup; documentation is not a substitute for testing |
| [MarkItDown](https://github.com/microsoft/markitdown) | Document conversion and extraction | Treat converted content as untrusted; conversion does not prove factual accuracy |
| [Sentry Toolkit](https://github.com/getsentry/toolkit) | Error and observability investigation | Review event payloads for secrets and personal data |
| [Atlassian Rovo MCP](https://www.atlassian.com/platform/remote-mcp-server) | Jira and Confluence | Only if the project uses Atlassian; limit workspace permissions |
| [Slack MCP](https://docs.slack.dev/ai/slack-mcp-server/) | Workspace search and actions | Requires an approved Slack app and workspace controls |
| [Linear MCP](https://linear.app/docs/mcp) | Issue tracking and project planning | Can find, create, and update objects; restrict access |
| [AWS Agent Toolkit](https://github.com/awslabs/agent-toolkit) | AWS agent skills and cloud workflows | AWS Labs identifies it as the successor to its earlier MCP server collection |
| [Azure MCP Server](https://github.com/mcp/com.microsoft/azure) | Azure service context and operations | Official registry listing; verify exact server and scopes |
| [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) | Discover and manage MCP servers | Containerization does not remove the need for source review |
| [BrowserStack MCP](https://www.browserstack.com/docs/browserstack-mcp-server) | Remote browser/device testing | Check account plan, cost, and data-handling terms |
| [Supabase MCP](https://github.com/supabase/mcp) | Supabase project, database, logs, and development tools | Scope to one project; prefer read-only mode and restrict feature groups; review all writes |
| [Vercel MCP](https://vercel.com/docs/agent-resources/vercel-mcp) | Projects, deployments, preview URLs, runtime logs, and errors | Requires OAuth and team access; hosted deployment access does not grant localhost access |
| [Firebase MCP](https://firebase.google.com/docs/ai-assistance/mcp-server) | Firebase project, Authentication, Firestore, SQL Connect, and rules context | Local stdio server with potentially broad project access; test in a non-production project |
| [Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) | Design context, variables, components, screenshots, and approved canvas writes | Prefer official remote endpoint; check client support, file access, seat/plan limits, and write scopes |
| [Storybook MCP](https://storybook.js.org/docs/ai/reference/mcp-server/) | Component docs, story discovery/previews, changed stories, and supported story tests | Runs with local Storybook; docs tools may require a components manifest and tests require configured addons |
| [shadcn MCP](https://ui.shadcn.com/docs/mcp) | Search, browse, inspect, and install items from configured component registries | Inspect registry source/license and generated code; require approval before installation |

This is a shortlist, not a complete inventory. Use the official registry for current candidates and add a server to this file only after evaluating its concrete use case.

## Example: Playwright MCP

Upstream: https://github.com/microsoft/playwright-mcp

- License checked separately in SOURCES.md.
- Upstream documents Node.js 20+ and common MCP client configuration.
- Use for browser exploration, interaction, screenshots, and UI investigation.
- For coding agents that prefer concise CLI interactions, compare Playwright CLI: https://playwright.dev/docs/getting-started-cli.

Example Claude Code command from upstream documentation:

```powershell
claude mcp add playwright npx @playwright/mcp@latest
```

This configures an MCP server; it does not install all browser binaries or prove that application tests pass. Review current upstream documentation before running it.

## Example: Chrome DevTools MCP

Upstream: https://github.com/ChromeDevTools/chrome-devtools-mcp

A credential-free example configuration is provided in mcp/examples/chrome-devtools.mcp.json. The example uses an isolated browser profile and opts out of the server's usage-statistics collection. The upstream documentation says usage statistics are enabled by default unless disabled.

The server can inspect and control browser pages. Treat page content as data exposed to the connected MCP client. Use a dedicated test browser, do not sign into personal accounts, and avoid sensitive pages. The example does not guarantee that all browser data is isolated from the host operating system.

Review the current upstream README and privacy notes before enabling it.

## Example: GitHub MCP

Upstream: https://github.com/github/github-mcp-server

- License checked separately in SOURCES.md.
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

The host must support remote MCP and applicable authentication. Never paste credentials into this example.

## Example: Linear remote MCP

Linear documents a hosted remote MCP endpoint at https://mcp.linear.app/mcp. A credential-free example is provided in mcp/examples/linear-remote.mcp.json. The client may initiate an OAuth authorization flow; account access and permissions remain controlled by Linear. Test with a non-sensitive workspace before using it for project data.

## Example: Supabase MCP

Official docs: https://supabase.com/docs/guides/ai-tools/mcp

Supabase documents a hosted MCP endpoint and a local development endpoint. Its documentation supports project scoping and a read-only mode; feature groups can also be restricted to reduce exposed tools. The server can expose powerful database and project operations, so start with a dedicated development project, read-only access, and only the feature groups needed. Keep confirmation controls enabled for migrations, SQL execution, resource creation, and other writes. Never connect an end-user-facing product directly to a developer-scoped MCP session.

## Example: Firebase MCP

Official docs: https://firebase.google.com/docs/ai-assistance/mcp-server

Firebase documents a local stdio MCP server compatible with multiple MCP clients, including Claude Code, Codex, Cursor, Cline, Antigravity, and VS Code Copilot. Its capabilities can include project management, Authentication, Firestore, SQL Connect, security rules, and messaging. Treat this as a developer tool with potentially broad project access. Use a dedicated test project and review the current tool list before connecting.

## Design-tool MCP notes

### Figma MCP

Official documentation: https://developers.figma.com/docs/figma-mcp-server/

The official remote endpoint is https://mcp.figma.com/mcp. The server can provide structured design context (frames, components, variables, and layout) and, where supported and authorized, write native content to Figma. Confirm supported client, account/seat eligibility, selected file access, and exact read/write tools before connecting. Use read-only inspection first; require task-specific approval before canvas changes. Figma MCP does not automatically implement production code—the agent must adapt output to the project's components, tokens, and tests.

### Storybook MCP

Official documentation: https://storybook.js.org/docs/ai/reference/mcp-server/

Storybook MCP runs with a local Storybook development server. Available tools depend on the framework and addons; documentation tools may require a components manifest, and story tests require the relevant testing addon. Storybook recommends its skills/CLI for many workflows, so compare those with MCP before connecting. Keep the dev server on a safe local environment and do not expose it publicly without a separate security review.

### shadcn MCP

Official documentation: https://ui.shadcn.com/docs/mcp

The official shadcn MCP server can browse, search, and install components/blocks from shadcn-compatible registries configured in components.json. Inspect the registry, source files, license, dependencies, aliases, and framework compatibility before installing. Treat private and third-party registries as untrusted; keep registry tokens outside committed files. The server's ability to install items does not mean installation is automatically approved.

## Other MCP categories

Search the registry for a specific need rather than installing a broad bundle:

- Source control and CI: GitHub, GitLab, Azure DevOps.
- Documentation and knowledge: Context7, MarkItDown, Notion, Atlassian.
- Communication and planning: Slack, Linear, Jira.
- Cloud and deployment: AWS Agent Toolkit, Azure, Google Cloud, Cloudflare, Vercel, Docker.
- Databases and analytics: PostgreSQL, SQLite, Supabase, Firebase, and warehouse-specific integrations.
- Observability: Sentry and platform-specific logs/metrics.
- Search and retrieval: registry-listed providers; review query logging and data retention.
- Local filesystem and shell utilities: only with narrowly scoped directories and explicit approval.

## MCP review checklist

Before connecting any server:

1. Confirm publisher identity and canonical repository.
2. Read its license, security policy, and installation instructions.
3. Inspect the tool list and identify write, delete, deploy, publish, and private-data capabilities.
4. Check whether it executes local code or downloads packages at runtime.
5. Use least privilege and a separate account/token where practical.
6. Test on a non-production project first.
7. Review data sent to the server and its retention terms.
8. Disconnect it when no longer needed.

Never add a random MCP server because an agent recommends it. Verify its source and permissions first.


## Example: Vercel MCP

Official docs: https://vercel.com/docs/agent-resources/vercel-mcp

Vercel's official remote MCP supports project/deployment discovery, deployment inspection, URL fetching, runtime logs, and runtime errors. It requires a separate OAuth authorization and access to the relevant Vercel team. MCP and CLI authentication are separate. Begin with read-only inspection; deployment, domain, environment-variable, and production writes require explicit approval.

Example global setup command from Vercel documentation (verify current options before running):

    npx -y add-mcp https://mcp.vercel.com -g

A Vercel connection is not a tunnel to the developer's local machine. For localhost testing, the coding agent needs authorized local terminal access plus a browser tool that can reach the local port.
