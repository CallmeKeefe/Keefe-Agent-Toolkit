# Model Routing, Context, and Long-Term Memory

This guide defines a provider-neutral operating model. Exact model IDs, context limits, pricing, and commands change; verify current provider documentation before configuring them.

## Separate model, effort, role, tools, and workflow

- **Model** is the inference model/provider ID.
- **Reasoning effort** is the inference budget supported by the provider/host.
- **Agent role** defines responsibility and output contract; it does not prove a separate model or context.
- **Tools** are actual capabilities exposed and authorized by the host.
- **Workflow** is the ordered process, checks, and approval gates.

Do not treat these as interchangeable. Verify actual host support rather than inferring from an agent name or UI label.

## Model tiers

| Alias | Use | Typical work |
|---|---|---|
| fast | Lowest-cost capable option | Formatting, small edits, summaries, routine questions |
| balanced | General-purpose quality and cost | Features, ordinary debugging, tests, bounded research |
| reasoning | Strongest suitable reasoning | Architecture, complex debugging, security review, ambiguous requirements |
| long-context | Large input capacity with adequate reasoning | Large document/codebase synthesis; use only when long input is necessary |

Aliases are labels, not model names. Configure the provider's actual model ID in local settings. Confirm tool calling, structured output, context capacity, rate limits, privacy terms, and cost before use.

## Reasoning effort policy

| Effort | Use when | Guardrail |
|---|---|---|
| Low | Straightforward, narrow, reversible work with deterministic verification | Do not use for consequential architecture/security decisions |
| Medium | Ordinary multi-step work with clear requirements and testable outputs | Escalate when evidence shows reasoning/tool failures |
| High | Cross-module design, difficult debugging, material security/reliability concerns, independent review | Verify host support and keep evidence-based checks |
| Max | Unusually difficult or consequential reasoning where the host supports it | Use sparingly; justify cost/latency and do not pretend unsupported effort exists |

The effort mapping is a policy starting point, not a universal model benchmark. Select the least expensive configuration that meets the risk-adjusted acceptance criteria.

## Escalation policy

1. Start with fast/low for routine tasks, balanced/medium for standard work.
2. Use a strong reasoning-capable model with high effort for complex or high-risk tasks where supported.
3. Reserve max effort for unusually consequential work only when a real host control exists and added cost/latency is justified.
4. Escalate when evidence shows repeated reasoning, context, or tool-use failure.
5. First check whether the issue is missing permissions, unavailable evidence, unclear requirements, broken environment, or rate limits; a larger model cannot fix these.
6. For consequential work, require tests, independent review, and evidence regardless of model tier.
7. Do not switch models to compensate for stale evidence or a missing tool.

Do not treat benchmark rankings as universal. A model may be strong at code generation but weaker at tool calls, structured output, or a specific language.

## Agent and provider routing

- Select a workflow first, then the smallest set of useful specialist roles.
- Use planner/architect before substantial system changes, security reviewer before and after security-sensitive changes, UX/accessibility reviewers for user-facing flows, AI evaluators for AI behavior, implementers for bounded write scopes, and QA for reproducible verification.
- For high-risk reviews, prefer a separate provider/model or clean context where practical; document if true independence is unavailable.
- Keep review/research roles read-only and separate parallel writers by worktree and file ownership.
- Size concurrency to actual host limits, quota, local CPU/RAM, and coordination cost.
- Compare model/effort choices with the same task set through ai-system-evaluation before claiming one is best.

## Context engineering

Keep always-loaded instructions short. Put infrequent procedures in skills. Put path-specific conventions in scoped rules. Use subagents for broad reads that do not need to occupy the main context. Use hooks for deterministic checks rather than asking the model to remember them.

Preferred loading order:
1. Short global rules.
2. Project index and current task.
3. One or two relevant skills.
4. Only the files and tool outputs required for the next decision.
5. Additional references on demand.

Avoid loading every skill, every MCP schema, and every project document at session start.

## Durable memory

For projects with work spanning sessions, use:
- PROJECT.md: stable project map and commands.
- DECISIONS.md: accepted decisions and rationale.
- TASKS.md: current priorities and blockers.
- HANDOFF.md: resumable task state.
- SOURCES.md: source register and evidence.
- CHANGELOG.md: shipped changes.

Keep each file small and update it when reality changes. Store no credentials or unnecessary personal data. Distinguish confirmed facts, assumptions, and open questions.

## Compaction and handoff

Use the host's own context indicator and documented compaction mechanism. There is no universal threshold that works across models and hosts.

Before compaction, preserve the goal, acceptance criteria, decisions, constraints, files changed, exact verification results, branch/commit/PR state, blockers, risks, and next action. Remove repetitive narration and tool output that can be fetched again.

After compaction, re-check repository state and durable memory. Never treat the summary as proof that tests passed or a change was merged.

## Claude Code notes

Claude Code supports different instruction surfaces: CLAUDE.md, rules, skills, subagents, hooks, output styles, and plugins. Their loading and compaction behavior differs by version. Prefer short CLAUDE.md files and on-demand skills; consult the official docs linked below before relying on a specific command or behavior.

- [Claude Code: how it works](https://code.claude.com/docs/en/how-claude-code-works)
- [Claude Code: features overview](https://code.claude.com/docs/en/features-overview)
- [Claude Code: context window](https://code.claude.com/docs/en/context)
- [Anthropic: context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
