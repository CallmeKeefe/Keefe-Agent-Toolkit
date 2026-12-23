# Multi-Agent Orchestration

**Status:** First-party workflow and host-extension packages. Claude Code and Gemini CLI formats are based on their current official extension documentation; runtime compatibility still requires testing in each installed host version.

## What this adds

One main orchestrator plans and coordinates several specialist workers. The main agent owns the task graph, decisions, integration, and final verification.

| Worker | Responsibility | Default access |
|---|---|---|
| Planner / Architect | Requirements, dependencies, interfaces, plan | Read-only |
| Researcher | Repository and primary-source research | Read-only |
| Implementer | Bounded implementation | Assigned files/worktree only |
| Reviewer | Independent diff review | Read-only |
| QA | Test strategy and test execution | Read-only unless test artifacts are explicitly assigned |
| Security Auditor | Defensive security review | Read-only |

## Important distinction: subagents vs. sessions

A **subagent** has a separate context and returns a summary to its parent. A **background session** is a separate CLI conversation that can be monitored and resumed. A **Git worktree** isolates the files and branch being edited. These solve different problems.

- Use subagents for read-heavy analysis and specialist review.
- Use separate worktrees for parallel code-writing.
- Use full background sessions when the host supports them and the user wants independently monitored tasks.
- Do not assume isolated context means isolated files.

## Claude Code

The package at `extensions/claude-code/keefe-orchestrator` contains a Claude Code plugin manifest, an invocable orchestration skill, and specialist subagents.

Local development / test:

```powershell
claude --plugin-dir .\extensions\claude-code\keefe-orchestrator
```

Invoke:

```text
/keefe-orchestrator:orchestrate Refactor the authentication flow; split research, implementation, tests, and independent review.
```

For independently monitored sessions, use:

```powershell
claude agents
```

A background worker can be started from its own worktree:

```powershell
git worktree add ..\my-app-auth -b agent/auth-change
Set-Location ..\my-app-auth
claude --bg --agent keefe-orchestrator:implementer "Implement only the assigned task. Report commit, files, and tests."
```

Monitor with `claude agents --cwd <repository-path>`; inspect or attach to a session before integrating. Background sessions use the account's model quota independently and run on the local machine. Agent View/background-session capabilities may be preview or version-dependent; check the installed CLI's current help and official docs.

## Gemini CLI

The package at `extensions/gemini-cli/keefe-orchestrator` includes `gemini-extension.json`, a context file, a command, skills, and specialist subagent definitions. **Important:** Gemini CLI's official site currently announces that Gemini CLI is being replaced by Antigravity. This package targets the Gemini CLI extension format only; it is not an Antigravity extension and must not be installed there without a separately verified adapter.

Link locally:

```powershell
gemini extensions link .\extensions\gemini-cli\keefe-orchestrator
```

Restart Gemini CLI and verify:

```text
/extensions list
/agents list
```

Invoke:

```text
/keefe:orchestrate Audit the repository, split independent research and review tasks, and return a verified plan.
```

Gemini CLI subagents provide isolated context loops and tool/persona specialization. The current subagent feature is documented as preview/under active development. It is not the same as multiple independently monitored terminal sessions. For code-writing parallelism, use separate worktrees and only use additional CLI processes when their invocation and lifecycle have been verified for the installed version.

## Task ledger

Keep the task plan in the main session or a project-local coordination directory excluded from source commits unless the project explicitly wants durable records.

| Field | Meaning |
|---|---|
| ID | Stable task identifier |
| Depends on | Task IDs that must finish first |
| Owner | One agent/session |
| Scope | Read-only or exact write-owned files |
| Worktree | Isolated path and branch, if writing |
| Status | backlog / ready / running / review / done / blocked / failed |
| Evidence | Commit, files, test output, source links |

## Resource policy

- Default concurrency: 2.
- Recommended ceiling: 3 for ordinary local setups; more requires explicit resource and quota review.
- Read-only agents can often share the same repository view.
- Parallel implementers need separate worktrees.
- Avoid concurrent package installs, builds, emulators, and full test suites on low-memory machines.
- Reduce worker count when rate limits, cost, memory, or coordination overhead outweigh the time saved.

## PR, audit, and merge lifecycle

1. Main agent creates a task branch and PR; workers never merge.
2. Reviewer and security auditor inspect the exact PR head read-only.
3. QA reports exact commands, versions, exit codes, and artifacts.
4. Main agent verifies every finding and fix against the diff.
5. Re-run checks on the final head SHA.
6. Merge only with explicit user authorization, passing required checks, and an expected-head SHA guard. If CI is absent or required checks are pending, stop and report that state.

## Similar projects reviewed

The following projects informed the architecture. They are independent upstream projects; this toolkit does not vendor their code.

| Project | Useful pattern | What this toolkit adopts |
|---|---|---|
| [multi-agent-orchestrator-skill](https://github.com/hyw007726/multi-agent-orchestrator-skill) | CLI adapters, task boundaries, worktree isolation, supervision and handoff | Bounded task contracts, worktree-first parallel writes, structured handoffs |
| [MCO](https://github.com/mco-org/mco) | Provider selection, parallel comparisons, CLI-first workflow | Provider-neutral routing and independent review |
| [Cezar](https://github.com/open-mercato/cezar) | Worktree-per-task, queueing, dashboards, human review before merge | Worktree isolation and explicit integration gates |
| [Open-Agents](https://github.com/Impertio-Studio/Open-Agents) | Parallel sessions and specialized roles | Role separation and monitored session concept |
| [Gemini Multi-Agent Orchestrator](https://github.com/lucad87/gemini-orchestrator) | Gemini CLI specialist-agent workflow | Gemini-native extension/subagent support |

No upstream source files or proprietary prompt packs were copied. See `SOURCES.md` for attribution.

## Official host documentation

- [Claude Code extension overview](https://code.claude.com/docs/en/features-overview)
- [Claude Code Agent View](https://code.claude.com/docs/en/agent-view)
- [Gemini CLI extensions](https://geminicli.com/docs/extensions/)
- [Gemini CLI extension reference](https://geminicli.com/docs/extensions/reference/)
- [Gemini CLI subagents](https://geminicli.com/docs/core/subagents/)

## Limitations

- No provider CLI is bundled or installed.
- No credentials, MCP servers, or external services are configured.
- The packages do not bypass provider quotas or account eligibility.
- Host-native subagent and session behavior depends on installed versions and account features.
- Static manifest checks do not prove runtime compatibility.
- Parallelism can increase token use and local resource consumption.
\n\n## Adaptive routing and context integrity\n\nFor the full cross-provider capability matrix, current official references, concurrency policy, task-contract template, and recovery procedure, see [Agent Efficiency and Context Reliability](AGENT-EFFICIENCY-AND-CONTEXT-RELIABILITY.md). Use [Adaptive Agent Delivery](../workflows/adaptive-agent-delivery.md) to select the workflow and team size before dispatch. Use [Context Integrity Watchdog](../skills/context-integrity-watchdog/SKILL.md) after compaction, handoffs, repeated questions, contradictions, or unsupported completion claims.\n\nThe ordinary default is one lead plus no more than two concurrent workers; a single-agent path is preferred for small tasks. Larger workloads should be queued in bounded waves. A large agent count is not a quality or speed metric.\n