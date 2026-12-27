# Autonomous Pull Request Lifecycle

## Purpose
Deliver a user-authorized task through a reviewable PR, then merge only when the separate merge gate authorizes it. Combines `harness-engineering`, `autonomous-pr-delivery`, `pull-request-audit`, and `pull-request-merge`.

## State machine
`requested → scoped → planned → implementing → verifying → pr_open → independent_review → audit → merge_ready → merged → post_merge_verified`

Exception states: `blocked`, `failed`, `cancelled`, `approval_required`.

Every transition records task ID, actor/agent, timestamp, branch, base/head SHA, evidence, and reason. The draft PR is opened after initial implementation/verification and before independent review. Do not skip required states.

### Allowed loopbacks
- `audit → implementing`: a finding requires a code or documentation fix; re-run affected verification and repeat independent review.
- `merge_ready → independent_review`: the PR head, base, or diff changes after audit; discard stale evidence and re-audit the new exact SHA.
- `merge_ready → approval_required`: policy or repository rules require a human decision.
- `any nonterminal state → blocked`: required evidence, permissions, policy, or checks are unavailable.
- After any head change, no previous audit or check evidence may authorize a merge unless GitHub confirms it applies to the exact new SHA.

## Phase A — Task contract and harness
1. Read repository instructions and current state.
2. Define outcome, scope, non-goals, acceptance criteria, allowed/denied tools, approval gates, budgets, and stop conditions.
3. Check existing work/PRs to avoid duplication.
4. Create a task ledger/checkpoint and select relevant skills and specialist agents.
5. Keep research/review agents read-only; isolate parallel writers in separate worktrees.

## Phase B — Implement and verify
1. Create a task branch from the intended base.
2. Implement the smallest coherent change.
3. Run applicable formatting, lint, type, unit, integration, build, security, and acceptance checks.
4. Capture exact commands/results; mark unavailable checks Not run or Blocked.
5. Reconcile the diff with the task contract and preserve AI-use/authorship disclosures.

## Phase C — Open PR and independently audit
1. Open a draft PR with accurate scope and evidence.
2. Fetch current metadata, full diff, base/head SHAs, checks, reviews, and review threads.
3. Have an independent read-only reviewer inspect the complete change.
4. Resolve blockers; after every code update, rerun affected checks and repeat audit on latest head.
5. Mark ready only when delivery and audit requirements are met.
6. Publish audit report/evidence in the PR.

## Phase D — Merge gate
1. Read merge policy from the target branch, not PR head.
2. Classify risk and select Manual, Guarded autonomous, or Blocked mode.
3. Re-fetch PR metadata and policy; confirm the exact audited head SHA and apply the most restrictive current policy.
4. Verify checks, approvals, code-owner rules, conversation resolution, branch protection, and merge queue.
5. If manual approval is required, request it and stop.
6. If guarded autonomous mode is explicitly configured and every gate passes, merge through GitHub's native path with an expected-head race guard.
7. Never bypass repository rules or human approval requirements.

## Phase E — Post-merge
1. Fetch PR and verify merged state and merge commit SHA.
2. Verify target branch and post-merge CI.
3. Run authorized smoke checks where applicable.
4. Record outcome, evidence, remaining risks, and rollback guidance; leave rollback execution to explicit human approval.
5. Close the task only when post-merge verification is complete; otherwise report merged with post-merge verification blocked.

## Mandatory stop conditions
Stop on missing authorization, stale SHA, failed/missing required checks, unresolved blocking review, unavailable policy state, conflict, permission denial, high-risk change without human approval, or any request to bypass controls.

## Final report
Task ID · PR URL · base/head SHAs · changed files · checks/evidence · independent review findings · risk class · authorization mode · merge result · merge SHA · post-merge verification · remaining limitations.
