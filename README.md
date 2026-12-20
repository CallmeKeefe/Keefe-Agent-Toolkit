# Keefe Agent Toolkit

**A source-attributed, cross-agent toolkit for reliable software work.**

Keefe Agent Toolkit brings together original, reusable agent skills, workflow playbooks, role prompts, and carefully documented integrations for Claude Code, Cline, Gemini CLI, and other compatible agents.

> **This is a curated toolkit, not a repackaging of other people's repositories.** First-party skills and workflows are maintained here. Third-party projects are linked to their maintainers; no upstream skill pack or MCP server source is copied into this release.

## What it contains

| Area | Purpose |
|---|---|
| skills/ | Original, task-focused Agent Skills using SKILL.md |
| agents/ | Portable specialist role definitions for planning, research, architecture, implementation, review, QA, and release |
| workflows/ | Human-approved procedures from discovery through release |
| mcp/ | Credential-free MCP configuration examples |
| docs/ | Setup, compatibility, security, mobile QA, ecosystem catalog, and adoption policy |
| tests/ | Lightweight checks for skill metadata and repository hygiene |
| SOURCES.md | Source and license register, including how upstream work influenced this toolkit |

## Skills

The library currently contains 23 original skills covering:

- **Planning:** product discovery, repository reconnaissance, evidence-first research, plan-before-build, architecture decision records.
- **Engineering:** implementation and tests, debugging/root-cause analysis, test-strategy design, database design review, API integration review.
- **Quality:** code review, frontend design review, responsive/mobile QA, accessibility audit, performance audit, documentation quality.
- **Security and reliability:** security review, threat modeling, dependency/supply-chain review, release engineering.
- **AI and data:** AI-system evaluation, data-quality analysis, multi-agent orchestration.

Start with only the skills relevant to the task. Loading every skill into every session adds noise and context cost.

## Design principles

1. **Evidence before confidence.** Separate verified facts, assumptions, hypotheses, and recommendations.
2. **Human approval at consequential boundaries.** Do not deploy, delete, publish, change permissions, or modify external systems without explicit approval.
3. **Inspect before editing.** Establish repository state, branch, tests, and project conventions before making changes.
4. **Small, composable skills.** Load only the procedure relevant to the current task.
5. **Cross-agent where possible, native where necessary.** Agent Skills are portable; plugins, MCP configuration, subagents, and hooks remain host-specific.
6. **No fabricated verification.** Report exactly which commands ran, their results, and what was not tested.
7. **Least privilege and privacy.** No secrets in source control; use read-only access unless write access is necessary.
8. **Resource-aware execution.** Prefer one browser session and a small number of concurrent agents on modest hardware.

## Quick start

### 1. Choose skills

A practical starting set:

- evidence-first-research
- repo-reconnaissance
- plan-before-build
- implementation-and-tests
- code-review
- security-review
- accessibility-audit
- responsive-mobile-qa

Add specialist skills only when the task needs them.

### 2. Install for your agent

See docs/SETUP-WINDOWS.md. The canonical source is skills/. Copy or link selected skill folders into the agent's supported skills directory. Do not assume one plugin or MCP config works in every host.

### 3. Configure integrations separately

- Browser automation: docs/MOBILE-QA.md and docs/MCP-CATALOG.md.
- GitHub and source control: docs/MCP-CATALOG.md.
- Claude Code and other host extensions: docs/PLUGIN-CATALOG.md.
- Broader skill, MCP, plugin, and service discovery: docs/ECOSYSTEM-CATALOG.md.
- Integration selection and risk: docs/INTEGRATION-DECISION-MATRIX.md.
- Third-party copying, attribution, and licensing: docs/UPSTREAM-ADOPTION.md.
- Hardware-aware installation choices: docs/RESOURCE-PROFILES.md.

Credential-free examples currently include Playwright, GitHub, Chrome DevTools, and Linear. Remote services may require account authorization and host support. No credentials are included and no integration is automatically installed.

## Repository status

This is an evolving toolkit. Skills and role prompts authored here are first-party material. External integrations are documented candidates, not claims of successful installation or end-to-end testing.

See:
- SOURCES.md for upstream attribution and license checks.
- THIRD_PARTY_NOTICES.md for redistribution status.
- SECURITY.md for security reporting and operating boundaries.
- docs/COMPATIBILITY.md for host support distinctions.
- docs/ECOSYSTEM-CATALOG.md for the discovery shortlist.
- docs/INTEGRATION-DECISION-MATRIX.md for selection guidance.
- docs/UPSTREAM-ADOPTION.md for the file-level adoption process.

## License

Original content in this repository is released under the MIT License. Third-party projects retain their own names, copyrights, licenses, and terms. See SOURCES.md and THIRD_PARTY_NOTICES.md.

## Important limitations

- Agent instructions improve process; they cannot guarantee correctness or eliminate hallucinations.
- A skill cannot grant tools, permissions, or API access that the host does not provide.
- Viewport emulation is not equivalent to testing on a physical phone.
- Plugin availability, installation commands, and host compatibility can change. Re-check upstream documentation before installing.
