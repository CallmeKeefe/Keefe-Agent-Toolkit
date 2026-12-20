---
name: interaction-design
description: Design clear, accessible interaction patterns, states, feedback, navigation, and error recovery for digital products.
---
# Interaction Design

## Procedure
1. Identify the user goal and the smallest complete journey.
2. Map entry points, decisions, actions, system responses, and exit paths.
3. Specify default, hover, focus, pressed, loading, success, empty, error, disabled, offline, and permission-denied states where relevant.
4. Define feedback timing and language; make system status visible.
5. Prevent accidental destructive actions and provide undo or recovery where practical.
6. Design keyboard, touch, pointer, screen-reader, reduced-motion, and zoom behavior.
7. Check consistency with platform conventions and the existing design system.
8. Prototype the riskiest interaction and test it with representative tasks.
9. Document edge cases and acceptance criteria before implementation.

## Output
Flow map, interaction/state table, accessibility notes, error/recovery behavior, and testable acceptance criteria.

## Guardrails
Do not use motion, dark patterns, urgency, or hidden controls to pressure users. Do not rely on color alone. Do not claim an interaction works until tested in the target host and viewport.
