# Contributor Onboarding

Contributions should make agents more reliable, safer, more useful, and easier to maintain—not merely increase the number of files.

## First contribution

1. Read README.md, CONTRIBUTING.md, SECURITY.md, CODE_OF_CONDUCT.md, and docs/SECURITY-REVIEW-PIPELINE.md.
2. Browse the skill index and open issues before proposing a new capability. Use the community cybersecurity skill form for defensive security contributions.
3. Choose a small, specific issue. Avoid adding a skill that duplicates an existing one.
4. Discuss major changes before implementation.
5. Create a branch and keep the pull request focused.
6. Include sources, license evidence, tests, security findings, and known limitations.
7. Respond to review feedback and update the changelog/source register when needed.

## Good first contributions

- Fix a verified documentation error.
- Add a missing evaluation case.
- Improve a skill's trigger or stop conditions.
- Add a host compatibility test with exact versions.
- Improve a security rule with a regression test.
- Review a catalog entry against current official documentation.

## New skill proposals

Identify the concrete task, intended trigger, overlap with existing skills, required tools/permissions, expected evidence/output, and test plan. Use docs/SKILL-CARD-TEMPLATE.md and evals/skill-evaluation-template.json.

## Security reporting

Never post exploit details, credentials, private data, or proof-of-concept material in a public issue. Follow SECURITY.md and use the repository's private vulnerability reporting flow when enabled.

## Review expectations

Every skill change is checked for metadata, hidden content, suspicious instructions, scripts, secrets, provenance, and quality. CI scanning is not a guarantee. Human reviewers inspect the full diff and decide whether findings are acceptable.

## Contributor recognition

Keep author attribution in commit history and third-party notices where required. Do not remove upstream copyright or license information. Credit meaningful contributions in release notes where appropriate.
