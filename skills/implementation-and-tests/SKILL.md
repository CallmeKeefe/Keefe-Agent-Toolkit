---
name: implementation-and-tests
description: Implement an approved software change using small, testable steps, project conventions, and relevant automated checks. Use after requirements and design are approved.
---

# Implementation and Tests

## Before editing
- Confirm the approved scope and acceptance criteria.
- Re-check branch and working-tree state.
- Read relevant files and existing tests.
- Identify the smallest coherent change.

## During implementation
1. Prefer the existing architecture and conventions.
2. Make focused changes; avoid unrelated cleanup.
3. Add or update tests alongside behavior changes.
4. Avoid unnecessary dependencies and configuration churn.
5. Keep secrets, real personal data, and environment-specific values out of source.
6. Stop if requirements conflict with the approved design or a new consequential decision is needed.

## Verification
- Run the narrowest relevant test first.
- Run broader checks when practical.
- Record exact commands and outcomes.
- Inspect the final diff for unintended changes.
- Report skipped tests and environmental limitations.

## Completion report
Summarize changed files, behavior, tests run, tests not run, risks, and remaining work. Never claim success based only on code generation.
