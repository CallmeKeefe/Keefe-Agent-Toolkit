---
name: portfolio-threat-model
description: Threat-model web, mobile, API, AI/LLM, worker, database, and CI/CD systems with safe red-team and blue-team validation.
---
# Portfolio Threat Model

Confirm ownership, target environment, approved window, rate limits, data boundaries, and stop conditions. Restrict active tests to local labs or explicitly authorized preview/staging; production testing is passive/read-only absent separate approval.

Inventory assets, identities, secrets, sensitive data, trust boundaries, entry points, privileged operations, third parties, build/deploy systems, and recovery paths. Model STRIDE and abuse cases for authentication/session lifecycle, authorization/tenant isolation, API validation, SSRF, injection, XSS, CSRF, CORS, uploads, webhooks, rate limits, database/RLS/rules, secrets, CI tokens, artifacts, LLM prompt injection/tool overreach/data leakage, and mobile deep links/storage/permissions/transport.

Use static review, dependency/secret scanners, SAST, DAST against previews, authorization regression tests, malformed-input tests, and isolated synthetic identities. Keep checks deterministic, bounded, logged, and reversible. Never run credential stuffing, phishing, persistence, lateral movement, denial of service, destructive fuzzing, or real-data exfiltration. Stop on unexpected exposure, degradation, user impact, or scope uncertainty.

Blue-team controls: least privilege, server-side authorization, secure sessions, input limits, safe encoding, durable rate limits, secure headers, secret isolation/rotation, dependency pinning, signed artifacts, audit logs, alerting, backup/restore drills, and incident runbooks. Findings include severity, preconditions, safe reproduction, component, evidence, remediation, regression test, detection, residual risk, and status. Separate hypothetical paths from validated vulnerabilities.
