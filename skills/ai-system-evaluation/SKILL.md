---
name: ai-system-evaluation
description: Evaluate AI features using representative datasets, task-specific metrics, human review, safety checks, and reproducible model/version records.
---

# AI System Evaluation

## Objective
Measure whether an AI feature meets its intended task and safety requirements under realistic conditions.

## Procedure
1. Define intended use, users, non-goals, failure consequences, and evaluation questions.
2. Build a representative, permissioned evaluation set; document sampling and known coverage gaps.
3. Establish baselines, including a non-AI or simpler alternative where practical.
4. Select task-specific metrics and human-review rubrics; avoid relying on one aggregate score.
5. Test normal, ambiguous, adversarial, out-of-scope, and failure inputs.
6. Evaluate factuality, citation fidelity, uncertainty calibration, privacy, bias, accessibility, and refusal behavior as relevant.
7. Record model/provider/version, prompt/configuration, retrieval corpus, parameters, and evaluation date.
8. Analyze failures by category and severity; inspect examples rather than only averages.
9. Define release thresholds, monitoring, rollback, and re-evaluation triggers.
10. Report limitations and unresolved risks.

## Required output
- Intended use and evaluation scope.
- Dataset provenance and limitations.
- Metrics, rubric, and baseline.
- Model/configuration record.
- Results, failure examples, and risk assessment.
- Release decision and follow-up plan.

## Guardrails
- Do not claim an AI system is safe, unbiased, or reliable based on a small test set.
- Do not expose personal or sensitive data in evaluation examples.
- Do not fabricate benchmark results or citations.
- Do not treat model confidence or fluent wording as proof of correctness.
