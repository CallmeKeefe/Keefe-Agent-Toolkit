---
name: api-security-review
description: Review REST, GraphQL, webhook, and service APIs for authentication, authorization, validation, rate limiting, data exposure, and secure error handling.
---

# API Security Review

## Objective
Assess API security at the server boundary, including machine-to-machine and browser-facing interfaces.

## Procedure
1. Inventory endpoints, methods, schemas, identities, scopes, data classifications, and external integrations.
2. Verify authentication for protected operations and server-side authorization for every resource/action.
3. Validate request schemas, types, sizes, content types, pagination, and business invariants.
4. Review object-level and function-level access controls, tenant isolation, mass assignment, and excessive data exposure.
5. Check rate limits, quotas, timeouts, replay/idempotency controls, and abuse handling.
6. Review CORS, CSRF, TLS, webhook signature verification, timestamp/replay windows, and secret rotation.
7. Ensure errors do not expose stack traces, credentials, internal identifiers, or sensitive records.
8. Review logging for useful security events without tokens, passwords, or unnecessary personal data.
9. Test with synthetic accounts and data across anonymous, normal, privileged, and cross-tenant cases.
10. Report endpoint coverage and untested paths.

## Required output
Endpoint inventory; identity/permission matrix; findings; test evidence; data exposure review; residual risks.

## Guardrails
- Test only authorized environments and test accounts.
- Do not fuzz or stress production endpoints.
- Do not disclose API keys, webhook secrets, or personal data.
- Do not claim full API coverage from OpenAPI documentation alone.

## References
- OWASP API Security Project: https://owasp.org/www-project-api-security/
- OWASP Top 10 A01: https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/
