# Model Routing, Context, and Long-Term Memory

This guide defines a provider-neutral operating model. Exact model IDs, context limits, pricing, and commands change; verify current provider documentation before configuring them.

## Model tiers

| Alias | Use | Typical work |
|---|---|---|
| fast | Lowest-cost capable option | Formatting, small edits, summaries, routine questions |
| balanced | General-purpose quality and cost | Features, ordinary debugging, tests, bounded research |
| reasoning | Strongest suitable reasoning | Architecture, complex debugging, security review, ambiguous requirements |
| long-context | Large input capacity with adequate reasoning | Large document/codebase synthesis; use only when long input is necessary |

Aliases are labels, not model names. Configure the provider's actual model ID in local settings. Confirm tool calling, structured output, context capacity, rate limits, privacy terms, and cost before use.

### Escalation policy

1. Start with fast for routine tasks and balanced for ordinary coding.
2. Escalate when evidence shows repeated reasoning or tool-use failure.
3. Use reasoning for difficult multi-step decisions and independent review.
4. Use long-context only when relevant input cannot be retrieved selectively.
5. Do not switch models to compensate for missing access, stale evidence, unclear requirements, or a broken tool.
6. For consequential work, require tests and evidence regardless of model tier.

Do not treat benchmark rankings as universal. A model may be strong at code generation but weaker at tool calls, structured output, or a specific language.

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
