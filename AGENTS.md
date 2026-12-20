# Repository Instructions for AI Agents

## Before work
1. Read `README.md`, `SECURITY.md`, and the relevant skill.
2. Inspect the repository state and current branch before editing.
3. Identify the user's exact requested outcome and constraints.
4. Separate verified facts from assumptions and proposed choices.

## Evidence
- Never invent repository state, tool availability, test results, citations, version numbers, or compatibility.
- Prefer primary documentation and source repositories.
- Record URLs and checked dates for external claims.
- If a source cannot be checked, mark it unverified.
- If evidence is insufficient, say so and ask for the missing input when it blocks progress.

## Changes
- Plan before multi-file edits.
- Keep diffs minimal and explain trade-offs.
- Do not overwrite user work or discard uncommitted changes.
- Do not create commits, push, merge, deploy, delete, or modify external services unless explicitly requested for that action.
- Ask before irreversible or externally visible actions.

## Verification
- Run relevant tests where available.
- Report exact commands and results.
- Distinguish tests run from tests recommended.
- Do not say "all tests pass" if any relevant test was skipped or failed.

## Multi-agent work
- Delegate bounded tasks with explicit file ownership and output contracts.
- Avoid concurrent edits to the same files.
- Require an independent review of important changes.
- The orchestrator reconciles findings and reports disagreement rather than hiding it.


## Skill and plugin security review
- For skill or plugin changes, run tests/validate_skills.py, tests/scan_skills.py --all, and scanner unit tests.
- Review the NVIDIA SkillSpector CI artifact and record findings/dispositions.
- Never execute an untrusted skill, hook, install script, or package to inspect it.
- A clean static scan is not proof of safety or factual accuracy.
