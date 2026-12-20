# Keefe Agent Toolkit

**A source-attributed, cross-agent toolkit for reliable software work.**

Keefe Agent Toolkit brings together original, reusable agent skills, workflow playbooks, role prompts, and carefully documented integrations for Claude Code, Cline, Codex, Gemini CLI/Antigravity, GitHub Copilot, and other compatible agents.

> This is a curated toolkit, not a repackaging of other people's repositories. First-party skills and workflows are maintained here. Third-party projects are linked to their maintainers; upstream skill packs and MCP server source are not copied into this release.

## What it contains

| Area | Purpose |
|---|---|
| skills/ | 50 original, task-focused Agent Skills using SKILL.md |
| agents/ | Portable specialist role definitions for planning, research, architecture, implementation, review, QA, and release |
| workflows/ | Ordered procedures from discovery through release |
| mcp/ | Credential-free MCP configuration examples |
| docs/ | Setup, model routing, memory, search, security, mobile QA, evaluation, and contributor guides |
| tests/ | Skill metadata validation, static security hygiene checks, and scanner tests |
| evals/ | Reusable skill evaluation template |
| third-party/ | Canonical links and provenance notes for independent integrations |
| SOURCES.md | Source and license register |

## Skills

The 50-skill library covers planning and research, engineering, code and UI quality, application and AI security, privacy, data evaluation, browser QA, agent operations, observability, and open-source maintenance. See skills/README.md for the complete index.

Load only relevant skills. Loading every skill into every session adds noise and context cost.

## Start here

1. Clone the repository:
   ~~~powershell
   git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
   cd Keefe-Agent-Toolkit
   ~~~
2. Follow docs/SETUP-AND-USAGE.md for installation and usage.
3. Run validation and static checks:
   ~~~powershell
   python tests/validate_skills.py
   python tests/scan_skills.py --all
   python -m unittest discover -s tests -p "test_*.py"
   ~~~
4. Read docs/SECURITY-REVIEW-PIPELINE.md before installing third-party skills or plugins.
5. See docs/APPSEC-SKILLS-GUIDE.md for the application-security skill map and SECURITY.md for private vulnerability reporting.
6. Dependency vulnerability scanning runs in CI through OSV-Scanner against the pinned 77-package Python scanner environment and fails on known findings; Dependabot checks supported GitHub Actions and Python dependency updates. The PR validation scan found no issues in that pinned set.

## Skill trust pipeline

Every skill change is checked through metadata validation, repository-specific static hygiene checks, and NVIDIA SkillSpector in static-only mode in CI. Human review and task evaluation remain required. Reports are retained as workflow artifacts.

This is not antivirus and does not prove a skill is safe or factually correct. See docs/SECURITY-REVIEW-PIPELINE.md and docs/SKILL-EVALUATION.md.

## Model, context, and search

- docs/MODEL-ROUTING-CONTEXT-MEMORY.md
- docs/TOOL-ACCESS-AND-SECURITY.md
- docs/TOKEN-EFFICIENCY-TOOLS.md
- docs/SEARCH-AND-RETRIEVAL.md

Model aliases must map to real provider IDs in local settings. Verify current pricing, context limits, tool support, privacy, and availability. A skill cannot grant tools or model access that the host does not provide.

## Security and review records

- docs/APPSEC-SKILLS-GUIDE.md
- docs/SECURITY-REVIEW-PIPELINE.md
- docs/SKILL-REVIEW-REGISTER.md
- docs/SKILL-EVALUATION.md
- docs/UPSTREAM-REVERSE-ENGINEERING.md

## Contributors

Read CONTRIBUTING.md and docs/CONTRIBUTOR-ONBOARDING.md. New skills need a focused purpose, provenance, permission declaration, security review, and evaluation cases. See the pull request template and skill proposal issue form.

## Integrations and governance

- docs/MCP-CATALOG.md
- docs/PLUGIN-CATALOG.md
- docs/ECOSYSTEM-CATALOG.md
- docs/INTEGRATION-DECISION-MATRIX.md
- docs/UPSTREAM-ADOPTION.md
- docs/RESOURCE-PROFILES.md

Credential-free examples do not imply that services are installed or authenticated. External services may require accounts, authorization, and separate terms.

## License

Original content is released under MIT. Third-party projects retain their own licenses, copyrights, trademarks, and terms.
