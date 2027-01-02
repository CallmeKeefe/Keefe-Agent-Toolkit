---
name: security-review
description: Review application code, architecture, dependencies, configuration, credentials, permissions, and deployment workflows across the change lifecycle.
---

# Security Review

## Objective

Find and help remediate security and privacy weaknesses before they reach users. Review the design before implementation, then inspect the actual code, configuration, dependencies, and deployment controls. A skill is not a security boundary or certification.

## Procedure

### Pass 1 — Baseline and design review

1. Clarify authorization, system scope, environments, sensitive assets, data classifications, actors, and trust boundaries.
2. Inspect repository instructions, current state, architecture, data flows, dependencies, authz/authn, integrations, and existing controls.
3. Build or update the threat model before substantial implementation. Identify abuse cases, likely failure impact, and residual risks.
4. Convert material threats into explicit requirements, controls, and acceptance tests. For relevant web services, use a proportionate OWASP ASVS baseline; adapt to product and deployment context.

### Pass 2 — Implementation review

5. Inspect authentication, authorization, tenancy and ownership checks, session handling, input validation, output encoding, file handling, storage, network calls, logging, cryptography, and error paths as applicable.
6. Review dependency manifests and lockfiles, transitive dependencies, licenses, known advisories, integrity controls, and update behavior.
7. Review CI/CD permissions, workflow triggers, third-party actions, artifact provenance, branch protections, deployment secrets, and release permissions.
8. Review privacy, data minimization, consent, retention, deletion, and external-provider exposure.
9. Run relevant safe checks where installed and authorized: secret scanning, SAST, dependency/SCA, IaC/container scans, DAST, configuration checks, and targeted regression tests. Record scanner versions, scope, and exclusions.

### Pass 3 — Independent change review

10. Ask an independent read-only reviewer to inspect the complete proposed diff and threat model. Prefer a different model/provider or clean context where practical; disclose when independence is limited.
11. Require findings to include severity, affected path/line, exploit preconditions, impact, evidence, remediation, and verification method.
12. Reconcile each finding. Fix confirmed blockers; document false positives with evidence; do not dismiss uncertain high-impact findings as false positives.
13. Re-run affected tests and scanners after fixes. Re-review the new exact diff and head SHA. Previous evidence becomes stale when relevant files or configuration change.

### Pass 4 — Release and post-release

14. Verify the exact commit, required CI checks, deployment configuration, secrets boundary, access controls, and rollback plan before release.
15. Confirm post-deployment behavior through authorized smoke checks and monitoring where the environment permits.
16. Record residual risks, coverage gaps, untested environments, and the next review trigger.

## Required report

Finding ID · severity · affected component/path/line · evidence · exploit preconditions · impact · remediation · verification · status (confirmed, needs-triage, not-reproducible, accepted-risk) · owner.

Also record scope, base/head commit, environment, authorization, threat-model revision, controls reviewed, tools/versions/commands/dates, files/endpoints covered, exclusions, independent reviewer and independence limitations, findings fixed/deferred/accepted, and exact re-test results.

## Severity and release gates

Prioritize by realistic exploitability and impact, considering asset sensitivity, exposure, privileges, and blast radius. Critical/high confirmed issues block merge or release. Medium issues require explicit owner disposition and a mitigation or documented rationale. Never lower severity solely to meet a deadline.

## Boundaries

- Never print secret values in reports.
- Do not test systems without authorization.
- Do not rotate, revoke, delete, or change credentials without explicit approval.
- Do not perform destructive, intrusive, or out-of-scope testing.
- Do not claim a complete security audit from limited source review or static scans.
- Treat third-party reports and scanner output as evidence to triage, not unquestionable truth.
