# Contributing

Thank you for considering a contribution. The goal is a curated, dependable toolkit—not the largest possible skill collection.

## Before proposing work

- Read README.md, SECURITY.md, CODE_OF_CONDUCT.md, and docs/CONTRIBUTOR-ONBOARDING.md.
- Use the community cybersecurity skill issue form for focused defensive security proposals; check the index before proposing a duplicate.
- Never disclose vulnerability details, credentials, or private data in public issues. Follow SECURITY.md for private reporting.
- Search the skill index and open issues to avoid duplicate capabilities.
- For substantial changes, open an issue or discussion before implementation.
- Keep pull requests focused and avoid unrelated formatting or generated-file churn.

## Adding or changing a skill

1. Create skills/<skill-name>/SKILL.md with valid YAML frontmatter.
2. Use a lowercase hyphenated name matching the folder; keep the description concise and specific about what the skill does and when it should activate.
3. Define purpose, procedure, required output, tools/permissions, stop conditions, and approval gates.
4. Keep SKILL.md focused; move substantial reference material into a clearly linked references/ folder.
5. Add trigger and non-trigger examples, including an adversarial/untrusted-input case.
6. Complete docs/SKILL-CARD-TEMPLATE.md for new or materially changed skills.
7. Add an evaluation case using evals/skill-evaluation-template.json.
8. Cite upstream sources and inspect exact file-level licenses before copying material.
9. Run local checks and review the complete diff.

## Security and provenance

- Treat all contributed files as untrusted until reviewed.
- Never add secrets, real personal data, obfuscated instructions, or hidden Unicode.
- Do not include executable files, dependencies, hooks, or MCP servers without a clear need and explicit review.
- Never run an untrusted contribution to inspect its behavior.
- Declare network, shell, filesystem, credential, and external-write capabilities.
- Preserve copyright, license, and NOTICE requirements.
- Link upstream rather than copying when rights are unclear.

## Local validation

~~~powershell
python tests/validate_skills.py
python tests/scan_skills.py --all
python -m unittest discover -s tests -p "test_*.py"
~~~

CI also runs NVIDIA SkillSpector in static-only mode. Review the generated report artifact and resolve or document findings. Static scanning is best-effort, not a safety guarantee.

## Pull requests

Use the repository PR template. Include the problem, scope, changed files, source/license review, security findings, tests actually run, evaluation evidence, compatibility claims, and known limitations.

## Review and merge

Maintainers review the full diff, provenance, permissions, scanner output, quality evaluation, and contributor attribution. Critical/high security findings block merge. Medium findings require a documented human disposition. A green CI check alone is not sufficient.

Do not merge your own change without the required independent review and repository approvals.
