---
name: evidence-first-research
description: Research technical tools, libraries, APIs, repositories, licenses, compatibility, or factual questions. Use when comparing options, making claims about current tools, or investigating an unfamiliar topic.
---

# Evidence-First Research

## Objective
Produce a traceable answer without inventing facts or presenting assumptions as verified.

## Procedure
1. Restate the decision or question and define scope.
2. Identify which facts are time-sensitive.
3. Search primary sources first: official docs, source repository, release notes, license, security policy.
4. Record source URL, date checked, and the exact claim each source supports.
5. Distinguish current behavior from planned, experimental, deprecated, or unverified behavior.
6. Check important claims against a second source when practical.
7. Identify contradictions, missing evidence, and version-specific caveats.
8. Present the result with statuses: Verified, Inferred, Assumption, Recommendation, Unknown.

## License review
- Inspect the exact upstream `LICENSE` file and any nested licenses.
- Do not infer permission from a repository being public.
- Do not copy files if the license is missing, ambiguous, or incompatible.
- Preserve copyright, license, NOTICE, and modification notices when redistribution is permitted.
- When in doubt, link to upstream and write an original procedure instead.

## Output contract
- Executive conclusion.
- Comparison table with evidence and caveats.
- Sources and checked dates.
- Explicit unknowns.
- Recommended next action.

## Stop conditions
Stop and report uncertainty if primary sources are inaccessible, contradictory, or insufficient. Never invent a citation, version, license, benchmark, or star count.
