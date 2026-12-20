---
name: api-design-contracts
description: Design consistent, secure, versioned API contracts with clear schemas, errors, pagination, and compatibility guarantees.
---
# API Design and Contracts

## Procedure
1. Identify API consumers, use cases, trust boundaries, and compatibility expectations.
2. Choose REST, GraphQL, RPC, events, or webhooks based on interaction patterns—not fashion.
3. Define resource names, methods, schemas, required/optional fields, constraints, and examples.
4. Specify authentication and object-level authorization for every operation.
5. Define stable error shapes, status codes, pagination, filtering, sorting, and rate limits.
6. Specify idempotency, retries, timeouts, concurrency, and webhook signature verification where relevant.
7. Define versioning and deprecation behavior.
8. Generate or validate OpenAPI/GraphQL schemas and add contract tests.
9. Review privacy, mass assignment, excessive data exposure, and input/output limits.
10. Publish consumer migration notes.

## Output
Contract specification, examples, error matrix, security requirements, compatibility policy, and contract-test plan.

## Guardrails
Never expose internal stack traces, secrets, or fields a caller is not authorized to see. A schema-valid response is not proof of correct authorization.
