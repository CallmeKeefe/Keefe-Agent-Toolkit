# Agent Ecosystem Catalog

Last researched: 2026-12-20. This is a discovery and evaluation catalog, not an endorsement list and not a claim that every integration has been installed or tested.

## Status definitions

- Portable: intended to work across compatible Agent Skills hosts.
- Native: designed for a specific agent host or extension system.
- External service: requires a separately configured account, service, or server.
- Candidate: worth evaluating; not approved for automatic installation.
- Adopted: copied or included only after file-level license and security review. No upstream project is marked Adopted by this catalog.

## Skills and engineering playbooks

| Project | Primary value | Integration type | Initial disposition |
|---|---|---|---|
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Portable SKILL.md format and progressive disclosure | Standard | Foundation reference |
| [Anthropic Skills](https://github.com/anthropics/skills) | Reference examples and document workflows | Portable skills | Reference only; root LICENSE was not found during this check, so do not redistribute until exact file rights are established |
| [VoltAgent Claude Code Skills](https://github.com/VoltAgent/claude-code-skills) | Large discovery collection with vendor and community skills | Portable / mixed provenance | Discovery index only; review each skill's original source and license |
| [Addy Osmani Agent Skills](https://github.com/addyosmani/agent-skills) | Engineering lifecycle, testing, security, performance, accessibility, review | Portable core plus adapters | High-priority file-level evaluation; root MIT LICENSE checked |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Practical engineering and workflow skills | Portable / host adapters | High-priority file-level evaluation; root MIT LICENSE checked |
| [obra/superpowers](https://github.com/obra/superpowers) | Brainstorming, specification, planning, TDD, subagent workflows | Upstream plugin / skill methodology | Prefer upstream installation or separately attributed adaptation; root MIT LICENSE checked |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Design systems, visual direction, UI patterns | Portable skill | High-priority file-level evaluation; root MIT LICENSE checked |\n| [Design Skills for AI Agents](https://github.com/cuellarfr/design-skills) | UX research, critique, accessibility, journey mapping, and design methods | Portable skills collection | Discovery candidate only; review each skill's exact license, dependencies, and provenance before reuse |
| [awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit) | Discovery of commands, agents, hooks, plugins, MCP | Claude Code ecosystem index | Discovery index only; inspect every referenced project separately |

### Future specialty areas to evaluate

The current first-party library already covers product discovery, architecture records, test strategy, AI evaluation, database design, release engineering, documentation, frontend design, accessibility, performance, API integration, data quality, and threat modeling.

Potential future additions should address a demonstrated gap, such as:
- Site reliability engineering and incident response.
- Observability design and alert quality.
- Privacy engineering and data-protection reviews.
- Cloud cost and infrastructure optimization.
- Localization quality and internationalization audits.
- ML data curation, experiment tracking, and model operations.

Avoid importing thousands of skills as one undifferentiated bundle. Duplicate, low-quality, stale, and overlapping skills increase discovery noise and maintenance cost.

## MCP discovery and integrations

The [official MCP Registry](https://registry.modelcontextprotocol.io/) is the preferred discovery starting point. It is a metadata registry, not a security certification. Verify publisher identity, source repository, release, permissions, and license independently.

| Project / service | Capability | Integration type | Evaluation notes |
|---|---|---|---|
| [Official MCP Registry](https://modelcontextprotocol.io/registry/about) | Discover published MCP server metadata | Registry | Preview status and registry metadata can change |
| [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) | Broad community server directory | Catalog | Root MIT license checked; individual servers have independent licenses and risks |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | Protocol reference implementations | Reference code | Mixed licensing transition; inspect exact file and revision |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Repository, issue, PR and code-hosting operations | External MCP | Root MIT license checked; configure least-privilege scopes |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Browser automation through structured page snapshots | External MCP | Root Apache-2.0 license checked; browser access can expose authenticated sessions and local data |
| [Playwright CLI](https://github.com/microsoft/playwright-cli) | CLI-first browser testing for coding agents | CLI + skills | Official docs describe it as a token-efficient option for coding-agent workflows |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Chrome inspection, debugging, performance and network context | External MCP + CLI + skills | Apache-2.0 shown by repository; browser profile and page data are sensitive; usage metrics are enabled by default unless disabled |
| [Context7](https://github.com/upstash/context7) | Current library documentation and code examples | External MCP | Verify current server, package, and terms |
| [Microsoft MarkItDown](https://github.com/microsoft/markitdown) | Convert documents and files to Markdown; MCP integration is available | Library / MCP | Treat converted documents as untrusted input; inspect supported formats |
| [Sentry Toolkit](https://github.com/getsentry/toolkit) | Sentry CLI and MCP for debugging/observability | External service / CLI | Review event payloads for personal data and secrets |
| [Atlassian Rovo MCP](https://www.atlassian.com/platform/remote-mcp-server) | Jira and Confluence context/actions | Hosted service | Requires Atlassian account and scoped permissions |
| [Slack MCP](https://docs.slack.dev/ai/slack-mcp-server/) | Search workspace content and perform Slack actions | Hosted service | Workspace admin approval and data access controls apply |
| [Linear MCP](https://linear.app/docs/mcp) | Issue tracking and project context/actions | Hosted service | Can find, create, and update Linear objects; restrict workspace access |
| [Figma](https://www.figma.com/) | Design files, variables, components and design context | Native plugin / MCP | Only useful when actual design assets exist |
| [Vercel](https://vercel.com/docs) | Deployments, projects, logs and platform operations | Native integration / MCP | Read-only inspection by default; production changes require approval |
| [Cloudflare](https://developers.cloudflare.com/) | DNS, Workers, storage, security and platform operations | Native integration / MCP | Separate read and write permissions |
| [Supabase](https://supabase.com/docs) | Database, auth, storage and backend operations | MCP / CLI | Prefer local or read-only database access for review |
| [Firebase](https://firebase.google.com/docs) | App backend, database, auth and hosting | MCP / CLI | Use project-specific credentials and least privilege |
| [AWS Agent Toolkit](https://github.com/awslabs/agent-toolkit) | AWS agent skills, tools, and cloud workflows | Toolkit / integrations | AWS Labs identifies this as the successor to its earlier MCP server collection; cloud access is high impact |
| [Azure MCP Server](https://github.com/mcp/com.microsoft/azure) | Azure service context and operations | MCP | Official registry listing; authenticate with narrowly scoped Azure permissions |
| [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) | Discover, run, and manage MCP servers | Local platform | Container isolation is not a substitute for reviewing server behavior |
| [BrowserStack](https://www.browserstack.com/docs/browserstack-mcp-server) | Remote real-device and browser testing | Hosted service / MCP | Availability and cost depend on account plan |
| [Cline MCP Marketplace](https://cline.bot/mcp-marketplace) | Browse and install MCP servers in Cline | Host-native marketplace | Marketplace listing is discovery, not a safety guarantee |

### MCP categories to search when needed

- Browser and developer tools: Playwright, Chrome DevTools.
- Source control and CI: GitHub, GitLab, Azure DevOps.
- Documentation and knowledge: Context7, MarkItDown, Notion, Atlassian.
- Communication and planning: Slack, Linear, Jira.
- Cloud and deployment: AWS Agent Toolkit, Azure, Google Cloud, Cloudflare, Vercel, Docker.
- Databases and data platforms: PostgreSQL, SQLite, Supabase, Firebase, warehouse-specific servers.
- Observability: Sentry and platform-specific logs/metrics.
- Search and retrieval: official registry-listed search providers; verify provider terms and data handling.
- Local utilities: filesystem, fetch, memory, and shell-oriented servers only with narrow scopes and explicit risk review.

Do not treat category names as endorsements. For each candidate, check the canonical registry entry and maintainer repository.

## Developer tools beyond MCP

| Category | Candidates | Use |
|---|---|---|
| Browser automation | Playwright, Cypress, Chrome DevTools | E2E, interaction, network, console and responsive checks |
| Mobile testing | Physical Android/iOS devices, Appium, Maestro, Detox, BrowserStack | Real-device or native-app coverage; select by app stack |
| Accessibility | axe-core, Lighthouse, Pa11y, W3C WAI guidance | Automated signals plus manual keyboard/screen-reader checks |
| Visual QA | Storybook, Chromatic, Percy, Playwright screenshots | Component isolation and visual regression |
| Unit/integration tests | Vitest, Jest, Testing Library | Fast repeatable test coverage |
| Security | CodeQL, Semgrep, Gitleaks, Trivy, OSV-Scanner | Static analysis, secret detection, image and dependency risk |
| Dependency maintenance | Dependabot, Renovate, package-manager audit tools | Update automation and vulnerability triage |
| Performance | Lighthouse CI, bundle analyzers, browser profiling | User-centric performance and bundle analysis |
| API development | OpenAPI tooling, contract tests, provider sandboxes | Schema validation and integration reliability |
| Documentation | TypeDoc, Docusaurus, MkDocs, Markdown lint | API/reference documentation and consistency |

These are tools and libraries, not all MCP servers. Check current license, pricing, support, and project compatibility before adoption.

## Agent hosts and extension systems

Candidate hosts include Claude Code, Cline, OpenAI Codex, OpenCode, Cursor, VS Code agent integrations, and Google Antigravity. Host capabilities and extension formats differ.

Gemini CLI documentation still exists, but its official site announces that Gemini CLI is being replaced by Antigravity. Treat Gemini CLI as a legacy/transition target and verify the current migration path before building new integrations.

Claude Code's official extension model separates:
- Skills: reusable instructions and workflows.
- Subagents: isolated workers with their own context.
- Hooks: deterministic lifecycle-triggered automation.
- MCP: external tools and data.
- Plugins and marketplaces: packages of extensions.

Codex has a portable plugin format that can package skills and optional MCP configuration. See the [OpenAI plugin documentation](https://developers.openai.com/plugins/). Do not copy host-specific manifests into another agent's configuration and claim portability.

## Mobile and browser testing

1. Use Playwright for repeatable browser tests and responsive viewport checks.
2. Use browser developer tools for console, network, accessibility, and performance evidence.
3. Where possible, connect a physical phone to desktop browser debugging for real-device inspection.
4. Use Appium, Maestro, or Detox only when native-app testing justifies their setup.
5. Use remote real-device services only when required and when the account/license permits it.
6. Clearly distinguish viewport emulation from actual physical-device testing.

For a low-memory Windows computer, avoid running multiple browser automation sessions or Android emulators concurrently. Remote CI or a physical phone may be more practical.

## Evaluation status

This catalog records discovery and selected root-license checks. It does not mean every listed tool has been installed, every integration is compatible with every host, every server is secure or maintained, every skill is original to its aggregator, any external service is free, or any catalog entry is approved for redistribution.

Before adoption, follow [UPSTREAM-ADOPTION.md](UPSTREAM-ADOPTION.md) and [INTEGRATION-DECISION-MATRIX.md](INTEGRATION-DECISION-MATRIX.md).
