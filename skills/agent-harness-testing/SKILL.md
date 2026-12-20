---
name: agent-harness-testing
description: Test AI agent workflows, tool use, state transitions, approvals, and failure recovery with repeatable harnesses and adversarial scenarios.
---

# Agent Harness Testing

## Objective
Verify agent behavior as a system: model, prompts, tools, memory, orchestration, policies, and external services.

## Procedure
1. Define user-visible outcomes, safety invariants, and the agent's allowed capabilities.
2. Map the harness: model/provider, prompt and skill revisions, tools, mocks, memory, retrieval, environment, and policy gates.
3. Create deterministic fixtures and mock external services where possible.
4. Test happy paths, missing data, malformed tool output, timeouts, retries, duplicate actions, stale memory, and partial failures.
5. Test prompt injection in retrieved content and tool outputs.
6. Verify approvals block unauthorized writes, deletes, deployments, publication, and permission changes.
7. Verify tool arguments, schemas, output validation, and provenance.
8. Test handoffs, compaction, retries, cancellation, and recovery from interrupted runs.
9. Capture traces, tool calls, inputs/outputs with secrets and personal data redacted.
10. Run regression tests against the previous agent configuration and inspect behavioral differences.

## Required output
- Harness architecture and test environment.
- Safety invariants and test matrix.
- Exact model/tool/prompt versions.
- Pass/fail results and representative traces.
- Nondeterminism and known gaps.
- Release recommendation and rollback plan.

## Guardrails
- Never use real credentials or production data in fixtures.
- Do not run adversarial tests against third-party systems without authorization.
- Do not treat a single successful run as reliability evidence.
- Do not claim deterministic behavior from a probabilistic model without measured support.
