# Agent Role Index

Role files define responsibilities and boundaries. They are not autonomous permissions; the host's actual tool access and user approvals still apply.

| Role | File | Primary responsibility |
|---|---|---|
| Planner | planner.md | Convert a request into requirements, non-goals, and an approved plan |
| Researcher | researcher.md | Find primary sources and maintain claim-to-source evidence |
| Implementer | implementer.md | Make bounded changes within explicitly approved files |
| Reviewer | reviewer.md | Independently audit architecture, security, correctness, UX, and AI evidence without editing |
| QA | qa.md | Run approved checks and capture reproducible evidence |
| Architect | architect.md | Design system boundaries, data flows, NFRs, security and operational trade-offs before implementation |
| Security Architect / Auditor | security-architect.md | Threat-model systems and independently review security controls, code, dependencies, and release evidence |
| Test Engineer | test-engineer.md | Design and implement bounded tests |
| Product Discovery | product-discovery.md | Clarify users, problems, scope, and acceptance criteria |
| Release Manager | release-manager.md | Verify release readiness without publishing or deploying |
| UX Architect | ux-architect.md | Translate user goals into accessible journeys and interaction models |
| Frontend Engineer | frontend-engineer.md | Implement responsive, accessible frontend changes |
| Backend Engineer | backend-engineer.md | Implement secure APIs, data changes, and backend behavior |
| Integration Engineer | integration-engineer.md | Connect services using least-privilege permissions |
| Prompt Engineer | prompt-engineer.md | Design and evaluate reusable prompts and prompt workflows |
| Context Auditor | context-auditor.md | Audit continuity, memory consistency, worker claims, and evidence gaps (read-only) |
| Orchestrator | orchestrator.md | Coordinate specialist agents, task dependencies, worktree ownership, integration, and verification |
| Task Router | task-router.md | Select workflows, model/effort tiers, tools, and the smallest effective agent team (read-only) |
| Design Researcher | design-researcher.md | Research product references and synthesize original design requirements |
| Browser QA Engineer | browser-qa-engineer.md | Verify authorized local and hosted journeys with browser evidence |
| PR Maintainer | pr-maintainer.md | Coordinate evidence-based PR delivery, independent audit, policy-gated merge, and post-merge verification |

## Orchestration

Use one lead agent to own the task, define file boundaries, and integrate results. Parallelize only independent work. Do not assign multiple agents to edit the same files concurrently. Require independent review before merging substantial changes.
