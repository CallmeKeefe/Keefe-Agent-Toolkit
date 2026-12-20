---
name: api-integration-review
description: Design or review third-party API integrations for authentication, authorization, data minimization, reliability, rate limits, error handling, and safe secret management.
---

# API Integration Review

## Objective
Make external service integrations predictable, secure, maintainable, and explicit about data leaving the application.

## Procedure
1. Identify the service, official API documentation, API version, account tier, and intended operations.
2. Map data flow: user input, application server, provider, logs, storage, and downstream processors.
3. Define authentication and authorization; use server-side secret storage and least-privilege scopes.
4. Specify request/response schemas and validate untrusted responses at runtime.
5. Define timeouts, retries with backoff, idempotency, pagination, rate-limit handling, and cancellation.
6. Handle errors distinctly: authentication, authorization, validation, rate limit, timeout, provider outage, and malformed response.
7. Minimize transmitted fields and retention; document provider retention, training use, residency, and deletion limits when relevant.
8. Add contract tests using mocks or provider sandbox environments; never use production data by default.
9. Document quotas, pricing, service limits, versioning, deprecation, and fallback behavior.

## Required output
- Data-flow summary and trust boundaries.
- Permission and secret-handling model.
- Contract/schema and failure behavior.
- Privacy and retention considerations.
- Sandbox/test evidence and unresolved questions.

## Guardrails
- Never place private API keys in browser bundles, source control, logs, or prompts.
- Document every provider-bound data flow and disclose it before enabling a new external provider.
- Do not retry non-idempotent operations without an idempotency strategy.
- Do not claim a provider's privacy or compliance properties without current primary-source evidence.
- Obtain approval before creating billable resources or making production writes.

## References
Use the provider's official API, security, privacy, pricing, and status documentation.
