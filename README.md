# Keefe Agent Toolkit

**A source-attributed, cross-agent toolkit for reliable software work.**

Keefe Agent Toolkit brings together original, reusable agent skills, workflow playbooks, role prompts, and carefully documented integrations for Claude Code, Cline, Gemini CLI, and other compatible agents.

> **This is a curated toolkit, not a repackaging of other people's repositories.** First-party skills and workflows are maintained here. Third-party projects are linked to their maintainers; no upstream skill pack or MCP server source is copied into this release.

## What it contains

| Area | Purpose |
|---|---|
| skills/ | Original, task-focused Agent Skills using SKILL.md |
| agents/ | Portable role definitions for planning, research, implementation, review, and QA |
| workflows/ | Human-approved procedures from research through release |
| mcp/ | Credential-free MCP configuration examples |
| docs/ | Setup, compatibility, security, mobile QA, ecosystem catalog, and adoption policy |
| tests/ | Lightweight checks for skill metadata and repository hygiene |
| SOURCES.md | Source and license register, including how upstream work influenced this toolkit |

## Skills

The current library includes repository reconnaissance, evidence-first research, planning, implementation and tests, code review, security review, responsive/mobile QA, multi-agent orchestration, accessibility audits, performance audits, dependency and supply-chain review, API integration review, debugging/root-cause analysis, data-quality analysis, and threat modeling.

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

Add specialist skills such as performance-audit, dependency-supply-chain-review, api-integration-review, data-quality-analysis, or threat-modeling only when needed.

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

No credentials are included. No integration is automatically installed by this repository.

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
