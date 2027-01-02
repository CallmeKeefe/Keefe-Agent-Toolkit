# Changelog

## Unreleased — system-design-first, secure engineering, and calibrated AI routing

- Added the 85th first-party skill, `system-design-architecture`, for proportional system design before substantial implementation.
- Added the 23rd workflow, `system-design-first-secure-delivery`, connecting requirements, architecture, threat modeling, UX, model/agent routing, evaluation, implementation, multi-pass verification, PR audit, and release gates.
- Expanded `model-routing` to separate model identity, reasoning effort, agent role, tools, and workflow, with low/medium/high/max effort guidance tied to task difficulty, risk, provider support, and evidence.
- Expanded `ai-system-evaluation` to evaluate routing quality, effort settings, task success, escalation, latency, cost, and severe failures under comparable conditions.
- Strengthened `security-review` with baseline/design, implementation, independent diff-review, post-fix re-review, and release passes.
- Expanded UX guidance with cognitive load, recognition over recall, information scent, Gestalt grouping, Hick-Hyman choice complexity, Fitts' target reachability, feedback/mapping, progressive disclosure, and ethical guardrails.
- Added a portable Security Architect/Auditor role and updated agent roles, repository instructions, indexes, and source register so substantial AI-assisted work follows system design and security gates before coding.
- Added proposed evaluation fixtures; no baseline/treatment evaluation has been run and no benchmark or quality improvement is claimed.
- No third-party skill text, code, or plugin was copied or installed. Host compatibility and runtime enforcement remain unverified.


## Unreleased — purple-team security engineering

- Added the 84th first-party skill, `purple-team-security-engineering`, to coordinate authorized, non-destructive red/blue validation and improve firewall policy, segmentation, prevention, telemetry, detection, response, and remediation.
- Added a focused evaluation fixture covering authorization boundaries, firewall change safety, detection coverage, and defensive-only tool behavior. Cases are proposed and have not been run as a benchmark.
- Added Decepticon as a linked research reference only. No upstream code, skill text, offensive tooling, or integration was copied or installed; its Apache-2.0 root license was inspected.

## Unreleased — harness engineering and autonomous PR lifecycle

- Added four first-party skills: `harness-engineering`, `autonomous-pr-delivery`, `pull-request-audit`, and `pull-request-merge` (79 → 83 skills).
- Added a stateful autonomous PR lifecycle workflow and a PR Maintainer specialist role (21 → 22 workflows; 19 → 20 agents).
- Added evaluation cases for stale heads, failed checks, human approval requirements, policy tampering, high-risk changes, prompt injection, permission denial, and post-merge verification.
- Defined guarded autonomy: default Manual; autonomous merge is allowed only by a valid policy already present on the target branch, and never overrides GitHub branch protection or required human approvals.
- Added an opt-in merge-policy contract and example configuration; no active policy was installed in this repository.
- No auto-merge GitHub Action, repository permission change, branch-protection change, or production integration was enabled. Evaluation runs and host compatibility tests remain pending.

## Unreleased — CLI-Anything agent-native CLI integration

## Unreleased — CLI-Anything agent-native CLI integration

- Added the first-party `cli-anything-agent-native` skill to discover existing agent-native CLIs with CLI-Hub and build/refine/test harnesses with the CLI-Anything methodology when justified (78 → 79 skills).
- Added an optional CLI-Anything integration workflow and proposed evaluation cases.
- Updated the skill index, README, plugin catalog, connector matrix, and source register.
- Kept the ecosystem opt-in: no upstream plugin, CLI-Hub package, generated harness, or external integration was installed. Provenance, license, permissions, cost, and host compatibility must be reviewed per candidate; evaluation cases are proposed and not yet run.


## Unreleased — component ecosystems and design-tool MCP workflows

- Added component-library-selection to compare styled React systems, headless primitives, and source-first component collections against project constraints.
- Added design-tool-mcp-workflows for safe Figma, Storybook, and shadcn registry discovery, design-to-code, component mapping, and permission review.
- Added a gated design-system/component integration workflow, copy-ready audit prompt, and seven proposed evaluation cases.
- Expanded the MCP catalog with official Figma, Storybook, and shadcn references and added design-tool choices to the connector matrix.
- No MCP server was installed or connected, no package was added, and no external design file or registry was modified. Host compatibility and evaluation results remain unverified.

## Unreleased — project readiness operating standard

- Added the first-party `project-readiness` skill to orchestrate product discovery, Markdown PRDs, design systems, cross-platform testing, application security, privacy, operations, and release evidence (75 → 76 skills).
- Added a project-readiness workflow and a copy-ready project launch/readiness prompt.
- Documented adaptive multi-agent use: task IDs, dependencies, ownership, independent review, bounded concurrency, and worktree isolation; agent count is selected by need, not maximized.
- Reused existing specialist skills rather than duplicating authentication, authorization, RLS, secrets, security headers, blue-team, accessibility, performance, and CI/CD procedures.
- Security guidance favors vetted providers/libraries, server-side authorization, RLS where applicable, progressive abuse controls, and evidence-based verification; it does not promise zero vulnerabilities or legal compliance.
- No credentials, third-party skill code, production resources, or deployment configuration were added.


## Unreleased — adaptive agent routing and context integrity (2026-12-23)

- Expanded the first-party skill library from 73 to 75 skills.

- Added `adaptive-agent-routing` to select workflows, models, tools, and the smallest effective team before dispatch.
- Added `context-integrity-watchdog` to detect observable context loss, memory drift, contradictions, and unsupported completion claims, with evidence-based recovery.
- Expanded `multi-agent-orchestration`, `context-and-memory`, and `model-routing` with adaptive concurrency and continuity checkpoints.
- Added Task Router and Context Auditor specialist roles, an Adaptive Agent Delivery workflow, and a reusable context checkpoint template.
- Added a cross-provider guide covering documented Claude Code, Codex, OpenCode, and Gemini CLI delegation and memory mechanisms, with official references.
- Added proposed evaluation cases. They are not benchmark results; baseline/treatment runs remain pending.
- Updated README and skill/agent/workflow indexes. No third-party code or skill text was copied.
- Host runtime compatibility, automatic watchdog enforcement, and measured performance improvements remain unverified.


## Unreleased — design, backend, and browser verification expansion (2026-12-23)

- Added six first-party skills: design reference research, design critique/iteration, design-system audit, backend integration testing, deployment/environment testing, and browser DevTools diagnostics (67 → 73 skills).
- Added Design Researcher and Browser QA Engineer roles, plus a workflow connecting design research, backend implementation, local testing, browser diagnostics, and hosted preview verification.
- Added a practical guide distinguishing local server access, browser control, and hosted deployment access.
- Expanded the MCP catalog with Vercel MCP and documented Playwright CLI/MCP, Chrome DevTools MCP, Vercel MCP, and Supabase MCP selection.
- Added primary-source references. No upstream skill or plugin files were copied.
- CI, skill scanner, host installation, and live browser workflows remain unverified until the new PR checks and a real Claude Code smoke test complete.


## Unreleased — secrets management skill

- Added the first-party `secrets-management` defensive skill (62 → 63 skills), covering secret metadata inventories, centralized storage, least privilege, runtime injection, client-bundle isolation, log redaction, rotation/revocation lifecycles, and secret-scanning limitations.
- Added `skills/secrets-management/skill-card.md` and proposed evaluation cases in `evals/secrets-management-skill-evaluation.json` (baseline/treatment evaluation remains pending).
- Updated `skills/README.md`, `README.md`, `docs/APPSEC-SKILLS-GUIDE.md`, and `SOURCES.md` with primary OWASP/NIST references (checked 2026-12-21; linked only).

## Unreleased — multi-agent orchestration packages

- Strengthened the existing multi-agent-orchestration skill with dependency-aware task graphs, task contracts, explicit ownership, worktree isolation, independent review, and approval gates.
- Added a lead Orchestrator role and a multi-agent delivery workflow.
- Added experimental native packages for Claude Code and Gemini CLI, each with an orchestration skill and six specialist agents.
- Added host setup guides, compatibility caveats, and upstream architecture attribution. No third-party code or prompt packs were copied.
- Default concurrency is two workers; parallel code writers require separate Git worktrees. Workers cannot merge, deploy, publish, or change permissions.
- Host installation/runtime compatibility remains unverified until smoke-tested on supported host versions.

## Unreleased — product, UX, engineering, prompts, and integrations expansion

- Expanded the first-party Agent Skills library from 50 to 62 with user-intent discovery, UX research, interaction design, design systems, frontend/backend architecture, API contracts, prompt engineering, prompt curation, connector integration, MCP server development, and extension authoring.
- Expanded specialist roles from 9 to 14 with UX, frontend, backend, integration, and prompt engineering roles.
- Expanded workflows from 8 to 15 with end-to-end user request delivery, UX, frontend, backend, connector onboarding, prompt lifecycle, and extension release playbooks.
- Added a six-template prompt library for product briefs, UI/UX audits, frontend architecture, backend/API security, connector evaluation, and independent PR review.
- Added connector selection, extension architecture, design/UX engineering, and host adapter guides. Added official Firebase and Supabase MCP references with least-privilege guidance.
- Rebuilt the README around user outcomes, product/engineering coverage, selective setup, integrations, trust, contribution, and roadmap.
- Raised SkillSpector's explicit per-run limit from 50 to 100 and included prompts/extensions/adapters in the trust workflow path filters.
- Kept pywhatwgurl at 0.1.1, regex at 2026.5.9, tree-sitter at 0.25.2, and typer at 0.23.2 because SkillSpector 2.14.0 constrains those versions; Dependabot PRs #12–#15 conflict with its scanner environment and are deferred until the upstream dependency constraints change.
- Compatibility and quality benchmarks for new skills, roles, prompts, and host adapters remain unverified until evaluated in real target environments.

## Unreleased — application security skill pack

- Expanded the first-party library from 38 to 50 skills with 12 defensive skills covering authentication/session security, authorization, XSS, SQL injection, input validation/output encoding, HTTP security headers, API security, authorized red-team assessment, blue-team detection/response, dependency vulnerability scanning, CI/CD supply-chain security, and LLM application security.
- Added an application-security learning map, private vulnerability reporting guidance, and community-facing issue forms for security skill proposals, bugs, and feature requests.
- Added an OSV-Scanner reusable workflow pinned to a reviewed upstream commit and Dependabot configuration for supported Python and GitHub Actions dependencies.
- CI validation passed: 50/50 SkillSpector reports had zero issues, the local static scanner reported no findings across 51 files, and OSV-Scanner found no issues in the 77 pinned Python CI packages with vulnerability failure enabled. These are scoped static/dependency checks, not a security certification or complete dependency-coverage claim.

## Unreleased — skill trust pipeline and contributor readiness

- Expanded the first-party library from 29 to 38 skills, adding agent-skill security review, skill evaluation, prompt-injection defense, agent-harness testing, observability, privacy-impact review, browser automation QA, open-source maintenance, and factuality/citation auditing.
- Added a layered trust pipeline with repository static hygiene checks and NVIDIA SkillSpector pinned in static-only CI mode.
- Added scanner regression tests, security report artifacts, and stronger skill metadata validation.
- Added contributor onboarding, a code of conduct, a skill proposal form, and a pull-request review template.
- Added skill cards, evaluation guidance, a reusable evaluation template, and an upstream reimplementation map.
- Updated skill indexes and repository documentation. Runtime host compatibility and benchmark results remain unverified unless separately tested.

## Unreleased — search and retrieval

- Added an original search-strategy skill for efficient web, documentation, code, and repository research.
- Added a tool selection guide for Exa MCP, Tavily MCP, Context7, GitHub search, and the official MCP Registry.
- Documented source verification, bounded retrieval, and search-context efficiency.

## Unreleased — agent intelligence, memory, and token efficiency

- Added five original skills: model routing, context and memory management, tool discovery and permissions, research/source verification, and token-budget auditing.
- Added step-by-step clone, setup, install, validation, and usage instructions for Windows and common agent hosts.
- Added provider-neutral model-tier guidance and long-running task memory/compaction protocols.
- Added a least-privilege tool access and security model.
- Documented canonical Ponytail (MIT) and Caveman (Apache-2.0) integrations without copying upstream source files.
- Added guidance to measure token savings rather than relying on unverified benchmark claims.
- Expanded README and setup references.

## Unreleased — specialist skills and workflows

- Added eight original skills: product discovery, architecture decision records, test-strategy design, AI-system evaluation, database design review, release engineering, documentation quality, and frontend design review.
- Added specialist role definitions for architecture, testing, product discovery, and release management.
- Added workflows for product discovery, architecture decisions, AI-feature evaluation, and release verification.
- Added credential-free example configurations for Chrome DevTools MCP and Linear's remote MCP server.
- Expanded README to document the 23-skill library and its role/workflow structure.

## 0.2.0 — curated ecosystem expansion

- Added seven original skills: accessibility audit, performance audit, dependency and supply-chain review, API integration review, debugging/root-cause analysis, data-quality analysis, and threat modeling.
- Expanded the ecosystem catalog across MCP servers, developer tools, browser/mobile QA, security, performance, and agent hosts.
- Added an integration decision matrix and selection criteria.
- Added GitHub Actions validation for Agent Skill metadata.
- Clarified that listed tools are candidates and links, not bundled code or proof of compatibility.

## 0.1.0 — Foundation draft (2026-12-20)

- Added original, source-attributed Agent Skills.
- Added portable role definitions and workflow playbooks.
- Added credential-free MCP examples.
- Added source/license register, security policy, and compatibility notes.
- Added lightweight skill metadata validation.

Host discovery and real-world compatibility still require testing in each supported agent environment.
