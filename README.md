# Keefe Agent Toolkit

**A source-attributed, cross-agent toolkit for reliable software work.**

Keefe Agent Toolkit brings together original, reusable agent skills, workflow playbooks, role prompts, and carefully documented integrations for Claude Code, Cline, Gemini CLI, and other compatible agents.

> **This is a curated toolkit, not a repackaging of other people's repositories.** The initial release contains original procedures and configuration examples. Third-party projects are linked in the source registry and installed from their maintainers' official sources. No third-party skill repositories are copied into this release.

## What it contains

| Area | Purpose |
|---|---|
| skills/ | Original, task-focused Agent Skills using SKILL.md |
| agents/ | Portable role definitions for planner, researcher, implementer, reviewer, and QA |
| workflows/ | Human-approved procedures from research through release |
| mcp/ | Safe, credential-free MCP configuration examples |
| docs/ | Setup, compatibility, security, mobile QA, architecture, ecosystem discovery, and adoption policy |
| tests/ | Lightweight checks for skill metadata and repository hygiene |
| SOURCES.md | Source and license register, including how upstream work influenced this toolkit |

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

Start with a few relevant skills rather than enabling everything:

- evidence-first-research
- repo-reconnaissance
- plan-before-build
- implementation-and-tests
- code-review
- responsive-mobile-qa
- security-review
- multi-agent-orchestration

### 2. Install for your agent

See docs/SETUP-WINDOWS.md. The canonical source is skills/. Copy or link selected skill folders into the agent's supported skills directory. Do not assume one plugin or MCP config works in every host.

### 3. Configure integrations separately

- Playwright: see docs/MOBILE-QA.md and mcp/.
- GitHub: see docs/MCP-CATALOG.md.
- Claude plugins: see docs/PLUGIN-CATALOG.md.
- Broader skill, MCP, plugin, and service discovery: see docs/ECOSYSTEM-CATALOG.md.
- Third-party copying, attribution, and licensing: see docs/UPSTREAM-ADOPTION.md.
- Hardware-aware installation choices: see docs/RESOURCE-PROFILES.md.

No credentials are included. No integration is automatically installed by this repository.

## Repository status

This is the **initial foundation release plus an ecosystem research catalog**. Skills and role prompts are original first-party material. External integrations are documented recommendations, not claims of successful installation or end-to-end testing.

See:
- SOURCES.md for upstream attribution and license checks.
- THIRD_PARTY_NOTICES.md for redistribution status.
- SECURITY.md for security reporting and operating boundaries.
- docs/COMPATIBILITY.md for host support distinctions.
- docs/ECOSYSTEM-CATALOG.md for the current discovery shortlist.
- docs/UPSTREAM-ADOPTION.md for the file-level adoption process.

## License

Original content in this repository is released under the MIT License. Third-party projects retain their own names, copyrights, licenses, and terms. See SOURCES.md and THIRD_PARTY_NOTICES.md.

## Important limitations

- Agent instructions improve process; they cannot guarantee correctness or eliminate hallucinations.
- A skill cannot grant tools, permissions, or API access that the host does not provide.
- Viewport emulation is not equivalent to testing on a physical phone.
- Plugin availability, installation commands, and host compatibility can change. Re-check upstream documentation before installing.
