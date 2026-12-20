---
name: architecture-decision-records
description: Write and maintain concise Architecture Decision Records that capture context, alternatives, consequences, status, and review triggers.
---

# Architecture Decision Records

## Objective
Make consequential technical decisions understandable and revisitable.

## Procedure
1. State the decision in one clear sentence.
2. Describe the context, constraints, drivers, and why the decision is needed now.
3. List realistic alternatives, including retaining the current approach.
4. Compare trade-offs: security, privacy, performance, complexity, cost, portability, and maintenance.
5. State the selected option and rationale, or mark the decision Proposed/Deferred.
6. Record consequences, migration costs, and known limitations.
7. Define owner, date, status, and conditions that should trigger reconsideration.
8. Link supporting evidence and related decisions.

## Required output
Use a consistent record with: Title, Status, Context, Decision, Alternatives, Consequences, Evidence, Owner, Date, and Review Triggers.

## Guardrails
- Do not mark a proposal Accepted without explicit decision-owner approval.
- Do not rewrite history when a decision changes; supersede the old record.
- Avoid false precision in scoring alternatives.
- Distinguish reversible choices from expensive or difficult-to-reverse commitments.
