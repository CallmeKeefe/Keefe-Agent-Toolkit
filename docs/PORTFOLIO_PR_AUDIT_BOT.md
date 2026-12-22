# Portfolio PR Audit Bot

A reusable, conservative GitHub Actions workflow for consistent PR triage across the CallmeKeefe portfolio and future repositories.

## What it does

- Reads PR metadata, changed paths, line counts, commit checks, and combined commit status.
- Flags security-sensitive changes such as authentication, Firebase/Firestore rules, payment/webhook handling, encryption, API routes, rate limits, infrastructure, deployment workflows, and migrations.
- Detects application source changes without test/spec files, security-sensitive application/configuration changes without tests, failed or pending checks, draft PRs, merge conflicts, and unusually large changes. Workflow-only PRs are evaluated using their CI/check evidence rather than being mislabeled as application source changes.
- Applies \`audit:*\` labels and maintains one bot comment per PR with the audited head SHA and a clear HOLD/REVIEW recommendation.
- Uses only the repository-scoped \`GITHUB_TOKEN\`; it does not read secrets or execute code from the PR.

## What it deliberately does not do

- It does not auto-approve or auto-merge.
- It does not claim a passing build proves runtime correctness.
- It does not run untrusted PR code with write permissions.
- It does not treat AI-generated text or authorship detectors as a quality signal.
- It does not replace human review, security testing, preview verification, or release approval.

## Add it to a repository

Create \`.github/workflows/portfolio-pr-audit.yml\`:

\`\`\`yaml
name: Portfolio PR Audit

on:
  pull_request:
    types: [opened, reopened, synchronize, ready_for_review]

permissions:
  contents: read
  checks: read
  pull-requests: write
  issues: write

jobs:
  audit:
    uses: CallmeKeefe/Keefe-Agent-Toolkit/.github/workflows/portfolio-pr-audit.yml@main
    with:
      strict_mode: false
\`\`\`

The caller must grant \`pull-requests: write\` and \`issues: write\` if it wants labels and comments. Fork PRs may receive a read-only token under GitHub's fork security model; in that case the workflow can inspect but may not be able to write labels/comments. Do not switch to \`pull_request_target\` or check out/run fork code to bypass that restriction.

## Labels

| Label | Meaning |
|---|---|
| \`audit:hold\` | At least one automated blocker or missing evidence |
| \`audit:review\` | Human review is always required |
| \`audit:merge-candidate\` | Automated checks are green; this is not approval |
| \`audit:needs-tests\` | Source code changed without a test/spec file in the PR |
| \`audit:high-risk\` | Security-sensitive or deployment-critical paths changed |

## Recommendation logic

The bot recommends HOLD for draft PRs, merge conflicts, absent check evidence, failed/pending checks, source changes without tests, high-risk changes without tests, or oversized PRs. Otherwise it recommends REVIEW—not automatic merge.

The workflow is advisory and intentionally errs on the side of caution. Teams should tune path patterns and test conventions to their own repositories. Reusable workflow changes should be validated in a test repository before broad rollout.
