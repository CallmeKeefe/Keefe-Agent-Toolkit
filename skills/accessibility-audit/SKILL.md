---
name: accessibility-audit
description: Audit web interfaces for accessibility barriers using semantic, keyboard, screen-reader, contrast, motion, and automated checks. Use for accessibility reviews or release readiness.
---

# Accessibility Audit

## Objective
Find user-impacting barriers and provide reproducible fixes. Do not claim conformance from an automated scan alone.

## Procedure
1. Establish scope: routes, key journeys, supported browsers, assistive technologies, and applicable standard/version.
2. Inspect semantic structure: landmarks, heading order, accessible names, labels, descriptions, native controls, and meaningful alt text.
3. Test keyboard use: logical focus order, visible focus, no keyboard traps, skip navigation, dialogs, menus, and escape behavior.
4. Inspect dynamic behavior: status announcements, validation errors, loading states, focus management, and reduced-motion preferences.
5. Check visual access: text and non-text contrast, zoom/reflow, text resizing, target size, spacing, and color-independent status.
6. Run automated checks with an approved tool (for example axe-core or Lighthouse) and record tool/version and scope.
7. Manually verify critical flows with keyboard and, when available, a screen reader.
8. Prioritize findings by affected journey, severity, frequency, and a concrete reproduction path.

## Required output
- Scope and environment.
- Findings with route, element, steps, impact, evidence, and recommended fix.
- Automated checks and their limitations.
- Manual checks performed and not performed.
- Retest results.

## Guardrails
- Never label a product WCAG-conformant solely because an automated scan passed.
- Do not invent screen-reader results.
- Avoid relying on color, hover, or pointer-only interaction.
- Preserve user content and existing behavior when proposing fixes.
- Ask before changing shared design tokens or broad component APIs.

## References
Use current W3C WAI guidance and the applicable WCAG version. Verify the target conformance level with the project owner.
