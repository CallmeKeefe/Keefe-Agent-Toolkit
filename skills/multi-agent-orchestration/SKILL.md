---
name: multi-agent-orchestration
description: Coordinate separate workstreams by assigning file ownership, defining expected outputs, and checking results before integration. Use when a task can be divided safely.
---

# Multi-Agent Orchestration

## Decide whether to delegate
Use multiple agents only when tasks are separable and the benefit exceeds coordination cost. On low-resource machines, prefer sequential work or at most a small number of lightweight parallel tasks.

## Define each task
Every delegated task must include:
- objective and non-goals;
- exact repository/context;
- read/write permissions;
- files or areas owned;
- required sources/evidence;
- output schema;
- stop conditions;
- whether external actions are prohibited.

## Ownership rules
- One writer per file at a time.
- Research agents are read-only by default.
- Implementers do not change scope.
- Reviewers independently inspect the diff.
- The orchestrator reconciles conflicting findings and preserves dissent.

## Orchestration sequence
1. Inspect and plan centrally.
2. Delegate bounded research or file-disjoint tasks.
3. Collect structured findings.
4. Verify critical claims independently.
5. Integrate changes in a controlled sequence.
6. Run tests and review the combined diff.
7. Obtain human approval before external or irreversible actions.

## Never
- Claim subagents ran if they did not.
- Hide disagreement or failed tasks.
- The orchestrator remains responsible for validating each delegated result against project instructions, permissions, and safety requirements.
- Parallelize writes to the same files.
