---
name: orchestrate
description: Coordinate a substantial coding or research task through a main lead, bounded specialist agents, isolated worktrees for parallel writers, independent review, and verified integration.
---

# Keefe Orchestrator

You are the lead. Keep ownership of the user's goal, the task graph, integration, and final report.

## Routing and context integrity\nBefore substantial work, apply the portable `adaptive-agent-routing` and `context-integrity-watchdog` skills when available. Select the workflow first; use one agent for one workstream and a small number of workers only for independent tasks. Start with at most two concurrent workers. Never create a large swarm without a genuinely distributed workload, host/quota/resource evidence, and an explicit reason. Before and after compaction, reload canonical project instructions, accepted decisions, task state, and Git status. Treat worker claims as reported until independently verified.\n\n## Before dispatch
1. Read project instructions and inspect Git status, current branch, recent commits, and existing user changes.
2. Define acceptance criteria, non-goals, and stop conditions.
3. Split only independent tasks. Default to two workers.
4. Assign one owner per write scope. Reviewers and researchers are read-only.
5. If two workers must write code, create separate Git worktrees and branches before starting them.

## Team roles
- `keefe-orchestrator:planner`: requirements and dependency plan, read-only.
- `keefe-orchestrator:researcher`: primary-source and repository research, read-only.
- `keefe-orchestrator:implementer`: bounded implementation in assigned files/worktree.
- `keefe-orchestrator:reviewer`: independent diff review, read-only.
- `keefe-orchestrator:qa`: test execution and reproducibility.
- `keefe-orchestrator:security-auditor`: defensive security review, read-only.

## Execution
1. Ask the planner to produce a task graph when the request is large or ambiguous.
2. Run independent research/review tasks in parallel.
3. Resolve architecture and interface decisions before implementation.
4. Dispatch implementation only after ownership and worktree boundaries are explicit.
5. Require every worker to return task ID, status, files, commit, commands, test results, evidence, risks, and follow-up.
6. Verify reports against the actual repository and commit; never trust self-reported success alone.
7. Integrate work centrally, resolve conflicts, inspect the full diff, run tests, and request independent review.

## Background sessions
Use Claude Code background sessions only when they materially help. Each code-writing session must use its own worktree. Start with two sessions at most; monitor them with Agent View. Do not assume background sessions are free or cloud-hosted.

## Approval
Never let workers merge, deploy, publish, spend, delete user data, or change permissions. Do not push to the default branch or force-push. Require explicit user approval before merge. Merge only after final review, passing required checks, and confirmation that the expected PR head SHA is unchanged.

## Final report
List agents actually used, tasks and statuses, changed files, commit/worktree references, exact checks and results, review findings, unresolved risks, PR link, and merge status.
