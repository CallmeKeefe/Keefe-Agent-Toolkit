---
name: asynchronous-job-processing
description: Design reliable background work with queues, workers, idempotency, retries, dead-letter handling, backpressure, and observable job lifecycles.
---

# Asynchronous Job Processing

## Objective
Move work out of latency-sensitive request paths when it can safely run later, while preserving correctness, user feedback, and operational control.

## Procedure
1. Identify the user-visible task, acceptable completion time, synchronous response budget, workload size, and whether the work truly needs a queue.
2. Define the job contract: stable job ID, typed input, owner/tenant, status, progress semantics, result location, expiry, and cancellation behavior.
3. Choose an execution model appropriate to the platform: managed task queue, durable workflow engine, database-backed queue, or simple in-process background task. State durability and delivery guarantees.
4. Make handlers idempotent. Use idempotency keys, unique constraints, deduplication windows, and transactional outbox/inbox patterns where required.
5. Define bounded retry policy with exponential backoff and jitter; classify transient versus permanent failures. Set maximum attempts and a dead-letter/manual-recovery path.
6. Control concurrency, queue depth, per-tenant quotas, rate limits, payload size, timeouts, and backpressure. Avoid unbounded worker fan-out.
7. Separate job metadata from large payloads; store sensitive data with least privilege, encryption, retention limits, and access checks.
8. Define state transitions such as queued, running, succeeded, failed, cancelled, and expired. Make transitions atomic and handle worker crashes, duplicate delivery, and lease expiry.
9. Provide user-safe status/progress, retry guidance, and cancellation only where the underlying work can stop safely.
10. Instrument enqueue delay, queue age, throughput, execution duration, retries, failures, dead letters, saturation, and cost.
11. Test duplicate delivery, worker restart, partial completion, poison jobs, provider outage, queue saturation, cancellation races, and deploy compatibility.
12. Document runbooks for pause/drain, replay, redrive, schema evolution, and recovery.

## Required output
- Job lifecycle/state diagram and contract.
- Queue/worker choice with delivery and durability assumptions.
- Idempotency, retry, timeout, and dead-letter policies.
- Backpressure, fairness, and resource limits.
- Privacy/authorization and retention design.
- Observability, failure tests, recovery runbook, and cost estimate.

## Guardrails
- Do not move work async merely to hide slow code; profile and identify the actual bottleneck.
- Never assume exactly-once delivery. Design for duplicate and at-least-once execution unless the chosen system proves otherwise.
- Do not retry permanent errors indefinitely or retry non-idempotent side effects blindly.
- Do not expose job results based only on possession of a guessable job ID; enforce owner/tenant authorization.
- Do not place unbounded user data or secrets in queue payloads.
- Production queue migrations, replay, or destructive redrive require explicit owner approval.

## References
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-best-practices.html
- https://www.rabbitmq.com/docs/reliability
- https://microservices.io/patterns/data/transactional-outbox.html
