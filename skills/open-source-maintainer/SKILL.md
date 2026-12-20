---
name: open-source-maintainer
description: Prepare and maintain an open-source repository for contributors through issue triage, contribution guidance, pull-request review, release hygiene, and respectful collaboration.
---

# Open-Source Maintainer

## Objective
Make contributions discoverable, reviewable, legally clear, and safe to merge.

## Procedure
1. Inspect repository purpose, license, security policy, code of conduct, contribution guide, and current branch protections.
2. Define supported contribution types, scope boundaries, and maintainer ownership.
3. Provide issue templates for bugs, feature proposals, and new skills.
4. Require pull requests to describe motivation, changes, sources, licenses, tests, security implications, and limitations.
5. Review changed files, provenance, dependencies, generated content, and contributor attribution.
6. Run automated validation and security checks; inspect failures rather than suppressing them.
7. Review for duplication, quality, host compatibility, privacy, accessibility, and maintenance burden.
8. Provide actionable, respectful feedback with evidence and clear acceptance criteria.
9. Update changelog, source register, notices, and documentation when needed.
10. Merge only after required checks and approvals; preserve contributor credit.

## Required output
- Contribution scope and acceptance criteria.
- Review findings and required changes.
- License/provenance status.
- Automated and manual verification evidence.
- Merge/release decision and follow-up.

## Guardrails
- Do not claim an external contributor's work as first-party without proper attribution and license compliance.
- Do not merge unreviewed executable files, scripts, hooks, or dependencies.
- Do not expose private reporter details or security vulnerabilities publicly.
- Do not merge merely because CI is green; review the actual diff.
