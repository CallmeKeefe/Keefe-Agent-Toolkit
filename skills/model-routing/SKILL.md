---
name: model-routing
description: Select models, reasoning effort, tools, and specialist agents by task difficulty, risk, evidence, privacy, latency, and cost.
---

# Model and Agent Routing

Choose the least expensive configuration that can reliably meet the task's acceptance criteria and risk level. Route by verified capability and evaluation evidence, not brand, popularity, or model-name intuition.

## 1. Separate the routing decisions

Treat these as different choices:

- **Model:** the underlying model/provider used for inference.
- **Reasoning effort:** the inference budget or effort setting supported by that provider/host.
- **Agent role:** the responsibility and output contract, such as architect, researcher, implementer, QA, or security reviewer.
- **Tools:** capabilities the host actually exposes and authorizes.
- **Workflow:** the ordered process and approval gates.

Changing one does not guarantee the others are available. An agent name is not proof of an independent model or isolated context.

## 2. Classify task difficulty and risk

| Tier | Typical work | Default model/effort |
|---|---|---|
| Routine / low risk | Formatting, simple copy edits, small deterministic refactors, summaries, boilerplate | Fast/small capable model; low effort |
| Standard | Bounded feature work, ordinary bug fixes, test additions, documentation, focused research | Balanced model; medium effort |
| Hard / high risk | Cross-module design, complex debugging, security-sensitive implementation, data migrations, AI behavior changes, substantial code review | Strong reasoning/coding model; high effort |
| Critical / ambiguous | Architecture with major consequences, incident analysis, authentication/authorization redesign, high-impact security review, irreversible release decisions | Strongest suitable available model; max effort only when supported and justified |

This table is a starting policy, not a universal mapping. Adjust for domain, failure cost, evidence, model evaluations, context length, tool reliability, and the user's cost/latency constraints.

## 3. Select models using evidence

Evaluate candidate models for:
1. Task-specific correctness and regression rate.
2. Tool calling, code editing, structured output, and instruction adherence.
3. Context capacity and long-context retrieval accuracy.
4. Reasoning reliability, uncertainty handling, and resistance to unsupported claims.
5. Latency, token use, provider cost, rate limits, and availability.
6. Privacy, retention, training policy, data residency, account eligibility, and permission scope.
7. Compatibility with the user's actual host, provider, tools, and configured effort controls.

Use the ai-system-evaluation skill to create comparable tasks and assess candidate model/effort combinations. Keep raw outputs and model/provider/version/configuration. Do not claim one model is best without task-relevant comparative evidence.

## 4. Set reasoning effort deliberately

- **Low:** straightforward, reversible, narrow work with deterministic verification.
- **Medium:** ordinary multi-step work with clear constraints and a testable result.
- **High:** ambiguity, multiple interacting components, complex diagnosis, material security or reliability concerns, and independent review.
- **Max:** reserve for unusually difficult or consequential reasoning where a verified host supports it and the additional cost/latency is justified.

If the host exposes no effort control, do not pretend one exists. Select a suitable model or decompose the task instead. Do not spend max effort on trivial tasks, and do not use low effort for consequential architecture or security decisions merely to save tokens.

## 5. Select specialist agents by work, not count

Use role separation only when it adds independent value:
- Planner: requirements, acceptance criteria, dependencies, and task sequencing.
- Architect: system boundaries, contracts, NFRs, and architecture trade-offs.
- Researcher: primary sources, current docs, compatibility, and provenance.
- Security reviewer: threat model, code/configuration review, and risk evidence.
- UX researcher/designer: user tasks, usability, accessibility, and design rationale.
- Implementer: one bounded write scope.
- QA/test engineer: deterministic verification and regression evidence.
- Independent reviewer: read-only challenge of the exact combined diff.

For high-risk work, use an independent reviewer with a different model/provider or clean context where practical. Record when independence is limited. A second agent using the same context is not automatically independent.

Use the smallest effective team. Keep review/research agents read-only. Parallelize only independent tasks with isolated write scopes, and size concurrency to the host, quota, memory, and coordination capacity.

## 6. Route by failure evidence

Escalate when repeated attempts show a reasoning, coding, context, or tool-use limitation. First check whether failure is actually caused by missing permissions, unavailable evidence, a broken environment, rate limits, or an incorrect task contract. A larger model cannot fix those blockers.

Use deterministic scripts and tests for repeatable checks. Do not ask an LLM to replace a compiler, scanner, test runner, or source-of-truth query.

## 7. Required routing note for substantial work

Record:
- Task class and risk.
- Selected workflow and skills.
- Model/provider/version and verified effort setting.
- Agent roles, model assignment, and independence limitations.
- Tool access and permission scope.
- Cost/latency/privacy constraints.
- Fallback/escalation criteria.
- Evaluation evidence or the fact that no comparative evaluation exists.
- Verification plan.

## Safety and privacy

Do not send secrets, private student data, or sensitive repository contents to a provider without explicit authorization and a suitable data-handling review. Respect provider age requirements and account terms. Never attempt to bypass model or service eligibility restrictions.
