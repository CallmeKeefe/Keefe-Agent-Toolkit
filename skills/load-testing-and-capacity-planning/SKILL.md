---
name: load-testing-and-capacity-planning
description: Model realistic workloads, run authorized load and stress tests, identify capacity limits, and set evidence-based performance objectives.
---

# Load Testing and Capacity Planning

## Objective
Understand how a system behaves under expected and elevated demand, identify bottlenecks safely, and make capacity decisions from repeatable evidence.

## Procedure
1. Confirm written authorization, exact target environment, test window, source IPs if relevant, allowed request rate, stop conditions, and an owner who can halt the test.
2. Prefer local, preview, staging, or isolated environments with synthetic data. Production testing requires explicit owner approval, coordinated monitoring, and a documented blast-radius plan.
3. Define user journeys and workload model: arrival rate, concurrency, ramp-up, think time, payload mix, geographic/network assumptions, and realistic data distribution.
4. Set measurable objectives for p50/p95/p99 latency, throughput, error rate, saturation, queue age, and resource utilization.
5. Establish a baseline and verify the test itself is not limited by the generator, network, or unrealistic scripts.
6. Run a small smoke test, then controlled load, stress, spike, and soak profiles as appropriate. Increase traffic gradually with hard caps.
7. Monitor application, database, cache, queue, dependency, network, and infrastructure metrics together; correlate traces and logs without collecting unnecessary personal data.
8. Identify the first limiting resource and distinguish saturation from rate limits, provider quotas, cold starts, lock contention, and test-harness limits.
9. Define explicit abort thresholds for elevated errors, latency, resource saturation, data integrity signals, or impact to other users.
10. Repeat runs, document variance, and compare against the same build/configuration. Do not extrapolate linearly beyond observed behavior without stating assumptions.
11. Estimate capacity headroom, cost per workload unit, and likely scaling thresholds; record confidence and uncertainty.
12. Convert findings into prioritized fixes and a regression test that can run within safe CI limits.

## Required output
- Authorization, scope, environment, and stop conditions.
- Workload model and test scripts/configuration summary.
- Baseline and results (p50/p95/p99, throughput, errors, saturation).
- Bottleneck evidence and capacity estimate with assumptions.
- Cost/headroom analysis, remediation priorities, and retest plan.

## Guardrails
- Never load test a third-party or public service without explicit written authorization.
- No uncontrolled traffic generators, denial-of-service behavior, or tests that exceed the approved rate and window.
- Use synthetic accounts/data and protect test credentials.
- Do not use production data dumps in test environments.
- Stop immediately if abort thresholds are reached or the environment affects real users.
- A successful load test is bounded evidence for the tested configuration, not proof of unlimited capacity.

## References
- https://grafana.com/docs/k6/latest/testing-guides/
- https://k6.io/docs/test-types/
- https://sre.google/sre-book/monitoring-distributed-systems/
