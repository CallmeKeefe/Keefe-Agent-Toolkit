---
name: caching-strategy-design
description: Design and review cache layers, keys, TTLs, invalidation, consistency, and stampede protection using measured workload evidence.
---

# Caching Strategy Design

## Objective
Reduce repeated work and latency without serving incorrect, stale, private, or unauthorized data. Treat caching as a correctness and operations decision, not a default optimization.

## Procedure
1. Establish the target journey, latency objective, read/write ratio, request frequency, data freshness requirement, and workload shape.
2. Trace the current path and measure origin/database cost, cacheability, payload size, and repeat-request patterns before choosing a cache.
3. Select the narrowest useful layer: browser/client, CDN/edge, application memory, shared distributed cache, database/materialized view, or HTTP cache.
4. Define cache identity explicitly: tenant, user/role, locale, resource version, query parameters, and all authorization-relevant dimensions. Never allow one user's private response to be reused for another.
5. Specify TTL, freshness contract, invalidation triggers, versioning, stale-while-revalidate behavior, and acceptable staleness for each data class.
6. Design for misses and failures: bounded origin load, request coalescing, jittered expiration, negative-cache limits, timeouts, circuit breakers, and graceful fallback.
7. Protect cache operations with size limits, eviction policy, memory budgets, key cardinality controls, and safe serialization.
8. Add metrics for hit/miss ratio, origin load, latency, evictions, memory, stale responses, errors, and invalidation lag without logging sensitive values.
9. Test cold start, hot keys, concurrent expiry, invalidation races, cache outage, deploy/version changes, and tenant isolation.
10. Compare before/after measurements and document cost, consistency, and operational trade-offs.

## Required output
- Workload and freshness requirements.
- Selected cache layer and key design.
- TTL/invalidation/consistency contract.
- Failure and stampede strategy.
- Privacy and tenant-isolation review.
- Metrics, tests, before/after evidence, and rollback plan.

## Guardrails
- Do not add Redis or another managed cache without evidence that simpler HTTP, CDN, query, or in-process caching is insufficient.
- Never cache secrets, credentials, or sensitive responses without a documented security design and explicit authorization.
- Do not use user-specific cache keys as a substitute for server-side authorization.
- Avoid unbounded TTLs, unbounded key cardinality, and cache-as-source-of-truth designs.
- A high hit ratio is not success if freshness, correctness, or origin reliability regresses.

## References
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching
- https://redis.io/docs/latest/develop/use/patterns/
- https://aws.amazon.com/builders-library/caching-challenges-and-strategies/
