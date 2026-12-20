# Design and UX Engineering Guide

This guide defines a practical review system for building software that users can understand, navigate, and trust.

## Start with user intent

Before drawing screens or choosing a component library:
1. Identify the user and the task they need to complete.
2. Understand the context: device, environment, frequency, constraints, and consequences of failure.
3. Define the outcome and acceptance criteria.
4. Separate user evidence from assumptions.
5. Prioritize the smallest flow that solves the problem.

## Experience architecture

For each critical journey, document:
- Entry point and user goal.
- Information architecture and navigation.
- Primary and secondary actions.
- Decision points and validation.
- System feedback and state transitions.
- Empty, loading, error, offline, and permission-denied states.
- Recovery and exit paths.

## Visual system

Use a semantic design-token layer for:
- Color and contrast.
- Typography and text hierarchy.
- Spacing, sizing, and layout.
- Borders, elevation, and focus indicators.
- Motion and reduced-motion behavior.
- Responsive breakpoints and density.

Prefer consistent components and meaningful variants. Avoid one-off styles and unnecessary abstractions.

## Accessibility baseline

- Semantic HTML and programmatic names.
- Full keyboard access and visible focus.
- Correct focus order and management.
- Sufficient text and non-text contrast.
- No color-only status communication.
- Reduced-motion support.
- Zoom and text resizing without content loss.
- Touch targets and pointer alternatives.
- Clear labels, instructions, and error identification.
- Manual assistive-technology review for critical journeys.

Automated tools identify some issues; they do not prove conformance.

## UX quality signals

Use task success, time-on-task, error/recovery rate, comprehension, support requests, and qualitative feedback where measurement is appropriate and privacy-respecting. Do not invent metrics or optimize engagement at the expense of user welfare.

## Review priority

1. Can the user complete the main task?
2. Does the interface communicate what is happening?
3. Can users recover from mistakes?
4. Does it work across devices and input methods?
5. Is it accessible and understandable?
6. Is it fast and maintainable?
7. Is the visual polish consistent with the product's purpose?

Use the `ux-research-usability`, `interaction-design`, `design-system-architecture`, `frontend-architecture`, and `accessibility-audit` skills together only when the task needs them.
