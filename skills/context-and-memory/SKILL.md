---
name: context-and-memory
description: Manage long-running agent work with compact context, durable project memory, retrieval, handoffs, and careful compaction. Use when a task spans sessions, context is filling, or important decisions must survive.
---

# Context and memory management

Treat active context as a working set, not the permanent project database.

## Memory layers

Use the smallest useful set of files, adapted to the repository:
- PROJECT.md: stable purpose, architecture, constraints, commands.
- DECISIONS.md: accepted decisions, rationale, date, owner, status.
- TASKS.md: current work, blockers, next actions.
- HANDOFF.md: concise state needed to resume a specific task.
- SOURCES.md: authoritative references and evidence.
- CHANGELOG.md: durable record of shipped changes.

Do not create every file in every small project. Start with one concise project index and split only when retrieval becomes difficult.

## Memory quality

- Store verified, durable facts; label assumptions and unresolved questions.
- Record source, date, confidence, and owner for consequential decisions.
- Prefer links and file paths over copying large documents.
- Keep authentication material and unnecessary personal data out of durable project notes and summaries.
- Do not treat a previous model summary as authoritative when the repository or source can be checked.
- Update or retire stale facts. Keep history where auditability matters.
- Ask before persisting sensitive personal information.

## Retrieval before action

At task start, read the project index and only memory sections relevant to the task. Then inspect current repository state. Re-check files, tests, branches, and decisions before acting; memory is a map, not proof of current state.

## Compaction protocol

Before compaction, session handoff, or switching tasks, preserve:
1. User objective and acceptance criteria.
2. Decisions and constraints that must not change.
3. Files changed and why.
4. Commands/tests actually run and exact outcomes.
5. Current branch, commit, PR, and working-tree state when known.
6. Unresolved risks, blockers, and assumptions.
7. The single next action.

Discard repetitive narration, already summarized tool output, obsolete hypotheses, and content that can be fetched again. Do not discard exact errors, API contracts, security findings, or uncommitted user instructions needed to continue.

Use host-provided context indicators and documentation. When context is crowded, stop opening unrelated material, summarize the current state, and compact with a task-specific focus. Thresholds differ by model and host; do not hard-code a universal percentage or assume every host supports the same command.

After compaction, verify the summary against durable files and current repository state before continuing. Recover missing information from source rather than guessing.

## Integrity checkpoints\n\nUse `context-integrity-watchdog` when the agent repeats answered questions, forgets constraints, contradicts accepted decisions, reports unsupported tools/tests/commits, or resumes after compaction. Treat memory as a retrieval aid, not as the system of record. Before/after compaction and before consequential actions, verify current project instructions, decision records, task ledger, Git branch/commit/status, and exact test output. Label claims verified, corroborated, reported, assumed, or unknown. If a discrepancy appears, pause the dependent action and recover from the canonical source rather than reconstructing from a guess.\n\nKeep one checkpoint for the active task; do not duplicate the same facts across multiple memory files. Use `docs/AGENT-CONTEXT-CHECKPOINT-TEMPLATE.md` as an optional template.\n\n## Handoff template

# Handoff
Goal:
Accepted decisions:
Constraints:
Current branch/commit:
Files changed:
Verification performed:
Unverified:
Blockers:
Next action:
