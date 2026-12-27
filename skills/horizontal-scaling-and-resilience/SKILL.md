---
name: horizontal-scaling-and-resilience
description: Evaluate and design horizontal scaling, stateless service instances, autoscaling, distributed coordination, and graceful degradation.
---

# Horizontal Scaling and Resilience

## Objective
Increase service capacity and availability across multiple instances only when measurements justify the added distributed-systems complexity.

## Procedure
1. Establish current architecture, workload growth, latency/error SLOs, availability target, budget, deployment platform, and operational maturity.
2. Prove the bottleneck with load-test and production telemetry; rule out query inefficiency, cache misses, oversized payloads, slow dependencies, and inefficient algorithms first.
3. Decide whether vertical scaling, query optimization, caching, async processing, or horizontal scaling is the smallest effective intervention.
4. Identify state that prevents safe replication: local sessions, in-memory queues, filesystem writes, scheduled tasks, singleton assumptions, and per-process caches.
5. Move shared state to appropriate durable services only when justified; define consistency, ownership, failure modes, and cost.
6. Ensure instances are replaceable: health/readiness checks, graceful startup/shutdown, connection draining, bounded request handling, and safe deployment compatibility.
7. Design autoscaling signals around actual demand and bottlenecks: CPU/memory where meaningful, request concurrency, queue age, throughput, or custom saturation metrics. Include cooldowns, min/max limits, and scale-in protection.
8. Review distributed concerns: idempotency, duplicate work, leader election, leases, clock assumptions, rate limits, shared quotas, session strategy, and data consistency.
9. Define load balancing, timeouts, retries with jitter, circuit breakers, bulkheads, backpressure, and graceful degradation. Avoid retry storms.
10. Test instance loss, rolling deploys, scale-out/in, dependency outage, uneven load, connection churn, and recovery.
11. Estimate cost and operational overhead at minimum, typical, and peak demand; document scaling thresholds and manual override.
12. Add runbooks, dashboards, alerts, rollback, and a periodic capacity review.

## Required output
- Evidence that horizontal scaling is warranted.
- Target architecture and state/session strategy.
- Scaling signals, min/max bounds, and failure behavior.
- Load/failure test evidence and SLO impact.
- Cost model, runbooks, rollback, and known limits.

## Guardrails
- Prefer a modular monolith and simple deployment until independent scaling or reliability needs justify distributed services.
- Do not assume adding replicas fixes a shared database, queue, or third-party bottleneck.
- Never scale without concurrency-safe state, idempotent operations, and explicit resource limits.
- Avoid autoscaling on noisy metrics without stabilization windows and caps.
- Do not introduce Kubernetes, service meshes, or multi-region complexity by default.
- Scaling changes to production require owner approval and a rollback plan.

## References
- https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/
- https://sre.google/sre-book/handling-overload/
- https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/
