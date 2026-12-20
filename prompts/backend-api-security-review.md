# Backend and API Security Review

Perform a defensive review of the authorized repository and test environment only.

## Scope
{{REPOSITORY_AND_SCOPE}}

## Review
- Authentication and session lifecycle
- Server-side authorization and object ownership
- Input validation, output encoding, and injection risks
- API contracts, rate limits, pagination, and error handling
- Secrets, logging, privacy, and data retention
- Database access, migrations, backups, and tenant isolation
- Dependencies, CI permissions, build provenance, and deployment boundaries
- Timeouts, retries, idempotency, and resilience

## Instructions
Inspect actual code and configuration. Do not exploit live systems or access production data. Do not print secrets. Distinguish confirmed vulnerabilities from hypotheses and missing controls.

## Output
Finding, severity, evidence, impact, remediation, validation test, and residual risk. Include files/lines and exact commands where possible. Never claim a clean bill of health from a limited review.
