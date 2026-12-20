---
name: frontend-design-review
description: Review frontend visual hierarchy, interaction design, responsive behavior, consistency, accessibility, and implementation quality against product goals.
---

# Frontend Design Review

## Objective
Evaluate whether an interface is clear, coherent, accessible, and effective for its intended users.

## Procedure
1. Identify the user, task, primary action, product tone, and design constraints.
2. Inspect the actual running interface at representative routes and states when available.
3. Review information hierarchy, typography, spacing, alignment, color, density, and visual consistency.
4. Evaluate interaction affordances, feedback, loading, empty, error, and success states.
5. Check responsive layouts, touch targets, keyboard behavior, focus, reduced motion, and zoom.
6. Compare components against existing design tokens and patterns before proposing new ones.
7. Identify decorative elements that compete with task completion or reduce clarity.
8. Rank findings by task impact and severity; include screenshots or reproducible steps when available.
9. Propose minimal, coherent improvements and define how to verify them.

## Required output
- Routes, viewport sizes, and states inspected.
- Findings with evidence, impact, and recommended change.
- Accessibility and responsive observations.
- Design-system inconsistencies.
- What could not be inspected or tested.

## Guardrails
- Do not claim visual inspection if only source code was read.
- Do not invent screenshot evidence.
- Do not redesign the entire product when a focused fix is sufficient.
- Do not treat subjective taste as an accessibility or usability defect without explaining the user impact.
