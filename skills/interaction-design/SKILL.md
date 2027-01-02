---
name: interaction-design
description: Design accessible interaction patterns, cognitive-load-aware flows, states, feedback, navigation, and error recovery.
---

# Interaction Design

## Procedure

1. Identify the user goal, user expertise, context of use, and smallest complete journey.
2. Map entry points, decisions, actions, system responses, and exit paths.
3. Reduce avoidable cognitive load through clear grouping, plain language, recognition rather than recall, and progressive disclosure. Keep important choices, risks, and controls visible.
4. Apply relevant HCI principles as hypotheses: Gestalt grouping for relationships, Hick-Hyman for choice complexity, Fitts' law for target size/reachability, and clear mapping/feedback for action outcomes. Validate them in the actual context.
5. Specify default, hover, focus, pressed, loading, success, empty, error, disabled, offline, and permission-denied states where relevant.
6. Define feedback timing and language; make system status visible and explain consequences before consequential actions.
7. Prevent accidental destructive actions and provide undo or recovery where practical.
8. Design keyboard, touch, pointer, screen-reader, reduced-motion, localization, and zoom behavior.
9. Check consistency with platform conventions and the existing design system.
10. Prototype the riskiest interaction and test it with representative tasks.
11. Document edge cases and acceptance criteria before implementation.

## Output

Flow map · interaction/state table · cognitive load and discoverability rationale · accessibility notes · error/recovery behavior · testable acceptance criteria.

## Guardrails

Do not use motion, dark patterns, urgency, or hidden controls to pressure users. Do not hide material costs, risks, permissions, or data practices behind progressive disclosure. Do not rely on color alone. Do not claim an interaction works until tested in the target host and viewport.
