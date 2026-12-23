---
name: design-system-audit
description: Audit design tokens, components, variants, documentation, accessibility, and adoption consistency across an application.
---
# Design System Audit

## Procedure
1. Inventory tokens, themes, typography, spacing, colors, radii, elevation, motion, icons, and breakpoints.
2. Inventory shared components, variants, states, usage sites, and duplicated one-off patterns.
3. Trace token usage and identify hard-coded values, conflicting semantic meanings, and inaccessible combinations.
4. Verify component behavior across hover, focus, active, disabled, loading, empty, error, and responsive states.
5. Check semantic HTML, keyboard behavior, contrast, reduced motion, and naming consistency.
6. Separate genuine system gaps from intentional product-specific exceptions.
7. Propose a migration plan ordered by impact and dependency; avoid broad visual rewrites without approval.
8. Add representative visual and interaction regression coverage.
9. Document token/component ownership, contribution rules, and deprecation policy.

## Required output
Inventory, consistency findings, accessibility risks, token/component proposals, migration plan, and regression evidence.

## Guardrails
Do not introduce a new design system when an adequate one exists. Avoid changing every component at once. Do not treat a token inventory as proof of accessibility.
