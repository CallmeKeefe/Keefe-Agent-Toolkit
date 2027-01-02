---
name: ai-system-evaluation
description: Evaluate AI behavior, safety, model choices, routing policies, and effort settings using representative tasks and reproducible evidence.
---

# AI System Evaluation

## Objective

Measure whether an AI feature, model, agent, or routing policy meets its intended task, quality, safety, privacy, and operational requirements under realistic conditions.

## Procedure

1. Define intended use, users, non-goals, failure consequences, evaluation questions, and release scope.
2. Build a representative, permissioned evaluation set. Include ordinary, edge, ambiguous, out-of-scope, adversarial, and failure cases. Document sampling and coverage gaps.
3. Establish a baseline, including a non-AI or simpler alternative where practical.
4. Select task-specific metrics and human-review rubrics. Keep correctness, completeness, evidence quality, instruction adherence, safety, calibration, latency, cost, and efficiency separate rather than hiding trade-offs in one score.
5. Evaluate factuality, citation fidelity, uncertainty calibration, privacy, bias, accessibility, refusal behavior, prompt-injection resistance, and tool-call safety where relevant.
6. For model or agent routing, compare candidate model/provider/version, reasoning-effort setting, role prompt, tool permissions, and context configuration on the same task set. Measure routing accuracy, task success, escalation quality, unnecessary escalation, cost, latency, and failure severity.
7. Record model/provider/version, host and agent version, prompt/configuration revision, retrieval corpus, parameters, tools, permissions, evaluation date, and environment.
8. Inspect individual failures and disagreement categories; do not rely only on aggregate scores or an LLM judge.
9. Define risk-based release thresholds, critical-failure blocking rules, monitoring, rollback, and re-evaluation triggers.
10. Re-run affected evaluations after material changes to model, prompt, routing policy, tools, data, retrieval, or safety controls.
11. Publish results with sample size, confidence limitations, representative examples, and unresolved risks.

## Required output

- Intended use, risk class, evaluation scope, and non-goals.
- Dataset provenance, sampling method, privacy controls, and coverage limitations.
- Baseline and treatment configurations.
- Metrics, scoring rubric, human-review protocol, and release thresholds.
- Model/agent/provider/effort/tool configuration record.
- Results by metric, routing decision, and failure severity.
- Raw or privacy-safe trace references, failure analysis, and reproducibility details.
- Release decision, monitoring plan, and re-evaluation triggers.

## Guardrails

- Do not claim an AI system is safe, unbiased, reliable, or production-ready from a small test set.
- Do not publish model rankings without comparable, task-relevant trials and transparent conditions.
- Do not expose personal or sensitive data in evaluation examples or traces.
- Do not fabricate benchmark results, sample sizes, citations, or tool-call outcomes.
- Do not treat model confidence, fluent wording, or a model-generated self-score as proof of correctness.
- Keep high-severity failures visible even when average scores are high.
