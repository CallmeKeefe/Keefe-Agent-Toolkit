---
name: backend-integration-testing
description: Test API, database, authentication, authorization, queues, webhooks, and external-provider boundaries with isolated test environments.
---
# Backend Integration Testing

## Procedure
1. Map critical backend boundaries and trust boundaries from routes to services, data stores, and providers.
2. Inspect existing test framework, fixtures, migrations, environment variables, and project conventions.
3. Define tests for success, validation, authorization, ownership/tenant isolation, malformed input, duplicate requests, timeouts, retries, and provider failures.
4. Use disposable databases, local emulators, containers, or dedicated test projects; seed synthetic data only.
5. Verify transaction boundaries, idempotency, rollback behavior, migration forward/backward strategy, and cleanup.
6. Stub external providers at the boundary; retain a small, explicitly approved sandbox contract suite where useful.
7. Assert response schemas, status/error contracts, side effects, and persisted state.
8. Run tests repeatedly and in parallel where isolation permits; identify flaky shared state.
9. Capture commands, environment, versions, logs, and exact results.
10. Document production-only paths that remain untested.

## Guardrails
- Never point destructive tests at production.
- Never expose secrets in fixtures, logs, screenshots, or CI output.
- Do not apply migrations or mutate cloud resources without approval.
- Do not equate mocked tests with live-provider verification.
