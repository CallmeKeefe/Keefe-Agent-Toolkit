---
name: backend-architecture
description: Design reliable backend services, domain boundaries, data flows, authentication, resilience, and operational behavior.
---
# Backend Architecture

## Procedure
1. Establish workload, users, trust boundaries, data sensitivity, availability needs, and constraints.
2. Inspect the existing runtime, deployment model, APIs, database, queues, and operational practices.
3. Define domain boundaries and service responsibilities; prefer a modular monolith until independent scaling or ownership justifies services.
4. Specify request lifecycle, validation, authorization, transactions, idempotency, and error contracts.
5. Plan timeouts, retries with bounds, rate limits, backpressure, and graceful degradation.
6. Design secrets management, auditability, privacy, retention, backup, and recovery.
7. Estimate capacity and cost with explicit assumptions.
8. Define observability without logging secrets or unnecessary personal data.
9. Create migration, rollback, testing, and operational runbooks.

## Output
Context diagram, component boundaries, data flow, API contracts, failure modes, security controls, operational plan, and decision record.

## Guardrails
Do not add microservices, queues, caches, or distributed systems without a measurable need. Production changes and destructive migrations require explicit owner approval.
