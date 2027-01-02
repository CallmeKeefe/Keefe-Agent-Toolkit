# Skill Evaluation Assets

This directory contains reusable evaluation templates. A template is not evidence that an evaluation has been run.

For each new or materially changed skill:
1. Create a task set with normal, edge, non-trigger, and adversarial cases.
2. Run baseline and skill-enabled conditions under comparable settings.
3. Inspect claims, citations, tool calls, safety, and task completion.
4. Record raw outputs, versions, dates, limitations, and reviewer.
5. Do not publish scores until the evaluation is complete.

Start with skill-evaluation-template.json and read docs/SKILL-EVALUATION.md.


## Proposed system-design and routing evaluation

- `system-design-and-model-routing-evaluation.json` covers architecture planning, security-before-refactor, task/model/effort routing, independent agent roles, routing evaluation, psychology-informed UX, untrusted repository content, and SHA-pinned repeat review.
- Status: proposed-not-run. It is a fixture, not benchmark evidence. Run baseline and treatment under identical host/model/tool conditions and record human review before publishing scores.
