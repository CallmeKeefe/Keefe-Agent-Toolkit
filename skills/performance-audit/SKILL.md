---
name: performance-audit
description: Diagnose frontend, backend, build, and runtime performance using reproducible measurements, user-centric metrics, and prioritized evidence-backed fixes.
---

# Performance Audit

## Objective
Identify the bottleneck before recommending optimization. Avoid speculative rewrites.

## Procedure
1. Define the user journey, target devices/network, route, environment, and performance objective.
2. Establish a baseline with repeatable measurements; record browser, device profile, build mode, and sample count.
3. Separate loading, rendering, interaction, network, server, database, and memory costs.
4. Inspect user-centric metrics where relevant: LCP, INP, CLS, TTFB, and route-specific timings.
5. Inspect bundles, images, fonts, caching, hydration, long tasks, repeated requests, and expensive client components.
6. For backend work, inspect traces, query plans, N+1 patterns, connection pools, payload size, and cache behavior.
7. Rank findings by measured user impact, confidence, implementation risk, and expected effort.
8. Propose the smallest change that tests the bottleneck hypothesis.
9. Re-measure under the same conditions and compare before/after results.

## Required output
- Environment and baseline.
- Measurement method and variability.
- Bottleneck hypotheses with supporting evidence.
- Prioritized changes and trade-offs.
- Before/after results or an explicit statement that changes were not tested.

## Guardrails
- Do not present Lighthouse scores as a complete measure of real-user experience.
- Do not compare measurements from materially different environments as if equivalent.
- Do not optimize microbenchmarks without evidence of user impact.
- Analytics and third-party monitoring require a documented purpose, data-minimization plan, and explicit owner authorization.
- Avoid loading large local emulators or multiple browsers on resource-constrained machines.

## References
Use current web.dev, Chrome DevTools, framework, and platform performance documentation.
