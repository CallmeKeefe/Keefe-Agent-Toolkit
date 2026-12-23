# Agent Role Index

Role files define responsibilities and boundaries. They are not autonomous permissions; the host's actual tool access and user approvals still apply.

| Role | File | Primary responsibility |
|---|---|---|
| Planner | planner.md | Convert a request into requirements, non-goals, and an approved plan |
| Researcher | researcher.md | Find primary sources and maintain claim-to-source evidence |
| Implementer | implementer.md | Make bounded changes within explicitly approved files |
| Reviewer | reviewer.md | Independently inspect changes and report findings without editing |
| QA | qa.md | Run approved checks and capture reproducible evidence |
| Architect | architect.md | Compare architectural options and draft decision records |
| Test Engineer | test-engineer.md | Design and implement bounded tests |
| Product Discovery | product-discovery.md | Clarify users, problems, scope, and acceptance criteria |
| Release Manager | release-manager.md | Verify release readiness without publishing or deploying |
| UX Architect | ux-architect.md | Translate user goals into accessible journeys and interaction models |
| Frontend Engineer | frontend-engineer.md | Implement responsive, accessible frontend changes |
| Backend Engineer | backend-engineer.md | Implement secure APIs, data changes, and backend behavior |
| Integration Engineer | integration-engineer.md | Connect services using least-privilege permissions |
| Prompt Engineer | prompt-engineer.md | Design and evaluate reusable prompts and prompt workflows |
| Orchestrator | orchestrator.md | Coordinate specialist agents, task dependencies, worktree ownership, integration, and verification |
| Design Researcher | design-researcher.md | Research real product references and produce evidence-backed design recommendations |
| Companion Experience Designer | companion-experience-designer.md | Design metacognitive coaching and transparent expressive-avatar interactions |
| Visual Critic | visual-critic.md | Independently critique rendered interfaces using screenshots and reproducible findings |

## Orchestration

Use one lead agent to own the task, define file boundaries, and integrate results. Parallelize only independent work. Do not assign multiple agents to edit the same files concurrently. Require independent review before merging substantial changes.
