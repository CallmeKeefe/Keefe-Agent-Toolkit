---
name: responsive-mobile-qa
description: Audit a web application's responsive layout and interactions across mobile, tablet, and desktop breakpoints. Use for UI/UX reviews, visual regressions, touch usability, and mobile browser testing.
---

# Responsive and Mobile QA

## Procedure
1. Confirm target routes, user flows, framework, and available browser/device tools.
2. Inspect the design system and existing responsive breakpoints.
3. Test representative widths, including narrow phone, common phone, tablet, and desktop.
4. Capture screenshots of initial, interactive, error, and scrolled states.
5. Check overflow, clipping, navigation, forms, dialogs, keyboard behavior, touch targets, focus, typography, media, and reduced motion.
6. Run accessibility checks available in the project.
7. If a physical device is available, test critical flows there and record its model/browser.
8. Separate actual device testing from viewport/device emulation.
9. Report reproducible defects with route, viewport/device, steps, evidence, and severity.

## Resource constraints
Use one browser session and low concurrency on modest hardware. Do not launch an emulator unless required and approved.

## Output
- Tested routes and environments.
- Viewports/devices actually tested.
- Screenshots or artifacts produced.
- Findings by severity.
- Untested devices and limitations.
- Suggested fixes, without editing unless requested.
