---
name: plan-before-build
description: Clarify requirements and create an implementation plan before substantial coding, UI design, architecture changes, or multi-file work.
---

# Plan Before Build

## Procedure
1. Clarify the desired user outcome, target audience, and success criteria.
2. Inspect relevant product specs, design decisions, and repository conventions.
3. Separate fixed requirements from open decisions.
4. Identify the smallest useful scope and explicitly list exclusions.
5. Propose architecture and UX alternatives where trade-offs matter.
6. Evaluate accessibility, privacy, security, performance, maintenance, and cost.
7. Break work into small steps with dependencies and acceptance tests.
8. Identify irreversible or externally visible actions that need approval.
9. Present the plan and wait for approval when the user requested a review gate.

## Output
- Goal and non-goals.
- Requirements and unresolved questions.
- Proposed design/architecture with trade-offs.
- Ordered implementation tasks.
- Test plan and acceptance criteria.
- Risks and approval checkpoints.

## Rules
Do not start implementation merely because a plan was generated. Do not turn unresolved decisions into silent assumptions.
