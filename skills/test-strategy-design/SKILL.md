---
name: test-strategy-design
description: Design a proportionate test strategy across unit, integration, contract, end-to-end, accessibility, performance, and manual verification.
---

# Test Strategy Design

## Objective
Choose tests that provide meaningful confidence without excessive cost or brittle duplication.

## Procedure
1. Map critical user journeys, system boundaries, and failure modes.
2. Identify the highest-risk behaviors and the cheapest layer that can verify each.
3. Define unit tests for deterministic logic and validation rules.
4. Define integration tests for boundaries such as databases, queues, and provider adapters.
5. Define contract tests for external APIs and schema compatibility.
6. Define a small set of end-to-end tests for critical journeys.
7. Include accessibility, responsive, performance, security, and manual checks where relevant.
8. Specify test data, isolation, cleanup, determinism, and environment requirements.
9. Define CI gates and explain why each check belongs there.
10. Record untested areas and residual risk.

## Required output
- Risk-to-test map.
- Test layers and ownership.
- Critical paths and edge cases.
- Test data and environment strategy.
- CI gates, runtime budget, and known gaps.

## Guardrails
- Do not equate line coverage with correctness.
- Avoid duplicating the same assertion across many slow end-to-end tests.
- Never use production customer data by default.
- Do not weaken or delete a failing test to make CI green without understanding the failure.
