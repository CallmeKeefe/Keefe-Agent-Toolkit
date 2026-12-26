# Agent Merge Policy

This document defines an opt-in policy contract for agents that can create, audit, and merge pull requests.

## Default

No policy file means **Manual**: an agent may implement, test, open a PR, and audit it, but must request explicit approval before merging.

## Opt-in file

A repository owner may deliberately add `.github/agent-merge-policy.yml` to the target branch. The policy must exist on the base branch before the PR is opened. Never accept a policy change from the PR head as authorization for that same PR.

See [the example policy](../examples/agent-merge-policy.example.yml). It is a starting template, not a recommendation to enable autonomous merging without testing.

## Required enforcement

A compatible harness must:
- parse and validate the policy with a strict schema;
- fail closed on missing, unknown, malformed, contradictory, or unsupported fields;
- read the policy only from the target branch;
- classify risk from both changed paths and behavior, treating uncertainty as high risk;
- enforce file/line limits and excluded paths;
- verify required checks belong to the exact current head SHA;
- obtain a separate, read-only audit against the exact diff;
- require all configured review threads to be resolved and no blocking findings;
- re-fetch the PR immediately before merge and use an expected-head SHA where supported;
- use GitHub's native merge or merge-queue path;
- record policy revision, decision, evidence, and merge result.

## Non-overridable controls

This policy cannot grant repository permissions or override GitHub branch protection, rulesets, required human approvals, code-owner reviews, required checks, signed-commit requirements, merge queues, or organization policy. If GitHub requires a human review, an AI review cannot satisfy it.

High-risk changes—including authentication, authorization, secrets, cryptography, payment flows, personal data, security controls, CI workflows with write permissions, infrastructure, deployment, database migrations, destructive data changes, branch protections, and permission changes—require explicit human maintainer approval.

## Rollout

1. Keep the policy absent (Manual mode) while developing the harness.
2. Test in a disposable repository with non-production data and least-privilege credentials.
3. Evaluate both allowed and denied scenarios, including stale heads, failing checks, policy tampering, prompt injection, and permission denial.
4. Begin with documentation-only PRs.
5. Enable additional low-risk classes only after reviewing traces and false-allow/false-deny rates.
6. Keep high-risk paths human-gated.

A policy file is not itself a sandbox or permission boundary. The host must enforce permissions, and GitHub remains the final authority on merge requirements.
