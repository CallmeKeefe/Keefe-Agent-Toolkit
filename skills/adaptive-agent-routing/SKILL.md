---
name: adaptive-agent-routing
description: Route a software or research request to the best workflow, model, tools, and smallest effective set of agents across Claude Code, Codex, OpenCode, Gemini CLI, and compatible hosts. Use before substantial work, when choosing subagents, or when a task is becoming slow or unreliable.
---

# Adaptive Agent Routing

## Objective

Minimize time-to-correct-result and total cost without sacrificing safety, evidence, or user intent. Select a workflow first, then decide whether tools, models, or agents are needed. Never optimize for agent count.

## 1. Read the task before choosing a team

Extract:
- user outcome and deliverable;
- acceptance criteria, constraints, non-goals, and approval boundaries;
- task class: routine, standard, hard, or long-horizon;
- risk: low, moderate, high, or externally consequential;
- dependencies, shared decisions, and likely write scopes;
- required evidence and verification method.

Inspect repository instructions, current branch/status, existing changes, and relevant project memory before delegation. Do not overwrite or discard user work.

## 2. Choose the workflow

| Work shape | Preferred workflow |
|---|---|
| Small, deterministic, one/few files | Single-agent implementation and focused tests |
| Unclear goal or missing acceptance criteria | User-intent → product discovery → plan |
| Unknown codebase or unfamiliar dependency | Repo reconnaissance → evidence-first research → architecture decision |
| New system, multi-module feature, AI feature, or consequential change | System-design-first secure delivery → threat model → UX/AI design as relevant → implementation and independent audits |
| Independent research questions | Parallel read-only researchers, then lead synthesis |
| Multi-module feature with stable interfaces | Plan → bounded implementation slices → integration tests → independent review |
| Bug with uncertain cause | Reproduce → root-cause investigation → minimal fix → regression test |
| Security-sensitive change | Threat model → implementation → independent security review → tests |
| Long-running multi-session work | Context-and-memory + context-integrity watchdog + task ledger |
| Visual or browser task | Design research/critique → implementation → browser QA with screenshots and runtime evidence |
| Release/deployment | Release verification; external action only with explicit approval |

Do not load every skill. Load the smallest useful skill set and fetch reference files only when a trigger in those files applies. For substantial software changes, use system-design-architecture before implementation; for security-sensitive work, threat-model before code changes; for AI behavior, define evaluations before release; and for user-facing flows, include UX and accessibility evidence.

## 3. Decide if agents add value

Use subagents only when all are true:
1. At least two meaningful work units can proceed independently now.
2. Each unit has a distinct output and bounded context.
3. Coordination and verification cost is lower than the expected time saved.
4. The host, quota, and machine can support the work.
5. Permissions and data handling are appropriate.

Good candidates: read-only codebase mapping, independent source research, separate security/accessibility reviews, isolated test design, or implementation in disjoint worktrees.

Do not delegate:
- trivial edits or one-step deterministic work;
- tasks blocked on the same unresolved product/architecture decision;
- multiple overlapping edits to shared files;
- actions requiring a single ordered transaction;
- sensitive work to an unapproved provider;
- work when the host lacks reliable agent lifecycle controls.

## 4. Size the team adaptively

Compute the practical worker limit as the minimum of:
- number of currently independent ready tasks;
- host's documented/configured concurrency limit;
- user's explicit cap;
- quota/rate-limit capacity;
- resource capacity (RAM, CPU, disk, browser/emulator slots);
- coordination capacity of the lead.

Start with **one worker for one independent subtask**, or **two workers** for a genuinely parallel task. A third worker is reasonable only when it covers another independent stream and resources permit. More than three requires an explicit reason, user approval where cost/quota may change, and measured host/resource capacity. Never create hundreds or thousands merely because the host can spawn them.

Use a wave/queue model for larger task graphs: dispatch only ready tasks, collect results, update dependencies, then dispatch the next wave. Prefer 2–3 useful workers over a large swarm with duplicated context and review overhead. A swarm is not a substitute for a task graph.

If no telemetry exists, use conservative qualitative limits and state that capacity is unmeasured. Never invent token budgets, model capacity, or agent limits.

## 5. Select roles and providers by capability

Use roles, not arbitrary agent counts:
- Lead/orchestrator: scope, decisions, synthesis, integration, user approvals.
- Planner/architect: read-only dependency and interface map.
- Researcher: source-backed investigation.
- Implementer: one bounded write scope.
- QA/test engineer: reproducible checks and artifacts.
- Reviewer/security auditor: independent read-only challenge.
- Context auditor: check task continuity, memory, assumptions, and evidence.

Route each task to the host/provider that is actually installed, authenticated, permitted, and capable of the required tools. Check current official docs and local CLI help for version-sensitive features. A provider-neutral role is not a portable runtime manifest.

Do not assume Claude Code, Codex, OpenCode, Gemini CLI, Cline, Cursor, or any model is installed or supports identical delegation, hooks, context, or permissions. Use the host matrix in `docs/AGENT-EFFICIENCY-AND-CONTEXT-RELIABILITY.md`.

## 6. Build a task contract before spawning

Every delegated task must include:
- task ID, goal, expected artifact, and non-goals;
- relevant user constraints and accepted decisions;
- repository path and base commit;
- dependencies and agreed interfaces;
- read-only or exact write-owned files;
- allowed tools/actions and approval boundaries;
- verification commands and acceptance criteria;
- stop conditions and required report format.

Pass only relevant context: short task brief, canonical file paths, specific excerpts, and source links. Do not dump the full conversation or entire repository into every agent.

For parallel writers, use separate Git worktrees/branches. Context isolation alone does not isolate files. One writer owns each file. The lead integrates changes centrally.

## 7. Protect against context loss and hallucination

Before dispatch, before compaction, after compaction, after a major handoff, and before final reporting:
- re-check the original user goal and non-negotiable constraints;
- compare current plan against accepted decisions and project instructions;
- identify assumptions, unknowns, and contradictions;
- verify branch, commit, file paths, and tests from the repository;
- verify citations and tool results from their actual sources;
- ensure each worker's result is tied to evidence.

If an agent repeats a question already answered, contradicts an accepted decision, invents a path/tool/test, or reports completion without evidence, pause that claim and use `context-integrity-watchdog`. Do not let a confident tone substitute for proof.

## 8. Efficient communication

- Ask workers for structured findings, not long narrative transcripts.
- Return file paths, line ranges, commands, exit codes, and source links.
- Keep a single task ledger in the lead session or a project-local coordination file.
- Summarize once at each boundary; avoid repeatedly summarizing the same content.
- Reuse stable read results only while the underlying commit/file version is unchanged.
- Use deterministic scripts/tests for repeatable checks.
- Cancel redundant, blocked, or low-value agents.
- Do not let agents spawn further agents by default; nested delegation needs a clear dependency reason and a host-supported limit.

## 9. Completion gate

A task is done only when:
- the actual deliverable exists;
- acceptance criteria are checked;
- tests/commands are reported with exact outcomes;
- the combined diff is reviewed;
- unresolved assumptions and failed checks are disclosed;
- user approval is obtained for external/destructive actions.

A worker's report is a lead to inspect, not proof. Never claim benchmarked speed, reduced cost, compatibility, or accuracy without a controlled comparison.

## Required routing note for substantial work

```text
Task class / risk:
Selected workflow:
Skills loaded:
Host and capabilities verified:
Agents selected / why:
Concurrency cap / basis:
Task dependencies and ownership:
Context checkpoint source:
Verification plan:
Actions requiring approval:
```

Keep this note internal unless it helps explain a material trade-off to the user.
