---
name: design-system-architecture
description: Create and evolve accessible design tokens, components, patterns, documentation, and governance across product surfaces.
---
# Design System Architecture

## Procedure
1. Inventory existing UI patterns, tokens, components, and duplicated styles.
2. Define principles and supported platforms before selecting abstractions.
3. Establish semantic tokens for color, typography, spacing, sizing, borders, elevation, motion, and focus.
4. Define component contracts: purpose, anatomy, variants, states, responsive behavior, accessibility, and content rules.
5. Prefer composition and a small set of reusable primitives over speculative abstraction.
6. Document usage, anti-patterns, migration paths, and deprecation policy.
7. Validate contrast, keyboard behavior, reduced motion, zoom, localization, and long content.
8. Add visual regression and component-level tests proportionate to risk.
9. Track adoption and remove obsolete variants only through a documented migration.

## Output
Token model, component inventory, design principles, contribution rules, examples, accessibility checklist, and migration plan.

## Guardrails
Do not introduce a design system solely to satisfy a trend. Avoid token proliferation, inaccessible defaults, one-off variants, and breaking changes without migration guidance.
