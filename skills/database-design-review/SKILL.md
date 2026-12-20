---
name: database-design-review
description: Review database schemas, queries, migrations, access controls, retention, backup, and data integrity before shipping changes.
---

# Database Design Review

## Objective
Assess whether data structures and database operations are correct, secure, maintainable, and recoverable.

## Procedure
1. Identify database engine/version, environment, data classification, and workload.
2. Confirm entity relationships, row grain, keys, constraints, nullability, and uniqueness.
3. Review indexes against actual query patterns and query plans.
4. Inspect transactions, concurrency, isolation, idempotency, and race conditions.
5. Review authorization, row-level access, service roles, and secret handling.
6. Inspect migrations for lock risk, data loss, backward compatibility, and rollback strategy.
7. Review retention, deletion, export, backup, restore, and disaster recovery assumptions.
8. Check connection limits, pooling, timeouts, and observability.
9. Verify with tests or a non-production dataset; record what was not tested.

## Required output
- Schema and workload summary.
- Integrity, query, and access-control findings.
- Migration and rollback risks.
- Backup/restore and retention notes.
- Test evidence and prioritized recommendations.

## Guardrails
- Never run destructive SQL against production without explicit approval and a verified backup/rollback plan.
- Do not expose real customer records in logs or examples.
- Do not assume a migration is reversible.
- Do not recommend indexes without considering write cost and query evidence.
