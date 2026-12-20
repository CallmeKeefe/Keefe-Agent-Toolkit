---
name: code-review
description: Independently review a code change, pull request, or commit for correctness, regressions, security, maintainability, accessibility, and test coverage.
---

# Independent Code Review

## Review method
1. Read the task/spec and identify intended behavior.
2. Inspect the base and changed code; understand surrounding call sites.
3. Trace important data and control flows.
4. Check correctness, edge cases, error handling, security, privacy, accessibility, performance, and backwards compatibility.
5. Inspect tests and determine whether they prove the changed behavior.
6. Run safe checks where possible.
7. Report only actionable findings, ordered by severity.

## Finding format
- Severity: Critical / High / Medium / Low.
- File and line or precise location.
- Condition required to trigger the issue.
- Impact.
- Evidence and a concrete remediation.

## Review rules
- Do not invent findings.
- Do not approve based on style preferences alone.
- Distinguish confirmed defects from questions and suggestions.
- If no issues are found, state review scope and tests not run.
- Do not modify code while performing a read-only review unless explicitly asked.
