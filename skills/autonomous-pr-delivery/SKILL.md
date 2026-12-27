---
name: autonomous-pr-delivery
description: Deliver an authorized software task from repository inspection through isolated implementation, verification, independent review, and pull-request creation.
---

# Autonomous PR Delivery

## Objective
Complete a bounded engineering task and produce a reviewable pull request with truthful evidence. This skill ends at PR readiness; merging is handled separately by `pull-request-merge`.

## 1. Intake and authorization
1. Restate the requested outcome, acceptance criteria, scope, and non-goals.
2. Read repository instructions, beginning with [`AGENTS.md`](../../AGENTS.md), plus any host-specific guidance file present in the repository.
3. Inspect default branch, current branch, working tree, open PRs, recent history, and existing implementation.
4. Identify required tools, permissions, checks, and external effects.
5. Stop if the task requires unavailable credentials, unclear destructive action, or unapproved production changes.

Do not overwrite, reset, or discard pre-existing user changes. Preserve project-specific authorship and AI-disclosure rules.

## 2. Plan and isolate
- Create a short implementation plan with testable acceptance criteria.
- Check for existing branches/PRs before creating duplicates.
- Create a task branch from the intended base; never work directly on the protected/default branch.
- Use a separate worktree for parallel implementation.
- Assign each writer exact file ownership; reviewers remain read-only.
- Keep changes minimal and scoped.

## 3. Implement with a feedback loop
For each bounded change: inspect surrounding code/call sites; make one coherent change; run the narrowest relevant test; diagnose failures from actual output; update tests/docs when behavior changes; inspect the diff for accidental files, generated artifacts, secrets, and unrelated edits.

## 4. Verify
Run applicable formatting/static validation, lint/type checks, focused unit tests, integration/E2E tests, production build, dependency/secret/security checks, and acceptance/regression checks. Record exact commands, environment, exit status, and output. Mark unavailable checks Not run or Blocked. Never convert skipped checks into passes.

## 5. Independent review
- Use a separate reviewer context/agent with read-only access.
- Give the reviewer the task contract, base/head SHAs, full diff, and relevant tests—not the implementer's conclusions as ground truth.
- Require file/line-specific findings, severity, trigger conditions, impact, and evidence.
- Resolve Critical/High findings and required Medium findings; rerun affected checks.
- Re-review the latest head after every code change.
- Implementer self-review is not independent review or human approval.

## 6. Create or update the PR
Include problem/behavior, implementation summary, tests actually run, security/privacy/accessibility/performance implications, migrations/compatibility/rollout/rollback notes, known gaps, and exact base/head references. Use a draft PR while incomplete. Mark ready only when acceptance and review requirements are met. Do not fabricate screenshots, CI results, reviewers, or approvals.

## 7. Handoff
Return PR URL, branch, base/head SHAs, changed-file summary, verification table, review findings/dispositions, remaining risks, and whether merge authorization is required.

## Stop conditions
Stop if unrelated working-tree changes cannot be preserved, base moved and needs re-planning, required tests/security checks fail, a high-impact requirement is ambiguous, a permission gate denies an action, or blocking review findings remain.

## Guardrails
Never push directly to the default branch or force-push. Never change repository rules, permissions, secrets, or deployment settings as a workaround. Never merge as part of this skill. Preserve truthful author identities and AI-use disclosures. Do not add `Co-Authored-By: Claude Code <noreply@anthropic.com>` to commits. Do not rewrite Git history without explicit authorization.
