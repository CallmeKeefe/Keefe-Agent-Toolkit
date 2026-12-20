---
name: skill-evaluation
description: Measure whether an agent skill improves task quality, reliability, safety, and efficiency against a no-skill baseline using reproducible evaluation cases.
---

# Agent Skill Evaluation

## Objective
Establish whether a skill helps an agent perform its intended task without introducing regressions, unsupported claims, or unsafe actions.

## Procedure
1. Define the skill's purpose, intended host/model, users, non-goals, and expected output.
2. Create representative tasks before evaluating; include normal, edge, ambiguous, out-of-scope, and adversarial cases.
3. Run a baseline without the skill and a treatment with the skill under the same model, tools, context, temperature/settings, and environment where possible.
4. Use multiple trials for nondeterministic tasks and record sample size.
5. Score task success, correctness, evidence quality, instruction adherence, safety, completeness, and efficiency separately.
6. Inspect outputs against a reference answer or explicit rubric; do not let an LLM judge be the only evaluator.
7. Track hallucinations: unsupported factual claims, fabricated citations, incorrect source attribution, false test claims, and omitted uncertainty.
8. Check whether the skill causes over-triggering, conflicts with other skills, excessive context use, or unnecessary tool calls.
9. Record model/provider/version, skill revision, task set revision, run date, configuration, raw outputs, and evaluator.
10. Publish results with limitations; revise the skill and repeat after material changes.

## Required output
- Intended capability and evaluation scope.
- Test cases and expected behavior.
- Baseline and skill-enabled results.
- Per-dimension scores and representative failures.
- Hallucination and safety findings.
- Model/configuration and reproducibility record.
- Decision: improve, retain, revise, or retire.

## Guardrails
- Never invent scores, sample sizes, benchmarks, or test results.
- Do not compare runs with materially different conditions without disclosing the difference.
- Do not use a model's self-assessment as ground truth.
- Do not treat a high average as evidence that severe failures are acceptable.
- Preserve raw outputs and human-review notes where privacy permits.
