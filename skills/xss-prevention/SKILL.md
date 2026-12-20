---
name: xss-prevention
description: Prevent and review reflected, stored, and DOM-based cross-site scripting through safe rendering, contextual encoding, sanitization, and browser security controls.
---

# Cross-Site Scripting Prevention

## Objective
Keep untrusted data from becoming executable browser content.

## Procedure
1. Trace untrusted data from forms, URLs, APIs, markdown, rich text, third-party content, and storage to every rendering sink.
2. Prefer framework-native templating with automatic escaping; avoid raw HTML insertion and unsafe DOM APIs.
3. Encode output for its exact context (HTML text, attribute, URL, JavaScript, CSS); do not treat one encoder as universal.
4. If rich HTML is a real requirement, use a maintained allowlist sanitizer with safe configuration and test it; do not write a custom sanitizer.
5. Validate URL schemes and destinations before rendering links, redirects, or media sources.
6. Review dangerous sinks, template escape hatches, markdown renderers, SVG, event attributes, and client-side navigation.
7. Apply a restrictive, nonce/hash-based Content Security Policy where feasible as defense in depth; do not use CSP as a substitute for safe rendering.
8. Add regression tests for stored, reflected, and DOM rendering paths using harmless test markers in an isolated environment.
9. Verify browser behavior and report paths not covered.

## Required output
Source-to-sink map; risky sinks and contexts; remediation; regression tests; CSP observations; residual risk.

## Guardrails
- Do not test third-party or production sites without authorization.
- Do not include executable payloads in public reports.
- Never recommend disabling escaping or broadening script sources as a shortcut.
- A passing CSP check does not prove absence of XSS.

## References
- OWASP XSS Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- OWASP Content Security Policy Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
