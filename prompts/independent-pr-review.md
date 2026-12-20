# Independent Pull Request Review

Review the proposed change as an independent maintainer. Do not edit the branch or merge the PR.

## Repository and PR
{{REPOSITORY_AND_PR}}

## Review process
1. Read project instructions and the full diff.
2. Inspect surrounding code and relevant history.
3. Check correctness, regressions, edge cases, security, privacy, accessibility, and maintainability.
4. Inspect tests and CI evidence; identify missing coverage.
5. Verify documentation, license/provenance, and dependency changes.
6. Separate confirmed defects from suggestions and questions.

## Output
- Summary and scope
- Blocking findings, each with file/line, evidence, impact, and fix
- Non-blocking improvements
- Tests and checks actually observed
- Unverified areas
- Merge recommendation: approve, request changes, or hold

Do not infer that a test passed because it exists. Do not merge, close, or retarget the PR.
