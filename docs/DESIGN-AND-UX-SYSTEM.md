# Design and UX Engineering Guide

This guide defines a practical, evidence-based method for building interfaces that users can understand, navigate, access, and trust. Visual polish is subordinate to task success, comprehension, and user welfare.

## Start with user intent

Before drawing screens or choosing a component library:
1. Identify the user, their goals, knowledge, abilities, and constraints.
2. Understand context: device, environment, task frequency, input method, language, and consequences of failure.
3. Define the outcome, baseline, and acceptance criteria.
4. Separate user evidence from assumptions and stakeholder preference.
5. Prioritize the smallest complete journey that solves the problem.

## Experience architecture

For each critical journey, document:
- Entry point and user goal.
- Information architecture and navigation.
- Primary and secondary actions.
- Decision points and validation.
- System feedback and state transitions.
- Empty, loading, error, offline, and permission-denied states.
- Recovery and exit paths.
- Sensitive or consequential actions, consent, reversibility, and data visibility.

## Cognitive and HCI principles

Use established principles to create testable hypotheses, not a checklist of visual tricks:

- **Cognitive Load Theory:** reduce avoidable working-memory burden. Chunk complex material, remove irrelevant detail, use clear language, and provide scaffolding appropriate to user expertise. Do not remove information users need to make an informed decision.
- **Recognition over recall and information scent:** make likely actions and available information discoverable. Keep important context visible and avoid requiring users to remember hidden commands or prior states.
- **Gestalt grouping:** proximity, similarity, and clear boundaries can communicate relationships among controls and content. Check that visual grouping matches the actual information architecture.
- **Hick-Hyman relationship:** unnecessary choices and ambiguity can increase decision time. Simplify only when choices are genuinely redundant; preserve options users need.
- **Fitts' law:** target size and distance can affect pointing time. Validate target size and reachability for the actual device, pointer/touch mode, and user population.
- **Feedback, mapping, and affordances:** communicate what actions do, what state the system is in, and what happened after an action.
- **Progressive disclosure:** reveal complexity when it becomes relevant while keeping essential risks, costs, permissions, privacy practices, and controls visible.

These principles describe tendencies observed under particular conditions, not universal equations for every interface. Treat them as design hypotheses and validate the outcome with representative users and tasks. Cite the relevant primary research or standard when a material design claim depends on it.

## Visual system

Use a semantic design-token layer for:
- Color and contrast.
- Typography and text hierarchy.
- Spacing, sizing, and layout.
- Borders, elevation, and focus indicators.
- Motion, animation purpose, and reduced-motion behavior.
- Responsive breakpoints, density, and content reflow.

Prefer consistent components and meaningful variants. Avoid one-off styles, speculative abstraction, and decorative complexity that competes with tasks.

## Accessibility baseline

Use WCAG 2.2 as a relevant baseline and inspect:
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

Automated tools identify some issues; they do not prove conformance. Document the success criteria, tools, manual checks, and known exceptions rather than claiming blanket compliance.

## UX quality signals

Use task success, time-on-task, error/recovery rate, comprehension, accessibility barriers, and qualitative feedback where measurement is appropriate and privacy-respecting. Report participant count, context, method, and limitations. Small samples can reveal usability problems but do not establish population-wide prevalence.

Do not invent metrics or optimize engagement at the expense of user welfare. Avoid dark patterns, deceptive urgency, hidden costs, coercive defaults, and manipulative choice architecture.

## Review priority

1. Can the user complete the main task?
2. Does the interface communicate what is happening and why?
3. Can users recover from mistakes?
4. Does the design support the relevant user abilities and contexts?
5. Does it work across devices and input methods?
6. Is it accessible, understandable, and privacy-respecting?
7. Is it performant and maintainable?
8. Is visual polish consistent with product purpose?

Use ux-research-usability, interaction-design, design-system-architecture, frontend-architecture, design-critique-iteration, and accessibility-audit together only when the task needs them.
