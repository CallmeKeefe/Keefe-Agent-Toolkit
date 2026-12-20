---
name: browser-automation-qa
description: Plan and execute safe browser-based UI tests with Playwright or browser developer tools, including responsive, accessibility, network, and regression checks.
---

# Browser Automation QA

## Objective
Use browser automation to verify real user journeys with reproducible evidence and bounded access.

## Procedure
1. Confirm the target application, authorized environment, routes, and acceptance criteria.
2. Choose the smallest suitable tool: existing test runner, Playwright CLI, Playwright MCP, or browser developer tools.
3. Use a dedicated test browser/profile and synthetic accounts/data.
4. Inspect existing tests and project conventions before creating new automation.
5. Test critical flows, validation, navigation, empty/error/loading states, keyboard use, and responsive widths.
6. Capture console errors, failed requests, screenshots, and traces where relevant.
7. Keep selectors resilient and assertions tied to user-visible behavior.
8. Separate emulated viewport tests from physical-device/browser tests.
9. Clean up test-created records only in the approved test environment.
10. Report exact browser/tool versions, routes, viewport, commands, artifacts, and limitations.

## Guardrails
- Do not access unrelated personal accounts, cookies, or authenticated tabs.
- Do not automate purchases, messages, publication, or destructive actions without specific approval.
- Do not use production user data for tests.
- Do not claim a physical-device test when only emulation was used.
- Do not bypass authentication or access controls.
