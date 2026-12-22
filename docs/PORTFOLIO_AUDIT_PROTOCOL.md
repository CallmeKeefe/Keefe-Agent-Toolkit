# Portfolio Audit Protocol

This protocol coordinates CallmeKeefe repository audits. It is not a certification or guarantee of zero defects.

For each repository record default branch/SHA, stack, runtime, deployment, open PRs, CI, latest deployment, test commands, security controls, and audit date.

Per-repository gates:
- [ ] Read local instructions and architecture.
- [ ] Inventory PR ancestry, duplicate changes, conflicts, exact head/base SHAs.
- [ ] Review all open PR diffs and discussions.
- [ ] Run format, lint, types, unit/integration, build, dependency and secret scans.
- [ ] Review authn/authz, data isolation, validation, secrets, headers, dependencies, CI permissions, logging.
- [ ] Safe preview-only security validation.
- [ ] Verify feature journeys and failure states.
- [ ] Responsive and accessibility review; record actual device/browser matrix.
- [ ] Deployment health, domains, logs, rollback readiness.
- [ ] Merge only with complete evidence and exact-head review.
- [ ] Verify post-merge production and smoke tests.

Include all owned repositories, including source-only, experimental, archived, mobile, desktop, model, and infrastructure projects. Use Verified, Failed, Blocked, Not run, Not applicable, or Unverified. Missing evidence is never success.
