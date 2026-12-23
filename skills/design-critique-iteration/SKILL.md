---
name: design-critique-iteration
description: Critique and iteratively improve real interfaces using hierarchy, usability, accessibility, consistency, and rendered evidence.
---
# Design Critique and Iteration

## Procedure
1. Inspect the actual application and identify the target route, user task, viewport, and state.
2. Capture baseline screenshots at desktop, tablet, and mobile widths; inspect loading, empty, error, and populated states.
3. Evaluate information hierarchy, task clarity, navigation, content density, typography, spacing, alignment, contrast, affordances, feedback, and visual consistency.
4. Check keyboard flow, focus visibility, semantic structure, reduced motion, zoom/reflow, and WCAG 2.2 AA-relevant criteria.
5. Rank findings by user impact, frequency, severity, and confidence; attach screenshot/DOM evidence.
6. Propose the smallest coherent design changes and explain trade-offs.
7. Implement only within the approved scope; preserve established design tokens and component conventions.
8. Re-run the same viewports and flows; compare before/after evidence.
9. Report unresolved issues and any manual or physical-device checks not performed.

## Output
Prioritized findings, evidence, proposed changes, before/after comparison, regression results, and residual risks.

## Guardrails
Never declare a UI polished from build success alone. Do not invent screenshot results or claim physical-device coverage from emulation.
