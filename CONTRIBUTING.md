# Contributing

## Contribution principles

- Prefer small, composable, testable changes.
- Keep instructions tool-agnostic unless a file is explicitly under a host adapter.
- Cite upstream sources for borrowed workflows and preserve all license notices.
- Never add secrets, real personal data, or credentials.
- Do not claim a workflow is tested until the documented acceptance test has run.

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md`.
2. Add YAML frontmatter with `name` and a clear, specific `description`.
3. Keep the main procedure concise; place long references in a `references/` subfolder.
4. State required tools, permissions, inputs, outputs, stop conditions, and approval gates.
5. Include evidence and uncertainty requirements.
6. Add or update a source entry in `SOURCES.md` if upstream material influenced the skill.
7. Run `python tests/validate_skills.py`.
8. Test in each claimed host and update `docs/COMPATIBILITY.md`.

## Pull requests

Include:
- problem and intended outcome;
- files changed;
- sources and license review;
- tests actually run and their results;
- known limitations and untested hosts.
