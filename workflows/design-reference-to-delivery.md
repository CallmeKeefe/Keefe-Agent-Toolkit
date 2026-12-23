# Design Reference to Verified Delivery

Use this workflow for a meaningful product redesign or a new multi-screen experience.

## 1. Reconnaissance
- Read repository instructions and inspect current branch/status.
- Map routes, components, tokens, assets, dependencies, and current screenshots.
- Record constraints and accepted product decisions.

## 2. Research
- Delegate reference collection to a design researcher.
- Use official product/design-system sources and authorized reference libraries.
- Record URLs, access dates, inspected scope, licenses, and limitations.
- Include different references for information architecture, interaction patterns, visual direction, and motion where relevant.

## 3. Brief and options
- Define users, tasks, success criteria, non-goals, accessibility, and responsive constraints.
- Produce two or three genuinely distinct design directions.
- Compare and recommend one; ask the owner when a product-level decision is unresolved.

## 4. System
- Define semantic color, typography, spacing, layout, motion, and component tokens.
- Map existing components before creating new ones.
- Document interaction, loading, empty, error, and reduced-motion states.

## 5. Prototype a vertical slice
- Implement one representative journey and its responsive variants.
- Use original compositions and assets with clear provenance.
- Verify the design system works in real browser rendering.

## 6. Independent critique
- Ask a separate visual critic and accessibility reviewer to inspect screenshots and interactions.
- Record severity-ranked findings.
- Do not let the implementer grade its own work as the sole reviewer.

## 7. Iterate and verify
- Fix high-severity findings first.
- Run typecheck, lint, relevant unit/integration tests, and browser tests.
- Capture final screenshots at agreed viewport sizes.
- Recheck console, network failures, keyboard behavior, and reduced motion.

## 8. Handoff
- Update design brief, reference register, decisions, tasks, changelog, and AI usage.
- Report what was inspected, what was implemented, tests run, remaining defects, and decisions requiring owner approval.

## Approval boundaries
Research and local implementation may proceed within the approved scope. Do not publish, deploy, purchase, merge, change permissions, or perform destructive operations without explicit authorization.
