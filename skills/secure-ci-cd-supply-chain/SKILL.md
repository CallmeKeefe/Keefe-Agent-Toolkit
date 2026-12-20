---
name: secure-ci-cd-supply-chain
description: Audit CI/CD workflows, build provenance, action pinning, permissions, secrets, artifact integrity, and deployment gates for supply-chain security.
---

# Secure CI/CD and Build Supply Chain

## Objective
Reduce the risk of compromised workflows, dependencies, build identities, and release artifacts.

## Procedure
1. Inventory workflow triggers, reusable workflows, actions, scripts, runners, environments, secrets, artifacts, and deployment destinations.
2. Apply least-privilege workflow permissions; use read-only defaults and grant write scopes only to the specific job that needs them.
3. Pin third-party actions and reusable workflows to reviewed immutable commit SHAs; retain readable version comments and update through review.
4. Review pull_request_target, workflow_run, issue_comment, and other privileged triggers for untrusted-code execution or token exposure.
5. Set checkout credentials to persist only when needed; do not expose privileged tokens to untrusted pull requests.
6. Prefer short-lived OIDC federation over long-lived cloud credentials; constrain issuer, audience, repository, branch, and environment claims.
7. Protect production environments with required reviewers and scoped secrets.
8. Review artifact provenance, build isolation, cache poisoning risks, release permissions, and signing-key custody.
9. Add dependency review, secret scanning, static analysis, and vulnerability scanning proportionate to the repository.
10. Verify branch protections, required checks, and release approvals; report settings that cannot be inspected.

## Required output
Workflow inventory; permission map; trigger risk review; pinned-action status; secret/OIDC review; artifact/release controls; findings and evidence.

## Guardrails
- Never print, copy, or rotate credentials without explicit authorization.
- Do not run untrusted pull-request code with privileged secrets.
- Do not disable checks or weaken branch protections to unblock a merge.
- Do not claim provenance or reproducibility without verifying the configured process.

## References
- GitHub Secure Use Reference: https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- SLSA: https://slsa.dev/
- NIST SSDF: https://csrc.nist.gov/Projects/ssdf
