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
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Design systems, visual direction, UI patterns | Portable skill | High-priority file-level evaluation; root MIT LICENSE checked |
| [awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit) | Discovery of commands, agents, hooks, plugins, MCP | Claude Code ecosystem index | Discovery index only; inspect every referenced project separately |

### Skills to evaluate next

- Requirements interview and product discovery
- Architecture and ADR writing
- Repository reconnaissance and dependency mapping
- Test strategy, test design, debugging and failure triage
- Code review and simplification
- Security threat modeling and secure implementation
- Accessibility, responsive UI and visual QA
- Performance profiling and bundle analysis
- Documentation, migration and release engineering
- Data engineering, SQL, notebooks and evaluation
- AI application engineering, prompt evaluation and model integration
- Mobile app testing and cross-device QA

Avoid importing thousands of skills as one undifferentiated bundle. Duplicate, low-quality, stale, and overlapping skills increase discovery noise and maintenance cost.

## MCP discovery and integrations

| Project / service | Capability | Integration type | Evaluation notes |
|---|---|---|---|
| [Official MCP Registry](https://modelcontextprotocol.io/registry/about) | Discover published MCP server metadata | Registry | Primary discovery source; currently described as preview |
| [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) | Broad community server directory | Catalog | Root MIT license checked; individual servers have independent licenses and risks |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | Protocol reference implementations | Reference code | Licensing transition is mixed: new code/specification Apache-2.0, documentation CC-BY-4.0, some older contributions remain MIT |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Repository, issue, PR and code-hosting operations | External MCP | Root MIT license checked; configure least-privilege scopes |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Browser automation through structured page snapshots | External MCP | Root Apache-2.0 license checked; browser access can expose authenticated sessions and local data |
| [Playwright CLI](https://github.com/microsoft/playwright-cli) | CLI-first browser testing for coding agents | CLI + skills | Evaluate alongside MCP; pin versions and test locally |
| [Context7](https://github.com/upstash/context7) | Current library documentation and code examples | External MCP | Useful for reducing stale API assumptions; verify current server and terms |
| [Vercel](https://vercel.com/docs) | Deployments, projects, logs and platform operations | Native integration / MCP | Use read-only inspection by default; deployment and production changes require approval |
| [Cloudflare](https://developers.cloudflare.com/) | DNS, Workers, storage, security and platform operations | Native integration / MCP | High-impact account access; separate read and write permissions |
| [Supabase](https://supabase.com/docs) | Database, auth, storage and backend operations | MCP / CLI | Prefer local or read-only database access for review; protect production data |
| [Firebase](https://firebase.google.com/docs) | App backend, database, auth and hosting | MCP / CLI | Use project-specific credentials and least privilege |
| [Figma](https://www.figma.com/) | Design files, variables, components and design context | Native plugin / MCP | Only useful when actual Figma design assets exist |
| [Sentry](https://docs.sentry.io/) | Error monitoring and debugging context | MCP / service integration | Remove personal data and secrets from event payloads and logs |
| [BrowserStack](https://www.browserstack.com/docs/browserstack-mcp-server) | Remote real-device and browser testing | Hosted service / MCP | Real-device sessions require an eligible paid product license; optional, not a baseline dependency |
| [Cline MCP Marketplace](https://cline.bot/mcp-marketplace) | Browse and install MCP servers in Cline | Host-native marketplace | Marketplace listing is discovery, not a guarantee of safety |

## Claude Code native extensions

Claude Code supports several distinct extension points:

- Skills: reusable instructions and task workflows.
- Subagents: isolated specialist agent loops.
- Hooks: lifecycle-triggered automation.
- MCP: external tools and data sources.
- Plugins and marketplaces: package and distribute combinations of extensions.
- Commands: user-invocable shortcuts, with current guidance increasingly represented through skills.

See the [official extension overview](https://code.claude.com/docs/en/features-overview), [hooks reference](https://code.claude.com/docs/en/hooks), and [plugin overview](https://claude.com/resources/articles/claude-code-plugins).

Do not copy Claude-specific plugin manifests into Cline or Gemini CLI. Build adapters that preserve each host's native layout.

## Mobile and browser testing

1. Use Playwright for repeatable browser tests and responsive viewport checks.
2. Use browser developer tools for console, network, accessibility, and performance evidence.
3. Where possible, connect a physical Android phone to desktop Chrome for real-device inspection.
4. Use remote real-device services only when required and when the account/license permits it.
5. Clearly distinguish viewport emulation from actual physical-device testing.

For a low-memory Windows computer, avoid running multiple browser automation sessions or Android emulators concurrently.

## Evaluation status

This catalog records discovery and selected root-license checks. It does not mean every listed tool has been installed, every integration is compatible with every host, every server is secure or maintained, every skill is original to its aggregator, any external service is free, or any catalog entry is approved for redistribution.

Before adoption, follow [UPSTREAM-ADOPTION.md](UPSTREAM-ADOPTION.md).
