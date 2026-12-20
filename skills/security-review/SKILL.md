---
name: security-review
description: Review application code, dependencies, configuration, credentials handling, permissions, and deployment workflows for security and privacy risks.
---

# Security Review

## Scope
Clarify whether this is a code review, dependency review, secret exposure investigation, configuration audit, or deployment review.

## Procedure
1. Identify assets, trust boundaries, sensitive data, and threat scenarios.
2. Inspect authentication, authorization, session handling, input validation, output encoding, storage, network calls, and logging.
3. Review dependencies and lockfiles; distinguish known advisories from unverified concerns.
4. Check for secrets in current files and, when authorized, repository history and branches.
5. Review CI/CD permissions, workflow triggers, third-party actions, and deployment secrets.
6. Check privacy/data minimization and whether external services receive user data.
7. Run appropriate safe scanners only when installed and authorized.
8. Prioritize findings by exploitability and impact.

## Boundaries
- Never print secret values in reports.
- Do not test systems without authorization.
- Do not rotate, revoke, delete, or change credentials without explicit approval.
- Do not perform destructive or intrusive tests.
- Do not claim a complete security audit from a limited source review.

## Report
Finding, severity, affected component, evidence, conditions, impact, remediation, and verification status.
