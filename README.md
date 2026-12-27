# Keefe Agent Toolkit

**A practical, security-conscious operating system for AI-assisted software work.**

Keefe Agent Toolkit helps developers turn unclear requests into well-scoped work, research before implementation, design usable interfaces, build reliable frontend and backend systems, connect external tools, test changes, and review the result before release.

It is a curated, source-attributed toolkit for **Claude Code, Codex, Cline, OpenCode, Cursor, Gemini CLI / Antigravity, GitHub Copilot**, and other compatible agent environments. Host support varies: portable guidance is separated from host-specific extensions and MCP configuration.

<p align="center">
  <a href="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/actions/workflows/skill-trust.yml"><img alt="Skill Trust Review" src="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/actions/workflows/skill-trust.yml/badge.svg"></a>
  <a href="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/actions/workflows/validate-skills.yml"><img alt="Skill Validation" src="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/actions/workflows/validate-skills.yml/badge.svg"></a>
  <a href="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/blob/main/LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/CallmeKeefe/Keefe-Agent-Toolkit"><img alt="Public repository" src="https://img.shields.io/badge/status-open%20source-success"></a>
</p>

> **Design principle:** optimize for the user's real outcome, not for the number of agents, prompts, tools, or files. Start small, add capabilities only when they solve a demonstrated need, and verify what the agent actually did.

## Why this toolkit

Most agent setups accumulate disconnected prompts, plugins, MCP servers, and copied skills. That can create duplicated instructions, excessive context, broad permissions, and fragile workflows.

This repository provides a structured alternative:

- **Understand first:** clarify user intent, constraints, acceptance criteria, and non-goals.
- **Plan before changing:** inspect the real project and choose the smallest viable approach.
- **Build usable software:** product discovery, UX research, interaction design, design systems, frontend and backend architecture.
- **Connect responsibly:** compare native connectors, MCP servers, APIs, CLIs, and host extensions.
- **Secure by design:** threat modeling, application security, prompt-injection defense, dependency review, and least privilege.
- **Verify independently:** tests, accessibility, performance, security checks, factuality, and release readiness.
- **Preserve context:** model routing, memory, handoffs, token efficiency, and evidence-backed decisions.

## What's included

| Layer | Contents | Purpose |
|---|---|---|
| **Skills** | 93 first-party Agent Skills | Reusable procedures for product, UX, engineering, security, AI, and operations |
| **Agents** | 20 specialist role prompts, including a lead orchestrator | Bounded planner, researcher, architect, implementer, UX, backend, integration, QA, and reviewer roles |
| **Workflows** | 22 ordered playbooks | Repeatable paths from user request to verified delivery |
| **Prompt library** | Copy-ready prompt templates | Consistent briefs, audits, reviews, and integration decisions |
| **MCP catalog** | Curated MCP server references and examples | External tools and data, with permission and provenance guidance |
| **Connector matrix** | Native connectors, APIs, MCP, and CLI | Select the right integration for the actual task |
| **Orchestration plugins** | Claude Code plugin + Gemini CLI extension | Main orchestrator, eight specialists, task ownership, adaptive routing, and worktree-safe parallel delivery |
| **Extension guidance** | Host-specific extension architecture | Skills, subagents, hooks, commands, plugins, and adapters |
| **Security pipeline** | Metadata validation, static hygiene checks, SkillSpector, OSV scanning | Best-effort checks with explicit scope and limitations |
| **Governance** | Contribution, provenance, licensing, evaluation, and security policies | Make the toolkit reviewable and community-friendly |

See [Skills](skills/README.md), [Agents](agents/README.md), [Workflows](workflows/README.md), and [Prompts](prompts/README.md) for the indexes. Start a new project or prepare an existing one for testing with the [Project Readiness skill](skills/project-readiness/SKILL.md), [workflow](workflows/project-readiness.md), and [copy-ready prompt](prompts/project-launch-and-readiness-audit.md). For UI craft standards and UI library/design-tool choices, see [Interface Craft and Visual Quality](skills/interface-craft-and-visual-quality/SKILL.md), [Interface Craft Standards](docs/INTERFACE-CRAFT-STANDARDS.md), [UI Library Research and Selection](skills/ui-library-research-and-selection/SKILL.md), the [curated UI library catalogue](docs/UI-LIBRARY-CATALOG.md), [Component Library Selection](skills/component-library-selection/SKILL.md), [Design Tool MCP Workflows](skills/design-tool-mcp-workflows/SKILL.md), and the [design-system integration workflow](workflows/design-system-and-component-integration.md).

## Quick start

### 1. Clone

```bash
git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
cd Keefe-Agent-Toolkit
```

### 2. Choose one relevant skill

Do not load the entire library into every session. Pick the smallest useful set.

| Task | Start with |
|---|---|
| Understand an unclear request | `user-intent-and-requirements`, `product-discovery` |
| Plan a new feature or launch | `project-readiness`, `repo-reconnaissance`, `plan-before-build`, `product-discovery` |
| Research and improve UI/UX | `ux-research-usability`, `design-reference-research`, `design-critique-iteration`, `design-system-audit`, `interaction-design`, `design-system-architecture`, `accessibility-audit` |
| Audit visual craft and responsive UI | `interface-craft-and-visual-quality`, `frontend-design-review`, `responsive-mobile-qa`, `accessibility-audit` |
| Choose or integrate UI components | `component-library-selection`, `design-tool-mcp-workflows`, `design-system-and-component-integration` |
| Build frontend | `frontend-architecture`, `frontend-design-review`, `responsive-mobile-qa` |
| Build and test backend/API | `backend-architecture`, `backend-integration-testing`, `asynchronous-job-processing`, `api-design-contracts`, `api-security-review` |
| Improve data and runtime performance | `caching-strategy-design`, `database-performance-optimization`, `performance-audit`, `load-testing-and-capacity-planning`, `horizontal-scaling-and-resilience` |
| Connect a service | `connector-integration-engineering`, `tool-discovery-and-permissions` |
| Develop an MCP server | `mcp-server-development`, `agent-harness-testing` |
| Build agent-native CLI workflows | `cli-anything-agent-native`, CLI-Hub, CLI-Anything integration workflow |
| Deliver and audit PRs | `autonomous-pr-delivery`, `pull-request-audit`, `pull-request-merge`, PR Maintainer role |
| Engineer agent runtimes | `harness-engineering`, `agent-harness-testing`, `ai-system-evaluation` |
| Create or improve prompts | `prompt-engineering`, `prompt-library-curation`, `skill-evaluation` |
| Review security | `threat-modeling`, `security-review`, `purple-team-security-engineering`, `llm-application-security` |
| Route work and select the right team | `adaptive-agent-routing`, `model-routing`, `task-router` role |
| Preserve context and detect drift | `context-integrity-watchdog`, `context-and-memory`, `context-auditor` role |
| Critique claims and reduce AI sycophancy | `epistemic-integrity-and-anti-sycophancy`, `evidence-first-research`, `factuality-and-citation-audit` |
| Design crisis-safe AI behavior | `crisis-support-and-harm-prevention`, `ai-system-evaluation`, `privacy-impact-review` |
| Coordinate parallel work | `multi-agent-orchestration`, `orchestrator` role, adaptive agent delivery workflow |
| Test local/hosted apps | `deployment-environment-testing`, `browser-devtools-diagnostics`, `browser-automation-qa`, `test-strategy-design` |
| Ship safely | `test-strategy-design`, `code-review`, `release-readiness` |

### 3. Install selectively

Skills are portable Markdown guidance. Host-specific installation paths and extension formats differ.

- **Claude Code:** copy selected skill folders to the project or user skills directory, or use a supported skill installer.
- **Codex:** use the current Agent Skills or native plugin documentation.
- **Cline:** use Cline's current Skills interface and MCP configuration.
- **OpenCode / Cursor / Antigravity / Copilot:** follow each host's current official format and supported directories.

Start with [Setup and Usage](docs/SETUP-AND-USAGE.md). Never assume one host's plugin, hook, or manifest works in another.

### 4. Validate the repository

Python is needed for the repository's validation scripts. The CI environment pins its own scanner dependencies.

```bash
python tests/validate_skills.py
python tests/scan_skills.py --all
python -m unittest discover -s tests -p "test_*.py"
```

For the full static trust pipeline, follow [Security Review Pipeline](docs/SECURITY-REVIEW-PIPELINE.md).

## Product and engineering coverage

### Understand the user
Intent discovery, product discovery, requirements, scope control, user research, usability tests, and acceptance criteria.

### Design the experience
Information architecture, interaction states, design tokens, design systems, accessibility, responsive behavior, visual QA, and performance.

### Build the system
Frontend architecture, backend architecture, API contracts, database design and optimization, caching, asynchronous job processing, load testing, capacity planning, horizontal scaling, debugging, testing, release engineering, and documentation.

### Extend agent capability
Prompt engineering, prompt libraries, role prompts, model routing, context/memory, harness engineering, multi-agent orchestration, agent-native CLI engineering, MCP server development, connectors, and host extensions.

### Deliver and govern changes
Autonomous task-to-PR delivery, independent SHA-pinned audits, merge policy evaluation, approval-aware automation, and post-merge verification. See the [Agent Merge Policy](docs/AGENT-MERGE-POLICY.md) and [example opt-in policy](examples/agent-merge-policy.example.yml); autonomous merging is not enabled by default.

### Protect users and systems
Crisis-support guidance, age-appropriate safeguards, verified local human-support resources, anti-sycophancy, evidence-first critique, and cognitive-autonomy evaluation.

Authentication, authorization, XSS, SQL injection, input validation, HTTP headers, API security, LLM application security, prompt injection, dependency scanning, CI/CD supply chain, privacy, and incident response.

## Integrations: choose deliberately

The toolkit distinguishes five integration types:

1. **Skill:** reusable instructions and procedures.
2. **Agent / subagent:** a specialist role with a bounded task and output contract.
3. **Host extension:** host-specific commands, hooks, plugins, or packaged configuration.
4. **MCP server / native connector:** access to external tools and services.
5. **CLI / API / SDK:** direct integration when it is simpler and safer than MCP.

Browse [MCP Catalog](docs/MCP-CATALOG.md), [Plugin Catalog](docs/PLUGIN-CATALOG.md), [Connector Matrix](docs/CONNECTOR-MATRIX.md), [Extension Architecture](docs/EXTENSION-ARCHITECTURE.md), and the [Multi-Agent Orchestration guide](docs/MULTI-AGENT-ORCHESTRATION.md).

The first-party orchestrator packages are in `extensions/claude-code/keefe-orchestrator` and `extensions/gemini-cli/keefe-orchestrator`. They provide host-native skills and specialist agents; install and test them locally using their READMEs. Host runtime compatibility is not yet certified.

Catalog entries are discovery references, not claims that every service is installed, free, secure, or compatible with every host. Begin with read-only permissions and verify the publisher, data flow, pricing, license, and supported operations.

## Adaptive routing and context reliability

Use [Adaptive Agent Delivery](workflows/adaptive-agent-delivery.md) for substantial tasks. It selects a workflow first, uses the smallest effective team, preserves context checkpoints, and verifies agent claims. See [Agent Efficiency and Context Reliability](docs/AGENT-EFFICIENCY-AND-CONTEXT-RELIABILITY.md). A skill cannot guarantee hallucination detection or persistent memory; evidence and canonical project records remain authoritative.

## Security and trust

Security is a process, not a badge.

The repository's CI includes:
- Agent Skill metadata validation.
- Repository-specific static hygiene checks for exposed secrets, suspicious instruction patterns, hidden Unicode, unsafe scripts, and resource escapes.
- NVIDIA SkillSpector in static-only mode.
- Pinned Python scanner dependencies and dependency vulnerability scanning through OSV-Scanner.
- Scanner regression tests and retained CI reports.

**Important limitations:** static scanners are not antivirus; they do not execute skills, prove absence of malicious behavior, guarantee factual correctness, or cover every ecosystem. Review source, permissions, dependencies, and behavior independently. See [SECURITY.md](SECURITY.md) and [Security Review Pipeline](docs/SECURITY-REVIEW-PIPELINE.md).

## Quality standards

Every substantial contribution should include:
- A clear user problem and acceptance criteria.
- Narrow scope and explicit non-goals.
- Source and license provenance.
- Declared permissions, network access, and data handling.
- Relevant tests and evaluation cases.
- Exact versions and reproducible evidence.
- Known limitations and untested environments.

A green CI run does not replace human review. Do not claim benchmarks, compatibility, or security guarantees without evidence.

## Contributing

Community contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), [Contributor Onboarding](docs/CONTRIBUTOR-ONBOARDING.md), and the [Code of Conduct](CODE_OF_CONDUCT.md).

Good contributions improve usefulness, clarity, quality, or safety—not just the raw count of skills and integrations. Propose a capability with a concrete user problem, a non-duplicate scope, evaluation cases, and provenance.

Report vulnerabilities privately using the process in [SECURITY.md](SECURITY.md). Do not publish credentials or exploit details in public issues.

## Project structure

```text
skills/       Portable first-party Agent Skills
agents/       Specialist role prompts
workflows/    Ordered delivery playbooks
prompts/      Reusable prompt templates
mcp/          Credential-free MCP examples
adapters/     Host-specific setup and compatibility guidance
docs/         Architecture, setup, catalogs, security, evaluation
evals/        Skill and prompt evaluation cases
tests/        Metadata validation and static scanner tests
third_party/  Reserved for reviewed, license-compliant vendored files
SOURCES.md    Source attribution and license register
```

## Roadmap

- Expand skills and prompts through real task evaluations.
- Improve connector and host compatibility records with reproducible tests.
- Add optional extension packages only where host-specific packaging provides clear value.
- Strengthen automated quality and security checks without overstating their coverage.
- Welcome community-maintained workflows, adapters, and evaluation cases.

See [CHANGELOG.md](CHANGELOG.md) for changes and [GitHub Issues](https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/issues) for proposals.

## License

Original first-party content is released under the [MIT License](LICENSE). Third-party projects retain their own licenses, copyrights, trademarks, and terms. See [SOURCES.md](SOURCES.md) and [UPSTREAM-ADOPTION.md](docs/UPSTREAM-ADOPTION.md) before redistributing external material.
