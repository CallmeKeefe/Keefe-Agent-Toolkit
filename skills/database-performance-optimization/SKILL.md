---
name: database-performance-optimization
description: Diagnose and improve database query, indexing, connection, and transaction performance with execution plans and workload evidence.
---

# Database Performance Optimization

## Objective
Improve database latency and throughput while preserving data integrity, security, predictable write performance, and recoverability.

## Procedure
1. Establish database engine/version, environment, schema, workload, data volume, growth, SLOs, and query ownership.
2. Capture representative slow-query samples and baseline p50/p95/p99 latency, throughput, CPU, I/O, lock waits, connections, and error rates.
3. Inspect query plans using the engine's supported explain tooling; distinguish estimates from actual execution and use production-safe sampling.
4. Check query shape: N+1 access, full scans, poor selectivity, unnecessary columns, unbounded result sets, expensive sorts/joins, repeated work, and missing pagination.
5. Evaluate indexes against real filters, joins, ordering, selectivity, and write amplification. Consider composite/covering/partial indexes only when supported by query evidence.
6. Review statistics freshness, partitioning, materialized views, data types, constraints, and schema choices where relevant.
7. Inspect connection pooling, pool sizing, transaction duration, prepared statements, timeouts, lock contention, and isolation levels.
8. Check application patterns: batching, cursor/keyset pagination, caching, read replicas, and bounded concurrency. Account for consistency and replication lag.
9. Change one major variable at a time in a representative non-production environment; benchmark with realistic data distributions.
10. Plan online/concurrent index creation, migration lock impact, compatibility, rollback, and backup/restore validation.
11. Re-measure the same workload and report read gains, write costs, storage overhead, and variance.

## Required output
- Engine/version, workload, baseline, and measurement method.
- Slow query and execution-plan evidence.
- Proposed query/index/pool changes and expected trade-offs.
- Integrity, access-control, migration, and rollback risks.
- Before/after metrics and tests, or explicit untested items.

## Guardrails
- Do not add indexes based only on intuition; every index adds storage and write/maintenance cost.
- Never run destructive SQL, vacuum/reindex operations with material production impact, or schema changes in production without explicit approval and a verified recovery plan.
- Do not run expensive explain/analyze operations against production without checking engine-specific side effects and load.
- Do not disable constraints, row-level security, or transactional guarantees to improve a benchmark.
- Do not expose customer records or sensitive query parameters in logs or reports.
- Do not claim a query is faster based on one noisy run.

## References
- https://www.postgresql.org/docs/current/using-explain.html
- https://www.postgresql.org/docs/current/indexes.html
- https://dev.mysql.com/doc/refman/8.4/en/optimization.html
