---
name: design-critique-iteration
description: Critique and iteratively improve real interfaces using user goals, cognitive principles, accessibility, consistency, and rendered evidence.
---
# Design Critique and Iteration

## Procedure
1. Inspect the actual application and identify the target route, user task, viewport, user context, and state.
2. Capture baseline screenshots at representative desktop, tablet, and mobile widths; inspect loading, empty, error, and populated states.
3. Evaluate information hierarchy, task clarity, navigation, content density, typography, spacing, alignment, contrast, affordances, feedback, and visual consistency.
4. Form context-specific hypotheses using cognitive load, recognition over recall, information scent, Gestalt grouping, Hick-Hyman choice complexity, Fitts' target size/reachability, feedback/mapping, and progressive disclosure. Explain the user problem each principle may address; do not use formulas as universal rules.
5. Check keyboard flow, focus visibility, semantic structure, reduced motion, zoom/reflow, touch targets, and WCAG 2.2 AA-relevant criteria.
6. Rank findings by user impact, frequency, severity, confidence, and accessibility impact; attach screenshot/DOM/task evidence.
7. Propose the smallest coherent design changes and explain trade-offs. Do not optimize engagement metrics at the expense of task success or user welfare.
8. Implement only within the approved scope; preserve established design tokens and component conventions.
9. Re-run the same tasks and viewports; compare before/after evidence and obtain user feedback when feasible.
10. Report unresolved issues and any manual or physical-device checks not performed.

## Output
Prioritized findings, observed evidence, theory-informed hypotheses, proposed changes, before/after comparison, regression results, and residual risks.

## Guardrails
Never declare a UI polished from build success alone. Do not invent screenshot or research evidence. Do not claim physical-device coverage from emulation. Do not apply psychological principles as manipulative dark patterns.
