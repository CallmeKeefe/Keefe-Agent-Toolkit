# Sources, Attribution, and License Register

Last reviewed: **2026-12-20**. License checks below were made against the linked upstream `LICENSE` files through the GitHub repository integration. Re-check before copying or redistributing upstream files.

## How this toolkit uses sources

The initial release does **not** copy upstream skill folders, scripts, plugin manifests, MCP server code, or documentation passages. It contains original procedures informed by public standards and upstream project documentation. Links below identify the source of the relevant ideas and installation guidance.

A link or attribution is not a claim of endorsement. Upstream projects remain independent.

| Source | Upstream license checked | Use in this toolkit | Redistribution in this release |
|---|---|---|---|
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Apache-2.0 shown by repository | `SKILL.md` format and progressive-disclosure model | No upstream files copied |
| [Matt Pocock — Skills for Real Engineers](https://github.com/mattpocock/skills) | MIT; `LICENSE` checked | Planning, clarification, engineering workflow inspiration; install instructions linked upstream | No upstream files copied |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT; `LICENSE` checked | Brainstorm → spec → plan → implementation → review discipline; plugin is installed from upstream | No upstream files copied |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Apache-2.0; `LICENSE` checked | Browser automation and MCP configuration reference | No upstream files copied |
| [Microsoft Playwright CLI](https://github.com/microsoft/playwright-cli) | Apache-2.0 shown in upstream package metadata and license page | CLI-first browser testing option; upstream notes CLI+skills can be more token-efficient for coding agents | No upstream files copied |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | MIT; `LICENSE` checked | GitHub API integration reference; credential and permission guidance | No upstream files copied |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT; `LICENSE` checked | Design-system and UI quality inspiration; install/review upstream rather than copying | No upstream files copied |
| [Gemini CLI Agent Skills docs](https://geminicli.com/docs/cli/skills/) | Documentation source | Gemini CLI skill discovery, paths, and management | Linked only |
| [Cline Skills docs](https://docs.cline.bot/customization/skills) | Documentation source | Cline skill behavior and Skills UI guidance | Linked only |
| [Claude Marketplace](https://claude.com/marketplace/plugins) | Marketplace listing; each plugin has separate terms | Discover official/verified Claude plugins | Linked only |

## Corrections to earlier research notes

- The very large star count previously attributed to Matt Pocock's skills was not verified for that repository. Do not use that figure in marketing copy.
- Anthropic Marketplace verification means a plugin is listed as verified by Anthropic; it does not mean every version, dependency, permission, or workflow is risk-free.
- A repository being MIT- or Apache-2.0-licensed does not automatically mean every dependency, asset, model, or linked service has the same license.
- MCP servers, agent skills, and plugins are different integration types. They are not interchangeable and do not share one universal installation manifest.

## Adding third-party material later

Before adding any upstream file:

1. Identify the exact repository, commit/tag, path, author, and copyright notice.
2. Read the license at that exact revision. If missing, ambiguous, or custom, do not copy.
3. Check for nested licenses, model/data licenses, fonts, images, and vendored dependencies.
4. Preserve required copyright, license, NOTICE, and modification notices.
5. Record the source and exact commit in this file and in `THIRD_PARTY_NOTICES.md`.
6. Keep third-party files in a clearly separated directory; do not rewrite their history as first-party work.
7. If compatibility is unclear, link to the upstream project instead of redistributing it.

This register is informational and is not legal advice.
