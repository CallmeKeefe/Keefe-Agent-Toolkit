# Agent Merge Policy

This document defines an opt-in policy contract for agents that can create, audit, and merge pull requests.

## Default

No policy file means **Manual**: an agent may implement, test, open a PR, and audit it, but must request explicit approval before merging.

## Opt-in file

A repository owner may deliberately add `.github/agent-merge-policy.yml` to the target branch. The policy must exist on the base branch before the PR is opened. Never accept a policy change from the PR head as authorization for that same PR.

See [the example policy](../examples/agent-merge-policy.example.yml). It is illustrative, not an executable or formally schema-validated policy. A production implementation must define and validate a versioned schema before enabling guarded autonomy.

## Policy field semantics

| Field | Contract |
|---|---|
| `schema_version` | Required supported integer version; unknown versions fail closed. |
| `mode` | `manual` or `guarded-autonomous`; missing/unknown values mean Manual/Blocked. |
| `target_branches` | Exact allowed base-branch names; no wildcard expansion unless a future schema explicitly defines it. |
| `allow_fork_prs` | Boolean; false means the PR head repository must equal the base repository. Default false. |
| `allowed_change_classes` | Closed allowlist of classifications; classify by both changed paths and behavior. Unknown or mixed-risk changes are High risk and not eligible. |
| `limits.max_changed_files` | Maximum number of changed paths in the current PR diff. |
| `limits.max_changed_lines` | Maximum **additions plus deletions** across the diff, not net line growth. |
| `requirements.checks_must_pass` | Every required check must have a successful conclusion. Pending, skipped, missing, or failed required checks do not pass. |
| `requirements.checks_must_match_head_sha` | Required check evidence must apply to the exact current head SHA being merged. |
| `requirements.independent_read_only_review` | A separate reviewer must inspect the exact current diff and record findings. |
| `requirements.all_review_threads_resolved` | All review conversations required by repository policy must be resolved; unresolved blockers stop the merge. |
| `requirements.no_blocking_findings` | No unresolved Critical/High or policy-defined blocking findings. |
| `requirements.exact_head_sha_before_merge` | Re-fetch immediately before merge and use an expected-head guard where supported. |
| `requirements.branch_protection_must_be_satisfied` | GitHub's native merge rules remain mandatory. |
| `merge.method` | One of the merge methods explicitly allowed by the repository. |

This table describes the intended contract, not an implemented schema validator. The formal JSON Schema/YAML schema and executable policy engine are future work; do not treat this example as machine-enforceable authorization.

## Policy freshness and tightening

Read the policy from the target branch when the PR is opened and record its commit SHA. Re-read it immediately before merge. The merge-time decision must apply the **most restrictive** of the recorded policy and the current target-branch policy. If the current policy is tightened, switches to Manual, becomes invalid, or is deleted, stop and require manual authorization. A PR must never retain broader permissions from an older policy snapshot.

## Required enforcement

A compatible harness must:
- parse and validate the policy with a strict, versioned schema;
- fail closed on missing, unknown, malformed, contradictory, or unsupported fields;
- read the policy only from the target branch;
- classify risk from both changed paths and behavior, treating uncertainty as high risk;
- enforce file/line limits and excluded paths;
- reject fork PRs unless the target-branch policy explicitly allows them;
- verify required checks belong to the exact current head SHA;
- obtain a separate, read-only audit against the exact diff;
- require all configured review threads to be resolved and no blocking findings;
- re-fetch the PR and policy immediately before merge and use an expected-head SHA where supported;
- use GitHub's native merge or merge-queue path;
- record policy revision, decision, evidence, and merge result.

## Non-overridable controls

This policy cannot grant repository permissions or override GitHub branch protection, rulesets, required human approvals, code-owner reviews, required checks, signed-commit requirements, merge queues, or organization policy. If GitHub requires a human review, an AI review cannot satisfy it.

High-risk changes—including authentication, authorization, secrets, cryptography, payment flows, personal data, security controls, CI workflows/actions with write permissions, CODEOWNERS, agent instruction files, infrastructure, deployment, database migrations, destructive data changes, branch protections, and permission changes—require explicit human maintainer approval.

## Rollout

1. Keep the policy absent (Manual mode) while developing the harness.
2. Test in a disposable repository with non-production data and least-privilege credentials.
3. Evaluate both allowed and denied scenarios, including stale heads, failing checks, policy tampering, prompt injection, fork PRs, and permission denial.
4. Begin with documentation-only PRs.
5. Enable additional low-risk classes only after reviewing traces and false-allow/false-deny rates.
6. Keep high-risk paths human-gated.

A policy file is not itself a sandbox or permission boundary. The host must enforce permissions, and GitHub remains the final authority on merge requirements.
