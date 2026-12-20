# Keefe Agent Toolkit

**A source-attributed, cross-agent toolkit for reliable software work.**

Keefe Agent Toolkit brings together original, reusable agent skills, workflow playbooks, role prompts, and carefully documented integrations for Claude Code, Cline, Codex, Gemini CLI/Antigravity, and other compatible agents.

> **This is a curated toolkit, not a repackaging of other people's repositories.** First-party skills and workflows are maintained here. Third-party projects are linked to their maintainers; upstream skill packs and MCP server source are not copied into this release.

## What it contains

| Area | Purpose |
|---|---|
| skills/ | 29 original, task-focused Agent Skills using SKILL.md |
| agents/ | Portable specialist role definitions for planning, research, architecture, implementation, review, QA, and release |
| workflows/ | Human-approved procedures from discovery through release |
| mcp/ | Credential-free MCP configuration examples |
| docs/ | Setup, model routing, context/memory, search, security, mobile QA, ecosystem catalog, and adoption policy |
| third-party/ | Canonical links and provenance notes for independently maintained integrations |
| tests/ | Lightweight checks for skill metadata and repository hygiene |
| SOURCES.md | Source and license register |

## Skills

The library contains 29 first-party skills across:
- **Planning:** product discovery, repository reconnaissance, evidence-first research, plan-before-build, architecture decision records.
- **Engineering:** implementation and tests, debugging, test strategy, database design, API integration, release engineering.
- **Quality:** code review, frontend design, responsive/mobile QA, accessibility, performance, documentation quality.
- **Security and reliability:** security review, threat modeling, dependency/supply-chain review.
- **AI and data:** AI-system evaluation, data-quality analysis, multi-agent orchestration.
- **Agent operations:** model routing, context and long-term memory, tool discovery and permissions, research/source verification, token-budget auditing, search strategy.

Load only relevant skills. Loading every skill into every session adds noise and context cost.

## Start here

1. Clone the repository:
   ```powershell
   git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
   cd Keefe-Agent-Toolkit
   ```
2. Follow [docs/SETUP-AND-USAGE.md](docs/SETUP-AND-USAGE.md) for step-by-step installation and usage.
3. Validate metadata:
   ```powershell
   python tests/validate_skills.py
   ```
4. Choose a small set of skills for the task. Do not install every integration.

## Model and context intelligence

- [Model routing, context, and long-term memory](docs/MODEL-ROUTING-CONTEXT-MEMORY.md)
- [Tool access and security model](docs/TOOL-ACCESS-AND-SECURITY.md)
- [Token-efficiency integrations: Ponytail and Caveman](docs/TOKEN-EFFICIENCY-TOOLS.md)
- [Search and retrieval tools](docs/SEARCH-AND-RETRIEVAL.md)

Model aliases such as fast, balanced, reasoning, and long-context must map to real provider model IDs in local settings. Verify current pricing, context limits, tool support, privacy, and availability. A skill cannot grant tools or model access that the host does not provide.

## Integrations and governance

- Browser automation: docs/MOBILE-QA.md and docs/MCP-CATALOG.md.
- GitHub and source control: docs/MCP-CATALOG.md.
- Host extensions: docs/PLUGIN-CATALOG.md.
- Ecosystem discovery: docs/ECOSYSTEM-CATALOG.md.
- Integration selection: docs/INTEGRATION-DECISION-MATRIX.md.
- Third-party adoption and licensing: docs/UPSTREAM-ADOPTION.md and SOURCES.md.
- Hardware-aware choices: docs/RESOURCE-PROFILES.md.

Credential-free examples do not imply that services are installed or authenticated. External services may require accounts, authorization, and separate terms.

## Design principles

1. Evidence before confidence.
2. Human approval at consequential boundaries.
3. Inspect repository state before editing.
4. Small, composable, on-demand skills.
5. Least privilege and privacy.
6. No fabricated verification.
7. Resource-aware execution.
8. Measure token savings; never claim unmeasured benchmarks.

## Status and limitations

This is an evolving toolkit. External integrations are documented candidates, not claims of successful installation or end-to-end testing. A skill cannot guarantee correctness or grant permissions. Viewport emulation is not physical-device testing. Re-check upstream documentation before installing.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [third-party/README.md](third-party/README.md).

## License

Original content is released under MIT. Third-party projects retain their own licenses, copyrights, trademarks, and terms.
