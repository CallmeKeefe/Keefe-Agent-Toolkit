---
name: model-routing
description: Select a model and reasoning effort for a task using capability, cost, latency, context, tool support, privacy, and verification needs. Use when choosing or changing an AI model, configuring a coding agent, or deciding whether a task needs a stronger model.
---

# Model routing

Choose the least expensive model that can reliably complete the task. Do not route by brand, popularity, or benchmark score alone.

## 1. Classify the task

- Routine: formatting, simple edits, summaries, boilerplate, deterministic transformations.
- Standard: ordinary feature work, bug fixes, test writing, documentation, bounded research.
- Hard: ambiguous requirements, multi-file architecture, difficult debugging, security review, complex reasoning, high-stakes correctness.
- Long-horizon: broad repository migration, multi-stage research, extended tool use, many files or external systems.

## 2. Match capability

Evaluate candidate models against:
1. reasoning and coding reliability for this task;
2. tool/function calling and structured-output reliability;
3. context window and ability to use long inputs;
4. latency and output speed;
5. input/output price and cache behavior;
6. privacy, retention, training and age/region eligibility;
7. availability through the user's actual provider and plan.

Use a small/fast model for routine work, a balanced model for standard work, and the strongest available suitable model for hard or long-horizon work. Do not invent model names, context sizes, pricing, or provider features. Check current provider documentation when those details matter.

## 3. Escalate based on failure evidence

Escalate one tier when the model repeatedly misses relevant context, makes unsupported inferences, fails tool calls, or cannot complete verification after receiving the needed evidence. Do not escalate to solve a missing-permission or missing-data problem; fix the access or evidence gap.

For high-impact changes, use a separate reviewer/model where practical. A different model is not automatically independent if it shares the same context or assumptions.

## 4. Route subtasks

- Delegate broad file reading, log analysis, and independent research to isolated subagents when available.
- Keep the lead model responsible for scope, decisions, synthesis, and user approvals.
- Use deterministic scripts/tests for repeatable checks instead of spending model tokens.
- Do not run many agents in parallel on low-memory machines or when tasks modify overlapping files.

## 4a. Agent and workflow routing\n\nUse `adaptive-agent-routing` to select the workflow before selecting a team. A stronger model does not solve missing permissions, unavailable evidence, or shared-file conflicts. Use deterministic scripts for repeatable work and isolated read-only agents for independent research/review. Size concurrency conservatively; one worker per independent workstream, normally no more than two concurrent workers by default. More requires documented host/resource/quota capacity and a real dependency benefit.\n\nIf context loss or unsupported claims appear, use `context-integrity-watchdog` and recover from project records and tool evidence before escalating model capability.\n\n## 5. Output a routing note only when useful

For non-trivial tasks, record: task class, selected model/effort, reason, fallback, and verification plan. Avoid narrating model selection for trivial requests.

## 6. Provider configuration

Keep model IDs in user-editable configuration. Separate aliases such as fast, balanced, reasoning, and long-context from provider-specific IDs. Verify that each alias supports the required tools and context size. Never assume a model alias supports tool calls because its name sounds capable.

## Safety and privacy

Do not send secrets, private student data, or sensitive repository contents to a provider without explicit authorization and a suitable data-handling review. Respect provider age requirements and account terms. Never attempt to bypass model or service eligibility restrictions.
