---
name: authentication-session-security
description: Design and review secure login, password handling, MFA, account recovery, session lifecycle, and authentication abuse controls.
---

# Authentication and Session Security

## Objective
Review identity proofing, authentication, credential storage, recovery, and session lifecycle without inventing requirements or replacing a vetted identity provider casually.

## Procedure
1. Identify user types, authentication methods, trust boundaries, sensitive actions, and account-recovery paths.
2. Prefer maintained framework or identity-provider primitives over custom authentication.
3. Verify passwords are never stored or logged in plaintext; use adaptive password hashing (prefer Argon2id where supported) with unique salts and parameters benchmarked for the deployment.
4. Review MFA/passkeys options, enrollment, recovery, step-up authentication, and secure fallback paths.
5. Check login, registration, reset, verification, and recovery for rate limits, enumeration resistance, abuse monitoring, and safe error handling.
6. Review session ID entropy, rotation after authentication/privilege changes, expiry, revocation, logout invalidation, cookie flags, CSRF defenses, and concurrent-session policy.
7. Review secrets, reset tokens, verification links, and one-time codes for short lifetimes, single use, safe storage, and redaction.
8. Test normal, expired, revoked, replayed, unauthenticated, and privilege-change paths using test accounts.
9. Document provider-specific assumptions, residual risks, and owner decisions.

## Required output
Authentication flow map; findings with severity/evidence; configuration and test evidence; unresolved provider decisions; remediation plan.

## Guardrails
- Never request, print, store, or commit real credentials or session tokens.
- Do not build custom cryptography or password hashing.
- Do not weaken MFA, rate limits, session protections, or recovery checks to make tests pass.
- Test only owned systems and non-production test accounts.
- Do not claim authentication is secure from a UI-only review.

## References
- OWASP Authentication Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP Password Storage Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- OWASP Session Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
