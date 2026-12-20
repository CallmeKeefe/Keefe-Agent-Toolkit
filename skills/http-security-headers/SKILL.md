---
name: http-security-headers
description: Audit and configure HTTP response security headers, Content Security Policy, cookie attributes, transport security, caching, and CORS for a web application.
---

# HTTP Security Headers

## Objective
Apply browser-facing security controls that match the application's architecture without breaking legitimate functionality.

## Procedure
1. Inspect headers on representative routes, redirects, errors, API responses, and static assets in each environment.
2. Review Content-Security-Policy directives, nonce/hash strategy, report-only rollout, frame-ancestors, and allowed resource origins.
3. Check Strict-Transport-Security only when HTTPS deployment and subdomain policy are understood; assess preload implications separately.
4. Verify X-Content-Type-Options, Referrer-Policy, Permissions-Policy, and frame protection (prefer CSP frame-ancestors; use X-Frame-Options where appropriate for compatibility).
5. Review cookie Secure, HttpOnly, SameSite, Path, Domain, and expiry attributes against authentication and cross-site flows.
6. Review CORS origins, methods, headers, credentials, and preflight behavior; do not reflect arbitrary Origin values.
7. Set Cache-Control appropriately for sensitive and user-specific responses.
8. Do not add obsolete or harmful headers such as X-XSS-Protection as a substitute for CSP.
9. Validate effective headers using automated checks and browser tests; record route coverage and environment differences.

## Required output
Header matrix by route/environment; missing or misconfigured controls; compatibility risks; verification evidence; remediation plan.

## Guardrails
- Do not copy a generic CSP that breaks the app or grants broad unsafe sources.
- Do not enable HSTS preload without explicit domain-owner approval and readiness review.
- Do not assume API JSON responses need every browser document header.
- Do not claim headers are active until observed in real HTTP responses.

## References
- OWASP HTTP Headers Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
- OWASP CSP Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
