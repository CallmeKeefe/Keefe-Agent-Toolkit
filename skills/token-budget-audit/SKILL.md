---
name: token-budget-audit
description: Diagnose and reduce agent token usage across prompts, memory, tools, outputs, repeated reads, and model selection without sacrificing correctness. Use when asked to reduce cost, context bloat, or agent verbosity.
---

# Token budget audit

Optimize total task cost and success, not the shortest response.

## Measure the main sinks

Inspect available usage data for repeated system/project instructions, oversized always-loaded memory, duplicated skill descriptions and invoked skill bodies, large tool schemas and outputs, repeated file reads/searches, unnecessary agent fan-out, verbose narration, unnecessary retries, model mismatch, cache misses, and uncached stable prefixes where telemetry exposes them.

Do not claim savings without a before/after measurement.

## Fix in this order

1. Remove duplicate or stale instructions.
2. Move infrequent reference material from always-on prompts into on-demand skills.
3. Split large skills into concise entry instructions plus linked references.
4. Use bounded search and tool output; fetch only relevant file ranges.
5. Delegate broad reads to isolated agents and return short evidence-backed summaries.
6. Reuse fetched artifacts unless their source changed.
7. Use a smaller model for routine tasks only when tool use and quality remain adequate.
8. Use provider caching or compaction only when supported and measured.
9. Shorten user-facing narration, but preserve exact code, commands, errors, warnings, and reasoning needed for decisions.

Never compress away negations, safety constraints, approval gates, exact identifiers, units, error details, test results, or uncertainty. Do not truncate tool output blindly when it may contain evidence or security issues.

Report baseline, changes, measured after-state, task success/quality check, and trade-offs. If no token telemetry exists, label the result qualitative, not measured.
