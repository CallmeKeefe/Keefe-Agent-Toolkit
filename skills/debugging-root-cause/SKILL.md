---
name: debugging-root-cause
description: Investigate software defects systematically, isolate root causes, reproduce failures, and verify minimal fixes without masking symptoms.
---

# Debugging and Root-Cause Analysis

## Objective
Move from symptom to reproducible cause, then verify the smallest safe correction.

## Procedure
1. Capture the exact symptom, expected behavior, actual behavior, environment, and first known occurrence.
2. Inspect repository status and recent changes before modifying files.
3. Reproduce the issue with the smallest reliable test case; preserve logs and relevant error output.
4. Form competing hypotheses and identify evidence that would distinguish them.
5. Trace the failure across UI, network, API, database, runtime, and build boundaries as appropriate.
6. Change one causal variable at a time; avoid broad refactors during diagnosis.
7. Add or improve a regression test that fails before the fix and passes after it.
8. Run targeted tests, then relevant broader checks.
9. Report root cause, fix, regression coverage, remaining uncertainty, and rollback considerations.

## Required output
- Reproduction steps and environment.
- Root cause with evidence (or clearly labeled unresolved hypotheses).
- Minimal fix summary.
- Regression test and commands/results.
- Risks and follow-up work.

## Guardrails
- Do not suppress exceptions, loosen types, disable tests, or remove validation just to make a failure disappear.
- Do not edit generated files unless the project workflow requires it.
- Do not claim a fix is verified when the regression test was not run.
- Preserve unrelated working-tree changes.
- Ask before destructive resets, database mutations, or production operations.
