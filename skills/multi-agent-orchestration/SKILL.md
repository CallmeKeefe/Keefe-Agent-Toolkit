---
name: multi-agent-orchestration
description: Plan and coordinate bounded parallel work across Claude Code, Gemini CLI, and compatible coding agents with task ownership, isolated contexts, worktrees, independent review, and human-controlled integration.
---

# Multi-Agent Orchestration

## Purpose

Use one lead orchestrator to turn a substantial request into a dependency-aware task graph, delegate independent work to specialist agents, verify their results, and integrate only reviewed changes.

The goal is lower elapsed time and better coverage—not the maximum number of agents. Parallel agents consume additional model quota, context, and local resources.

## 1. Decide whether parallelism is worthwhile

Delegate only when at least two tasks are genuinely independent and the expected time saved exceeds coordination cost.

Good parallel work:
- read-only repository reconnaissance and documentation research;
- independent security, accessibility, performance, and architecture reviews;
- tests for separate modules with explicit ownership;
- implementation in disjoint files or separate Git worktrees.

Keep work sequential when:
- tasks depend on a shared design or unresolved decision;
- multiple workers would edit the same files;
- the change is small;
- local hardware, rate limits, or model quota are constrained.

Default concurrency is **2 workers**. Increase to 3 only when the host, machine, and account can support it. Do not assume parallelism is free.

## 2. The lead orchestrator owns the outcome

The main session is accountable for:
- understanding the request and preserving user constraints;
- inspecting project instructions, branch, working tree, and existing changes;
- defining acceptance criteria, non-goals, and the task graph;
- selecting providers and assigning bounded tasks;
- maintaining the shared task ledger and interface contracts;
- resolving dependencies and conflicting findings;
- integrating worker results, reviewing the complete diff, and reporting evidence.

Workers must not redefine scope, silently change architecture, or merge the final result.

## 3. Build a task graph before dispatch

Use this lifecycle:

`backlog → ready → running → review → done`

Exceptional states: `blocked`, `failed`, `cancelled`.

Each task must record:
- stable task ID and objective;
- dependency IDs;
- assigned agent/provider;
- read/write permissions and exact file ownership;
- expected output and acceptance criteria;
- validation commands;
- branch/worktree when code changes are allowed;
- status, blockers, and evidence.

Dispatch only tasks whose dependencies are complete. Do not assign overlapping write ownership.

## 4. Choose the correct isolation level

### Read-only specialist work

Use native subagents for research, codebase analysis, architecture critique, and independent review. Their isolated context keeps the main conversation focused.

### Parallel implementation

Context isolation does **not** guarantee filesystem isolation. Before parallel code-writing:
1. Create a separate Git worktree and branch for each worker.
2. Give each worker a narrow task and explicit file ownership.
3. Give workers the relevant requirements and interface contracts, not the entire conversation.
4. Require each worker to report changed files, commit SHA, tests, and unresolved risks.
5. Integrate one worktree at a time and resolve conflicts centrally.

Never let multiple writers edit the same working tree or file concurrently.

### Full background sessions

Use the host's background-session feature only when it is supported and available. For Claude Code, the plugin guide documents the optional `claude --bg` / Agent View workflow. For Gemini CLI, prefer its native subagents; they run in isolated context loops and are not equivalent to separate terminal sessions.

## 5. Provider routing

Choose the provider per task, not by brand loyalty:
- Claude Code: planning, implementation, review, and background sessions where available.
- Gemini CLI: repository investigation, research, and specialist subagents.
- Other compatible CLIs: use only after verifying their current invocation, output, permission, and session behavior.

Do not assume a model or CLI is installed, authenticated, free, or available. Check it first. Never put API keys in task files, prompts, logs, or commits.

## 6. Worker contract

Every worker receives:
- task ID, goal, and non-goals;
- repository path and base commit;
- exact owned files or read-only scope;
- dependencies and agreed interfaces;
- required checks and stop conditions;
- output contract.

Required worker report:

```text
Task ID:
Status: done | blocked | failed
Summary:
Files read:
Files changed:
Commit/worktree:
Commands run:
Test results:
Evidence:
Risks / unknowns:
Follow-up required:
```

A worker's claim is not proof. The orchestrator checks the actual diff, commit, test output, and acceptance criteria.

## 7. Review and integrate

1. Collect all worker reports; mark incomplete tasks honestly.
2. Verify that changes are within assigned ownership.
3. Run independent review against the original request and acceptance criteria.
4. Run the repository's tests, lint, typecheck, security, and relevant integration checks.
5. Inspect the combined diff for conflicts, accidental scope expansion, generated files, secrets, and regressions.
6. Fix verified issues and rerun affected checks.
7. Preserve material reviewer disagreement in the handoff.
8. Create or update a PR with a factual summary and test evidence.

## 8. Approval and safety gates

- Research and review agents are read-only by default.
- Workers may not deploy, publish releases, change permissions, spend money, delete user data, or merge.
- Never push directly to the default branch or force-push as part of orchestration.
- Ask for explicit approval before destructive or externally visible actions.
- A merge requires explicit user authorization, a final review, passing required checks, and confirmation that the PR head has not changed.
- If checks are unavailable, report that; do not call the PR verified or merge-ready.
- Do not claim an agent ran, a test passed, or a session completed unless evidence exists.

## 9. Efficiency rules

- Start with 2 workers; add another only when it removes a real dependency bottleneck.
- Prefer concise task briefs and structured summaries over transcript forwarding.
- Do not send every file or every worker transcript to every other worker.
- Use one research pass, one implementation pass, and one independent review pass where practical.
- Cancel redundant or blocked workers instead of letting them consume quota.
- Record provider/model, concurrency, and approximate usage only when the host exposes reliable data.

## 10. Adaptive scale and context integrity\n\nUse `adaptive-agent-routing` before substantial delegation and `context-integrity-watchdog` for long-running, resumed, or compaction-prone tasks. Select a workflow before selecting agents. Compute a conservative cap from ready independent tasks, host limits, user cap, quota, local resources, and lead coordination capacity. One or two workers are usually enough; three is an ordinary upper bound unless a genuinely distributed workload and measured capacity justify more. Never create hundreds or thousands of agents for an ordinary repository task. Queue larger graphs in waves.\n\nAt session start, before/after compaction, after delegation waves, before consequential actions, and before final reporting, compare the original request with canonical project instructions, accepted decisions, Git state, and test evidence. Pause when a claim cannot be verified. Mark worker claims as verified, corroborated, reported, assumed, or unknown. A confident summary is not evidence.\n\nCheck the current host's official documentation and installed version before using subagents, background sessions, hooks, or concurrency settings. Host adapters are not interchangeable. If the capability is absent or uncertain, use the single-agent path.\n\n## Final handoff

Report the task graph, agents actually used, completed/failed tasks, changed files, commits, exact checks and results, review findings, unresolved risks, PR link, and merge status.
