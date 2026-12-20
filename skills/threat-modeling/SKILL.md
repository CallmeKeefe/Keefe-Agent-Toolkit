---
name: threat-modeling
description: Build a practical threat model for an application, feature, integration, or deployment by identifying assets, trust boundaries, abuse cases, and mitigations.
---

# Threat Modeling

## Objective
Identify realistic security and privacy risks early enough to influence design. Keep the model proportional to the system.

## Procedure
1. Define the system boundary, intended users, deployment environment, and excluded components.
2. List assets: credentials, personal data, source code, business data, sessions, infrastructure, and availability.
3. Draw data flows and trust boundaries, including browsers, APIs, workers, databases, external providers, and administrators.
4. Identify entry points, identities, roles, privileges, and sensitive operations.
5. Enumerate plausible abuse cases using a consistent framework such as STRIDE where useful.
6. Rate each risk using documented likelihood, impact, and assumptions; do not imply false precision.
7. Map mitigations to design or implementation controls and identify residual risk.
8. Define verification evidence: tests, configuration checks, monitoring, and review owners.
9. Revisit the model when architecture, providers, permissions, or data types change.

## Required output
- Scope and architecture/data-flow summary.
- Assets, trust boundaries, actors, and entry points.
- Threat scenarios with impact and assumptions.
- Mitigations, residual risks, and verification plan.
- Decisions requiring owner approval.

## Guardrails
- Keep findings defensive and focused on mitigation.
- Do not provide operational instructions for attacking real systems.
- Do not assume a framework default is configured correctly.
- Do not claim a control exists without inspecting its implementation or configuration.
- Protect secrets and personal data in diagrams and reports.
