# Sources, Attribution, and License Register

Last reviewed: **2026-12-20**. The license revision SHAs below identify the exact root LICENSE blobs inspected through the GitHub repository integration. They are not immutable release pins for the whole project. Re-check the exact file, commit, nested licenses, and dependencies before redistributing any upstream material.

## How this toolkit uses sources

The current release does **not** copy upstream skill folders, scripts, plugin manifests, MCP server code, or documentation passages. It contains original procedures informed by public standards and upstream project documentation. Links below identify discovery sources, standards, and installation guidance.

A link or attribution is not a claim of endorsement. Upstream projects remain independent.

| Source | License evidence checked | Use in this toolkit | Redistribution in this release |
|---|---|---|---|
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Apache-2.0 shown by repository | SKILL.md format and progressive-disclosure model | No upstream files copied |
| [Matt Pocock — Skills](https://github.com/mattpocock/skills) | MIT; root LICENSE blob SHA f1dd2c09108dde1a5f56097cee8461b3ea834499 | Engineering workflow inspiration; upstream install linked | No upstream files copied |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT; root LICENSE blob SHA abf0390320aa14406af7a520b9b0739fdda9bf08 | Brainstorm → spec → plan → implementation → review discipline | No upstream files copied |
| [Addy Osmani Agent Skills](https://github.com/addyosmani/agent-skills) | MIT; root LICENSE blob SHA d67778ada6b9cda6227e9130da182c13e73c8b2e | Engineering lifecycle, testing, security, performance and accessibility evaluation | No upstream files copied |
| [VoltAgent Claude Code Skills](https://github.com/VoltAgent/claude-code-skills) | MIT; root LICENSE blob SHA a0d0a9bbe350d5c6f22a61ca408364e1c36c964d | Discovery index for vendor and community skills | No upstream files copied; individual skill provenance still requires review |
| [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) | MIT; root LICENSE blob SHA 7f5a6e30ea24860b1528cfb7a54cf777650fd46a | MCP server discovery index | No upstream files copied; listed servers have separate licenses and terms |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Apache-2.0; root LICENSE blob SHA cefe596afef12e19a8e5e923f1a04c7da3188760 | Browser automation and MCP configuration reference | No upstream files copied |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | MIT; root LICENSE blob SHA 9a9cc50d37ea399f7ccc2f14b6c6d4cc4de02efc | GitHub API integration reference and permission guidance | No upstream files copied |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT; root LICENSE blob SHA 1e71cbf26660f31903807d099fe902c098fc7e4c | Design-system and UI quality inspiration | No upstream files copied |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | Mixed licensing transition; inspect exact files and revision | Protocol reference and implementation examples | No upstream files copied |
| [Anthropic Skills](https://github.com/anthropics/skills) | Root LICENSE path returned 404 in earlier check | Reference examples and document workflows | No upstream files copied; individual rights must be established before redistribution |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Apache-2.0 shown by repository | Browser debugging, performance, and automation discovery | Linked only; no upstream files copied |
| [AWS Agent Toolkit](https://github.com/awslabs/agent-toolkit) | Not checked for redistribution | AWS agent workflow discovery | Linked only; no upstream files copied |
| [Azure MCP Server](https://github.com/mcp/com.microsoft/azure) | Registry listing; no code license review | Azure integration discovery | Linked only; no upstream files copied |
| [Official MCP Registry](https://modelcontextprotocol.io/registry/about) | Registry metadata service; not a code license review | Discover published MCP server metadata | Linked only |
| [Claude Code documentation](https://code.claude.com/docs/en/features-overview) | Documentation source | Native extension model: skills, subagents, hooks, MCP and plugins | Linked only |
| [Playwright MCP documentation](https://playwright.dev/docs/getting-started-mcp) | Documentation source | Browser automation and host configuration distinctions | Linked only |
| [Playwright CLI documentation](https://playwright.dev/docs/getting-started-cli) | Documentation source | Coding-agent browser automation workflow | Linked only |
| [Chrome DevTools MCP documentation](https://developer.chrome.com/docs/devtools/agents) | Documentation source | Browser diagnostics and agent workflows | Linked only |
| [Slack MCP documentation](https://docs.slack.dev/ai/slack-mcp-server/) | Documentation source; Slack terms apply | Slack workspace integration discovery | Linked only |
| [Linear MCP documentation](https://linear.app/docs/mcp) | Documentation source; Linear terms apply | Issue tracking integration discovery | Linked only |
| [Sentry Toolkit](https://github.com/getsentry/toolkit) | Not checked for redistribution | Observability integration discovery | Linked only |
| [Microsoft MarkItDown](https://github.com/microsoft/markitdown) | Not checked for redistribution | Document conversion and MCP discovery | Linked only |
| [Atlassian Rovo MCP](https://www.atlassian.com/platform/remote-mcp-server) | Service terms apply; no source copied | Jira/Confluence integration discovery | Linked only |
| [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) | Documentation source | MCP discovery and local server management | Linked only |
| [Cline MCP Marketplace](https://cline.bot/mcp-marketplace) | Marketplace listing; each server has separate terms | Cline-native MCP discovery and installation | Linked only |
| [BrowserStack MCP documentation](https://www.browserstack.com/docs/browserstack-mcp-server/tools/mobile-browser-control) | Service documentation; service terms apply | Optional real-device testing reference | Linked only |
| [Gemini CLI Agent Skills docs](https://geminicli.com/docs/cli/skills/) | Documentation source | Gemini CLI skill discovery, paths, and management | Linked only |
| [Cline Skills docs](https://docs.cline.bot/customization/skills) | Documentation source | Cline skill behavior and management | Linked only |
| [Codex plugins documentation](https://developers.openai.com/codex/plugins/) | Documentation source | Codex-native plugin discovery | Linked only |

## Corrections and cautions

- Do not use unverified star counts or popularity claims in marketing copy.
- A verified marketplace listing is not a guarantee that every version, dependency, permission, or workflow is risk-free.
- A repository being MIT- or Apache-2.0-licensed does not automatically mean every dependency, asset, model, or linked service has the same license.
- Aggregators may contain vendor-authored or community-authored files with separate terms. Review each candidate skill.
- MCP servers, agent skills, plugins, and developer tools are different integration types. They are not interchangeable and do not share one universal installation manifest.
- A directory listing or official registry entry is not a security certification.
- No upstream source code, skill directory, plugin, or MCP server implementation is redistributed by this release.

## Adding third-party material later

Follow docs/UPSTREAM-ADOPTION.md. In brief:

1. Identify the exact repository, immutable revision, path, author, and copyright notice.
2. Read the license at that exact revision. If missing, ambiguous, or custom, do not copy.
3. Check nested licenses, model/data terms, fonts, images, and vendored dependencies.
4. Preserve required copyright, license, NOTICE, and modification notices.
5. Record the source and exact revision in this file and THIRD_PARTY_NOTICES.md.
6. Keep third-party files in a clearly separated directory; do not rewrite upstream history as first-party work.
7. If compatibility is unclear, link to the upstream project instead of redistributing it.

This register is informational and is not legal advice.


## Additional security and skill-format references

| Source | License evidence checked | Use in this toolkit | Redistribution |
|---|---|---|---|
| [NVIDIA SkillSpector](https://github.com/NVIDIA/skillspector) | Apache-2.0 shown by upstream repository; PyPI package pinned to 2.13.9 in CI | Static skill security scanning in CI; no LLM semantic mode by default | External CI dependency only; no source files copied |
| [NVIDIA skill scanning guide](https://docs.nvidia.com/skills/scanning-agent-skills/) | Documentation link; no passages copied | Scanner scope, static/semantic distinction, and triage guidance | Linked only |
| [NVIDIA agent-skill trust pipeline](https://docs.nvidia.com/skills/agent-skill-trust-pipeline) | Documentation link; no passages copied | Separation of security scan, evaluation, skill cards, and artifact integrity | Linked only |
| [Microsoft Agent Skills specification](https://github.com/microsoft/skills) | Documentation/reference link; no files copied | Metadata, discovery, progressive disclosure, and script-safety guidance | Linked only |
| [GitHub Copilot Agent Skills documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Documentation link; no passages copied | GitHub Copilot skill paths and host-specific discovery notes | Linked only |

SkillSpector is a third-party CI dependency. Its package and transitive dependencies are installed by the workflow; review the upstream license, release notes, and dependency changes before updating the pin. Static-only mode is used in CI to avoid sending skill contents to an LLM provider.
