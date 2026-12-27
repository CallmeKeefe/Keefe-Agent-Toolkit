# Plugin and Host Extension Catalog

Plugins are host-specific packages. A Claude Code plugin does not automatically install in Cline or another agent host. The links below are upstream entry points, not bundled copies.

## Candidate integrations

| Project / plugin | Purpose | Source | Status |
|---|---|---|---|
| Superpowers | Structured brainstorming, planning, TDD, debugging, review | https://github.com/obra/superpowers | Candidate; upstream install preferred |
| Matt Pocock Skills | Engineering and productivity skill collection | https://github.com/mattpocock/skills | Candidate; upstream install preferred |
| Chrome DevTools MCP plugin | Browser debugging, performance, and companion skills | https://github.com/ChromeDevTools/chrome-devtools-mcp | Candidate; supports host-specific plugin installation |
| Figma | Design context and design-to-code workflows | https://claude.com/marketplace/plugins | Use only when real Figma assets exist |
| Vercel | Hosting and deployment context | https://claude.com/marketplace/plugins | Use only for Vercel projects |
| Cloudflare | Cloudflare product and infrastructure workflows | https://claude.com/marketplace/plugins | Use only for Cloudflare projects |
| Supabase | Database and backend management | https://claude.com/marketplace/plugins | Use only for Supabase projects |
| Atlassian | Jira/Confluence workflows | https://claude.com/marketplace/plugins | Use only when the account uses Atlassian |
| Cline MCP Marketplace | Discover host-compatible MCP servers | https://cline.bot/mcp-marketplace | Marketplace is discovery, not a safety guarantee |
| Gemini CLI extensions | Host-native extension system | https://geminicli.com/docs/extensions/ | Legacy/transition; official site announces replacement by Antigravity |
| Codex plugins | Host-native plugin system | https://developers.openai.com/plugins/ | Official plugin format supports skills and optional MCP configuration |

Some marketplace entries may carry a publisher verification label. That is not a blanket security guarantee.

## First-party: Keefe Orchestrator

This toolkit now includes experimental host-native packages (no external dependencies or bundled executables):

- **Claude Code:** `extensions/claude-code/keefe-orchestrator` — plugin manifest, `/keefe-orchestrator:orchestrate` skill, and six specialist subagents. Local test: `claude --plugin-dir .\\extensions\\claude-code\\keefe-orchestrator`.
- **Gemini CLI:** `extensions/gemini-cli/keefe-orchestrator` — extension manifest, `/keefe:orchestrate` command, skill, and six specialist subagents. Local link: `gemini extensions link .\\extensions\\gemini-cli\\keefe-orchestrator`.

Both packages are experimental until tested against current installed host versions. The Gemini package targets the legacy Gemini CLI extension format only and is not an Antigravity package. They do not install provider CLIs, configure credentials, bypass quotas, or automatically merge. See [Multi-Agent Orchestration](MULTI-AGENT-ORCHESTRATION.md).

## Verified upstream references

### Superpowers — Claude Code

Upstream README documents:

```text
/plugin install superpowers@claude-plugins-official
```

It also documents a Gemini CLI extension path. Treat Gemini CLI installation as legacy/transition and verify the current Antigravity migration path before relying on it.

### Matt Pocock Skills — Claude Code

Upstream README documents:

```powershell
claude plugin install mattpocock-skills@claude-plugins-official
```

The upstream README also documents other client installation paths. Verify current support before use.

### Chrome DevTools MCP plugin

The upstream project documents host-specific plugin installation. For Claude Code, its README describes adding the ChromeDevTools marketplace and installing the plugin. Codex and Gemini CLI installation instructions are also documented upstream. See https://github.com/ChromeDevTools/chrome-devtools-mcp

The plugin bundles browser tooling and companion skills. It can inspect and control browser pages; do not use it with private accounts or sensitive browser sessions unless the access is intentional and approved.

### Codex plugins

OpenAI documents a portable plugin package with a root plugin manifest, optional skills, and optional MCP configuration. Codex CLI supports marketplace management commands such as:

```text
codex plugin marketplace add owner/repo
```

See https://developers.openai.com/plugins/ for the current package structure and installation guidance. This toolkit has not yet been packaged or tested as a Codex plugin.

## Host distinction

- Claude Code plugins use Claude Code marketplaces and plugin commands.
- Cline has its own extension, skill, and MCP configuration surfaces.
- Codex supports a portable plugin format and Agent Skills.
- Gemini CLI documentation remains available, but the product is in a transition to Antigravity.
- OpenCode, Cursor, and VS Code integrations each have host-specific configuration and capabilities.

Do not copy a plugin manifest from one host into another and claim compatibility. Prefer portable Agent Skills for instructions and separate host adapters for native features.

## Selection policy

Do not install every candidate. Add a plugin only when:
- a current project needs its capability;
- the publisher and permissions have been reviewed;
- the license and terms are understood;
- it works with the current host/version;
- it does not duplicate an existing tool without a clear benefit.

No plugin is automatically installed by this toolkit.


## Extension architecture update

The current Claude Code documentation distinguishes persistent project context, skills, subagents, hooks, MCP connections, and plugins. Plugins package host-native components; MCP provides external tools/data; skills provide instructions and workflows. These are complementary layers, not interchangeable formats. See the [official extension overview](https://code.claude.com/docs/en/features-overview) and [plugin creation guide](https://code.claude.com/docs/en/plugins/create) for current manifests and lifecycle details.

This toolkit keeps portable skills, role prompts, workflows, and prompt templates separate from host-native packages. Experimental Claude Code and Gemini CLI orchestrator packages are now included, but neither has completed an end-to-end install/update/uninstall smoke test on a target host. Codex is not yet packaged. A native package must pass the target host's manifest validation, lifecycle tests, and permissions review before it is labeled supported.


## Browser and design verification stack

For coding-agent workflows, compare the following rather than installing overlapping tools indiscriminately:

- **Playwright CLI + skills:** https://playwright.dev/docs/getting-started-cli — official docs describe it as a token-efficient browser automation interface for coding agents. Install the CLI, then use its skill installer only after reviewing the current help and target scope.
- **Playwright MCP:** https://playwright.dev/docs/getting-started-mcp — useful for stateful exploratory browser loops; optional network/storage/devtools/testing capabilities should be enabled only when needed.
- **Chrome DevTools MCP/plugin:** https://github.com/ChromeDevTools/chrome-devtools-mcp — useful for computed CSS, console, network, screenshots, and performance traces. It can expose the connected browser's page data; use an isolated profile.
- **Figma:** use the existing Figma connector/plugin only when the user has a real file or design system to inspect. Read the mandatory Figma-use skill before any Figma file operation.
- **Vercel MCP:** https://vercel.com/docs/agent-resources/vercel-mcp — hosted deployment and runtime inspection; it does not provide local filesystem or localhost access.

Recommended default for coding agents: Playwright CLI for routine repeatable browser tasks, Chrome DevTools MCP for deeper browser diagnostics, and Vercel MCP for authorized hosted deployment inspection. Do not configure two browser-control servers against the same persistent profile concurrently.


## CLI-Anything and CLI-Hub

[HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) provides two related but distinct capabilities:

- **CLI-Hub** discovers, inspects, and manages existing agent-native CLI packages and capability sets.
- **CLI-Anything plugin / harness methodology** helps build, refine, test, validate, document, and package a CLI harness for an application.
- **Generated harness CLIs** are individual tools with their own licenses, dependencies, permissions, and compatibility constraints.

Use the first-party [CLI-Anything Agent-Native skill](../skills/cli-anything-agent-native/SKILL.md) and [integration workflow](../workflows/cli-anything-integration.md). The skill is a guide; it does not install CLI-Hub or any upstream plugin.

Upstream documents CLI-Hub installation with `pip install cli-anything-hub` and discovery/capability commands such as `cli-hub list`, `search`, `info`, `matrix list`, `can`, `matrix preflight`, and `matrix doctor`. Confirm exact options with the installed version's `--help` and current upstream documentation before execution.

Do not assume the plugin's placeholder marketplace command is universally valid. Inspect the current plugin manifest, release, license, and host-specific installation instructions. Prefer linking to upstream; do not copy upstream code or skill text without a separate provenance and license review. Install only the required capability after approval and preflight.
