# Agent Efficiency and Context Reliability

**Purpose:** A provider-neutral operating guide for selecting workflows, routing tasks, coordinating agents, preserving context, and verifying results.

**Research checked:** 2026-12-23. Host features change frequently; re-check official documentation and the installed CLI version before configuring them.

## Core rule

Optimize for **time-to-correct-result**, not the number of agents. A large agent swarm can increase latency, token consumption, rate-limit pressure, memory use, merge conflicts, and review burden. The orchestrator should use the smallest effective team and scale only when independent work and capacity justify it.

## 1. Recommended decision pipeline

1. Understand the user's outcome, constraints, non-goals, risk, and approval boundaries.
2. Inspect project instructions, current Git state, relevant decisions, and existing user changes.
3. Select the workflow that matches the work shape.
4. Decide whether a single agent is sufficient.
5. If delegation helps, create a dependency graph and choose distinct roles.
6. Compute a conservative concurrency cap from independent ready tasks, host limits, user cap, quota, local resources, and coordination capacity.
7. Give each worker a bounded contract and minimum relevant context.
8. Verify worker reports against artifacts and sources.
9. Integrate centrally, test, independently review, and checkpoint memory.

See `skills/adaptive-agent-routing/SKILL.md`, `skills/multi-agent-orchestration/SKILL.md`, and `skills/context-integrity-watchdog/SKILL.md`.

## 2. Concurrency policy

Use this practical rule:

`effective_workers = min(ready_independent_tasks, host_limit, user_cap, quota_capacity, resource_capacity, coordination_capacity)`

This is a planning bound, not a measured performance formula. If a value is unknown, do not pretend it is known; use a conservative cap.

| Situation | Starting point |
|---|---|
| Trivial/single-scope task | 0 subagents |
| One independent research/review stream | 1 subagent |
| Two independent streams | 2 workers |
| Three genuinely independent streams | Up to 3, if resources and quota permit |
| More than three | Queue work in waves; exceed only with explicit rationale and capacity evidence |
| 100+ or 1,000+ proposed agents | Reject by default; explain coordination and resource cost, then partition into bounded waves only if a real distributed workload justifies it |

The toolkit's ordinary default is **two concurrent workers**, not two agents for every task. A single-agent path is preferred when it is faster or safer. A third worker is an exception, not a target.

Do not launch agents just to make the work look advanced. Do not spawn a new agent for every file or checklist bullet if those items share dependencies or context. Group by independent workstream and explicit ownership.

### Parallelism quality test

Before spawning, answer:
- Can each task make progress without waiting for another?
- Can its output be evaluated independently?
- Does it have a distinct file or read-only scope?
- Will the lead have time to verify and integrate it?
- Does the host expose the required lifecycle and permission controls?

If any answer is no, keep the task sequential or delegate a read-only review instead.

## 3. Host capability matrix

This matrix records documented mechanisms, not a claim that the user's installation is connected or tested. Features, flags, configuration keys, and previews may change. Confirm with local `--help`, version output, and official docs.

| Host | Delegation / agents | Context and memory | Practical routing notes |
|---|---|---|---|
| Claude Code | Custom subagents; agent teams; background sessions; subagent lifecycle hooks | Project instructions, skill loading, auto-compaction; SessionStart compact hook can re-inject critical context | Use subagents for isolated research/review. Agent teams and some hooks are version/feature dependent. Check whether the user wants native subagents or separate background sessions. |
| OpenAI Codex | Native subagents; concurrent-thread configuration; inspect/manage via `/subagents` in supported CLI | `AGENTS.md` hierarchy; `/memories`; configurable auto-compaction | Subagents inherit parent sandbox/approval policy. Configure concurrency only after checking current schema and client. |
| OpenCode | Primary/subagent agent modes; `subagent` tool; background child sessions; configured subagent depth | `AGENTS.md` instructions; session/context behavior is host-specific | Child agents have their own permissions; parent controls which child IDs it can launch. Use explicit permission rules and depth limits. |
| Gemini CLI | Native subagents; agent registry and extension mechanisms | Hierarchical `GEMINI.md`; `/memory show`, `/memory reload` | Subagent behavior and extension compatibility can be preview/version dependent. Verify installed version and current official docs. |
| Cline / Cursor / Copilot / other hosts | Varies by product and release | Varies by product and release | Do not infer subagent support from generic "agent mode". Verify official docs, actual UI/CLI, permissions, and lifecycle before using multi-agent workflows. |

### Official documentation

- Claude Code subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code agent teams: https://code.claude.com/docs/en/agent-teams
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- Claude Code hooks guide (including context re-injection after compaction): https://code.claude.com/docs/en/hooks-guide
- Codex subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex configuration reference: https://developers.openai.com/codex/config-reference
- Codex project instructions: https://developers.openai.com/codex/guides/agents-md
- Codex memories: https://developers.openai.com/codex/memories
- OpenCode agents: https://opencode.ai/docs/agents
- OpenCode tools / subagent tool: https://opencode.ai/docs/tools
- OpenCode instructions: https://opencode.ai/docs/instructions
- OpenCode configuration: https://opencode.ai/docs/config
- Gemini CLI subagents: https://geminicli.com/docs/core/subagents/
- Gemini CLI memory management: https://geminicli.com/docs/cli/tutorials/memory-management/

## 4. Provider-neutral task contract

Every child agent receives only what it needs:

```text
TASK ID + TITLE:
OBJECTIVE / EXPECTED OUTPUT:
ACCEPTANCE CRITERIA:
NON-GOALS:
USER CONSTRAINTS / ACCEPTED DECISIONS:
REPOSITORY + BASE COMMIT:
DEPENDENCIES:
ACCESS: read-only | exact write-owned files
TOOLS / PERMISSIONS:
VALIDATION:
STOP CONDITIONS:
RETURN FORMAT: findings, paths/lines, sources, commands, exit codes,
artifacts, uncertainty, blockers, next action
```

Avoid forwarding full transcripts. Provide a short brief plus canonical file paths, relevant excerpts, and source links. If the task needs more context, ask the child to fetch the exact missing file/range.

## 5. Context watchdog and evidence

Treat memory as a cache and index, not an authoritative database. The current source of truth is the current project instructions, accepted decision record, repository state, test output, and primary source.

Run checkpoints:
- at session start;
- before and after compaction;
- before provider/model switches;
- after each delegation wave;
- before merge/deploy/delete/permission changes;
- before final reporting.

Watch for repeated questions, forgotten constraints, contradictory decisions, fabricated files/commits/tools/tests, stale citations, unverified worker claims, and summaries that omit failures or negations.

When a discrepancy appears: pause the dependent action → name the discrepancy → reload the source → reconstruct from evidence → update the checkpoint → re-brief affected workers → ask the user only if a material ambiguity remains.

Use explicit claim labels: **Verified**, **Corroborated**, **Reported**, **Assumed**, **Unknown/blocked**. Confidence scores do not replace evidence.

### Minimal checkpoint

```text
GOAL:
MUST PRESERVE:
ACCEPTED / PROPOSED / UNRESOLVED:
CURRENT TASKS + DEPENDENCIES:
BRANCH / COMMIT / WORKTREE:
FILES CHANGED:
TESTS + EXACT RESULTS:
UNVERIFIED CLAIMS:
RISKS / BLOCKERS:
NEXT ACTION:
```

## 6. Context and token efficiency

- Keep always-loaded instructions short and stable.
- Use progressive disclosure: skill metadata → concise core procedure → on-demand references.
- Do not load every skill or every provider guide into every task.
- Search first, read narrow file ranges, and avoid repeated full-file reads.
- Return compact structured summaries from workers.
- Use deterministic tools for deterministic checks.
- Avoid duplicating the same project memory in many files.
- Do not remove exact errors, security findings, user constraints, negations, or test failures merely to shorten a handoff.
- Measure before/after token or latency claims; otherwise describe the change as qualitative.

## 7. Failure recovery

| Failure | Response |
|---|---|
| Subagent unavailable / tool unsupported | Continue with one agent; do not invent a fallback capability |
| Context appears lost | Run watchdog checkpoint and reload canonical files |
| Worker output contradicts another | Preserve both claims, independently verify, then resolve |
| Shared-file write conflict | Stop parallel writers; assign one owner and integrate sequentially |
| Quota/rate limit reached | Queue remaining work; preserve checkpoint; do not create more workers |
| Machine resource pressure | Reduce concurrency and avoid simultaneous builds/emulators |
| No source or permission | Mark blocked/unknown; ask for access only if essential |
| Compaction omitted a critical decision | Restore from project decision record or original user instruction; do not infer |

## 8. References and design rationale

- Agent Skills best practices: https://agentskills.io/skill-creation/best-practices — keep core skill instructions concise and load detailed references only when needed.
- Anthropic effective context engineering: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents — context should be curated as a finite resource.
- OpenAI reliable agents with memory and compaction: https://developers.openai.com/cookbook/examples/agents_sdk/building_reliable_agents_memory_compaction — compaction supports the current run; memory supports later runs; evidence artifacts remain the source of truth.
- OpenAI Codex prompting guide: https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide — project instructions and compaction patterns.
- Anthropic building effective agents: https://www.anthropic.com/engineering/building-effective-agents — choose agentic complexity based on the task rather than defaulting to multi-agent systems.

## Limitations

- A prompt or skill cannot guarantee that a model notices every hallucination or remembers every instruction.
- A host-specific hook can enforce only what the host exposes and what the configured script can actually inspect.
- A context checkpoint is only useful if it is persisted and reloaded.
- Multi-agent workflows are not necessarily faster; measure end-to-end latency, token use, quality, and integration overhead.
- This guide does not install providers, enable features, change permissions, or create cloud compute.
