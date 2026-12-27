---
name: context-integrity-watchdog
description: Detect and recover from context loss, memory drift, repeated questions, hallucinated facts, unsupported completion claims, and contradictions during long-running AI-agent work. Use after compaction, during handoffs, when an agent appears to forget, or before consequential actions and final reports.
---

# Context Integrity Watchdog

## Purpose

Protect continuity and factual reliability across long conversations, compaction, subagents, model/provider switches, and resumed sessions. This is an evidence-based recovery procedure, not a claim that a model can introspectively detect every hallucination.

## 1. Maintain a compact source of truth

Use the project's existing canonical records. Prefer:
- project instructions / `AGENTS.md`, `CLAUDE.md`, or host equivalent;
- accepted decisions / ADRs;
- current task ledger and acceptance criteria;
- Git branch, commit, status, diff, and issue/PR state;
- test logs and artifacts;
- source register and citations;
- latest task-specific handoff.

Do not create duplicate memory files if an equivalent canonical record exists. Memory summaries are indexes, not proof. The current repository and primary sources outrank stale conversation summaries.
A longer conversation is not model training or fine-tuning. More context can improve continuity, but it can also become stale, contradictory, or incomplete. Preserve the source of truth and re-verify consequential details regardless of conversation length.

## 2. Watch for observable warning signals

### Context-loss signals
- The agent asks for information already present in the task brief or canonical project files.
- It forgets a user constraint, accepted decision, non-goal, or approval gate.
- It restarts a completed investigation or repeats tool calls without a new reason.
- It changes terminology, architecture, or task scope without an explicit decision.
- A handoff omits current branch, uncommitted changes, blockers, or the next action.

### Hallucination / evidence signals
- A file, symbol, branch, commit, PR, tool, setting, citation, test, or benchmark cannot be found in its claimed source.
- A claim is more specific than the available evidence.
- The agent claims it ran a command or used a subagent without a tool trace, output, artifact, or independently checkable result.
- A source does not support the attached claim, is stale, or refers to a different version.
- The agent converts a proposal, assumption, or unresolved decision into an accepted fact.
- Different agents report incompatible facts or silently overwrite each other's findings.

### Degradation signals
- Increasing contradictions, repeated retries, irrelevant tool calls, or unbounded scope.
- Longer outputs with less actionable evidence.
- Worker summaries lose key qualifiers, negative constraints, or failure details.
- The agent continues confidently after a missing permission, unavailable source, or failed tool call.

Do not diagnose a model's internal state or assert that it is hallucinating based only on style, confidence, or verbosity. Describe the specific unsupported or contradictory claim.

## 3. Run a continuity checkpoint

At task start, before/after compaction, after a provider switch, after worker results, before destructive/external actions, and before final response, compare:

1. Original user objective and requested deliverable.
2. Explicit constraints, exclusions, and approvals.
3. Accepted decisions vs proposals vs unresolved questions.
4. Current task status, dependencies, and next action.
5. Current branch, commit, working tree, changed files, and remote state.
6. Exact commands/tests and their outputs.
7. Evidence links, timestamps, versions, and confidence.
8. Worker reports and any disagreement.

Use this compact status record:

```text
GOAL:
MUST PRESERVE:
ACCEPTED DECISIONS:
UNRESOLVED / ASSUMPTIONS:
CURRENT TASK / DEPENDENCIES:
BRANCH + COMMIT + WORKTREE:
FILES CHANGED:
VERIFIED COMMANDS / RESULTS:
UNVERIFIED CLAIMS:
RISKS / BLOCKERS:
NEXT ACTION:
```

## 4. Recovery protocol when a warning appears

1. **Pause the affected action.** Do not continue a deployment, merge, deletion, permission change, or irreversible write on uncertain context.
2. **Name the exact discrepancy.** Quote the conflicting requirement or unsupported claim briefly.
3. **Reload authoritative context.** Read the relevant project instruction, ADR, task record, file, diff, test output, or primary source.
4. **Reconstruct from evidence.** Re-check current Git state and re-run only the necessary deterministic command or query.
5. **Correct the working summary.** Preserve the old claim as superseded when auditability matters; do not silently rewrite history.
6. **Re-brief workers.** Send a concise correction and canonical references to any affected agent.
7. **Ask the user only when evidence cannot resolve a material ambiguity.** Do not ask them to repeat information that remains available in project records.
8. **Resume from the last verified checkpoint**, not from the last confident statement.

If the source cannot be accessed, label the fact unverified and stop any action that depends on it.

## 5. Anti-hallucination evidence ledger

For consequential claims, use these labels:
- **Verified:** directly checked in the current source/tool output.
- **Corroborated:** supported by multiple independent sources.
- **Reported:** claimed by a worker or prior session but not independently checked.
- **Assumed:** working hypothesis, explicitly stated.
- **Unknown / blocked:** evidence unavailable or contradictory.

Attach a path + line, commit SHA, command + exit code, artifact, or URL + relevant passage. A citation's existence alone does not prove that it supports the claim.

Never fabricate a citation, test result, screenshot, tool connection, agent run, file path, or memory update.

## 6. Compaction and handoff rules

Before compaction:
- write a task-specific checkpoint to the existing handoff/task record;
- preserve exact errors, negative constraints, decisions, IDs, versions, and uncommitted changes;
- remove repeated narration and already verified low-value details;
- link to large artifacts instead of copying them.

After compaction:
- re-read the checkpoint and relevant canonical files;
- verify current branch/status and files before editing;
- compare the compacted summary with the original user requirements;
- mark missing details unknown until recovered.

Never assume the host's automatic compaction preserved every critical detail. Do not hard-code universal token percentages or context thresholds.

## 7. Final response integrity check

Before saying "done":
- Did the requested artifact actually change?
- Were tests really executed, or merely proposed?
- Are failed/skipped tests visible?
- Are all claims supported by current evidence?
- Did the work preserve the user's original constraints?
- Are open questions and limitations disclosed?
- Is the branch/PR/deployment state independently checked?

If not, state the exact incomplete portion instead of implying completion.

## Rationalizations to reject

| Temptation | Correct response |
|---|---|
| "The summary probably remembered it." | Verify the canonical decision or source. |
| "The agent sounded certain." | Check the artifact or tool result. |
| "The test should pass." | Run it or label it unrun. |
| "The worker says it committed." | Inspect the commit and diff. |
| "We can recover the detail later." | Save a checkpoint before compaction or handoff. |
| "The source is probably current." | Check version/date when freshness matters. |

## Related skills

Load `context-and-memory` for memory design and handoffs, `factuality-and-citation-audit` for claim-level source review, `multi-agent-orchestration` for worker coordination, and `agent-harness-testing` for runtime behavior tests.
