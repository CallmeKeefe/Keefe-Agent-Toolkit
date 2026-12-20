---
name: observability-and-tracing
description: Design and review logs, metrics, traces, and cost telemetry for applications and AI agents while minimizing sensitive-data exposure.
---

# Observability and Tracing

## Objective
Make system behavior diagnosable without collecting unnecessary personal data, secrets, or content.

## Procedure
1. Define operational questions, service boundaries, critical journeys, and failure modes.
2. Select structured logs, metrics, traces, and user-facing health signals appropriate to those questions.
3. Trace request and tool-call boundaries with correlation IDs that do not encode personal data.
4. Record latency, error rates, retries, queue depth, token usage, provider cost, and tool outcomes where relevant.
5. Redact credentials, authorization headers, session tokens, personal data, and sensitive prompt/document content.
6. Define retention, access controls, sampling, deletion, and incident access.
7. Distinguish model-generated summaries from raw telemetry and preserve links to original evidence.
8. Define actionable alerts with owners, thresholds, runbooks, and noise controls.
9. Test observability during failures and verify that logs do not leak sensitive content.
10. Document dashboards, blind spots, and operational ownership.

## Required output
- Questions and signals covered.
- Instrumentation and data-flow map.
- Redaction and retention policy.
- Alert/runbook design.
- Validation evidence and known blind spots.

## Guardrails
- Do not log secrets or full user prompts by default.
- Do not add third-party telemetry without explicit approval and a privacy review.
- Do not claim an incident is resolved based only on a dashboard returning to normal.
