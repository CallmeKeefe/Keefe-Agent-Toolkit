---
name: portfolio-engineering-audit
description: Evidence-led audits across repositories, PRs, CI, deployments, features, security, accessibility, responsive UX, and release readiness.
---
# Portfolio Engineering Audit

Read local instructions; map runtime, architecture, deployment, and trust boundaries. Record default branch SHA, PR ancestry, changed files, duplicate work, and CI. Derive stack-specific checks from manifests, lockfiles, tests, and workflows. Review correctness, regressions, auth, authorization, data isolation, secrets, dependencies, accessibility, and migrations. Reproduce defects; make minimal fixes on a dedicated branch; preserve user changes and history.

Run format, lint, types, unit/integration, build, dependency/secret scans, SAST, and E2E. Record exact commands, versions, SHA, exit status, and skipped checks. Test real journeys including loading, empty, error, offline, retry, persistence, keyboard, focus, labels, and reduced motion.

Inspect widths 320, 360, 390, 430, 768, 1024, 1280, 1440; portrait/landscape and zoom. Test iOS Safari, Android Chrome, macOS Safari/Chrome, Windows Edge/Chrome/Firefox, and Linux Chromium/Firefox only when actual runners/devices exist. Mark unavailable platforms unverified.

Run authorized, bounded, non-destructive security checks only on local labs or approved preview/staging. Never perform credential stuffing, exfiltration, persistence, denial of service, or destructive fuzzing. Inspect deployment health, logs, headers, domains, preview/production parity, and rollback readiness.

Merge only if branch is current, conflict-free, exact-head reviewed, required checks pass, blockers resolved, and preview healthy. Use expected head SHA. Otherwise do not merge. Verify default branch SHA, production deployment, smoke tests, and rollback readiness after merge. Statuses must be Verified, Failed, Blocked, Not run, Not applicable, or Unverified. Never claim perfection without evidence. Preserve unique changes when consolidating duplicate PRs.
