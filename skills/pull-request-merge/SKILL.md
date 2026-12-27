---
name: pull-request-merge
description: Determine whether a pull request may be merged and execute a policy-compliant merge with exact-head protection and post-merge verification.
---

# Pull Request Merge Gate

## Objective
Merge only a PR that satisfies repository policy, current evidence, and applicable authorization. The ability to call a merge API is not permission to merge.

## 1. Determine authorization mode
Use the most restrictive applicable rule:
1. **Manual (default):** require explicit user/maintainer approval for this specific PR.
2. **Guarded autonomous:** permitted only when an authorized repository owner committed a valid auto-merge policy to the target branch before the PR was opened. The policy must explicitly cover the PR's risk class and target branch.
3. **Blocked:** do not merge when authorization, repository rules, checks, or review state cannot be verified.

Use the repository contract documented in [Agent Merge Policy](../../docs/AGENT-MERGE-POLICY.md) and the non-active [example policy](../../examples/agent-merge-policy.example.yml). Never read auto-merge policy from the PR head; the PR author must not grant themselves merge authority by changing the policy in the same PR. Missing, malformed, contradictory, or untrusted policy means Manual/Blocked. Policy may define allowed target branches, low-risk change classes, path exclusions, size limits, required checks, independent reviews, conversation resolution, merge methods, and mandatory human-review paths. It cannot override GitHub protections, rulesets, code-owner requirements, required approvals, or merge queues.

## 2. Classify risk
Treat the PR as High risk unless evidence supports a lower class. High-risk examples: authentication/authorization, secrets, cryptography, payment/financial flows, personal data, security controls, production infrastructure, CI workflows with write permissions, deployment, database migrations/data deletion, branch protection, access policies, and dependencies with material runtime impact.

High-risk PRs require authorized human maintainer approval. AI review cannot satisfy a human approval rule. Low-risk eligibility must be explicitly listed in the repository policy; small size or green CI alone is insufficient.

## 3. Revalidate immediately before merge
Verify: PR open and not draft; allowed target branch; base/head SHAs recorded; head equals independently audited SHA; diff unchanged since review; no Critical/High or unresolved blocking Medium findings; required checks successful for current head; required approvals and code-owner/latest-push reviews present; required threads resolved; no conflicts; freshness/merge-queue requirements met; repository policy and GitHub rules permit this exact merge; merge method is allowed.

Re-read the target-branch policy at merge time. Apply the most restrictive of the policy recorded when the PR was opened and the current policy. If it has been tightened, changed to Manual, deleted, or become invalid, stop and request manual authorization.

If any item is unavailable or ambiguous, stop. Do not bypass, dismiss, weaken, or edit protections to make the PR merge.

## 4. Execute with a race guard
Use GitHub's native merge or merge-queue path. Supply the exact audited head SHA as expected head when supported. If the head moved, fail closed and restart the audit. Never force-push, push directly to the default branch, rewrite history, disable checks, dismiss required reviews, or use administrator bypass.

Do not retry a rejected merge blindly. Refresh state, classify the rejection, and stop on changed code, missing approval, failed checks, or policy denial.

## 5. Verify after merge
Fetch the PR again and confirm merged state; record merge commit SHA, method, timestamp, and target branch; verify target branch contains the merge commit; inspect post-merge CI/deployment status if available and authorized; run/request authorized smoke tests. Report follow-up/rollback guidance; leave rollback execution to explicit human approval.

## Required output
Authorization mode/source · risk class · PR/base/head SHAs · audit reference · required checks/approvals · blockers · merge method · merge result/SHA · post-merge verification · remaining risks.

## Guardrails
Default to Manual unless a valid pre-existing repository policy explicitly authorizes guarded autonomous merge. AI review is not human approval. Never bypass protections or merge from stale evidence. If the user prohibited merging without separate authorization, that instruction takes precedence.
