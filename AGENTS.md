# Repository Instructions for AI Agents

## Before work
1. Read README.md, SECURITY.md, the relevant skill, and the workflow selected for the task.
2. Inspect the repository state and current branch/base SHA before editing.
3. Identify the user's exact requested outcome, acceptance criteria, constraints, non-goals, and approval boundaries.
4. Separate verified facts from assumptions and proposed choices.

## Design before substantial implementation

For a new system, multi-module feature, external integration, AI-enabled feature, authentication/authorization change, schema migration, scaling work, or consequential production change:
1. Run system design before coding. Use the system-design-architecture skill and system-design-first-secure-delivery workflow.
2. Inspect the real system and document appropriate context/container/component views, data flows, boundaries, contracts, workload assumptions, non-functional requirements, alternatives, and operational consequences.
3. Threat-model and review security/privacy before implementation. Convert material risks into controls and tests.
4. Define UX, accessibility, and usability requirements from user tasks. Use cognitive/HCI principles as context-dependent hypotheses, then validate them with evidence.
5. For AI work, select model, reasoning effort, agent role, tools, and workflow separately. Define evaluation cases and thresholds before release.

For trivial, isolated, reversible edits, use a brief impact note instead of full architecture ceremony. Keep process proportional to risk.

## Security and verification gates

1. Treat security as a lifecycle requirement: baseline/design review before implementation, implementation review, independent review of the combined diff, and post-fix re-review on the new exact commit.
2. Apply least privilege. Review authentication, authorization, input/output boundaries, dependencies, secrets, provider data flows, CI/CD, and privacy where relevant.
3. Run tests and safe security checks appropriate to the change. Record tool/version, command, scope, exclusions, and exact result.
4. Use independent read-only code/security/UX/AI evaluation reviews when risk warrants them. Prefer clean context or a different model/provider where practical; disclose when independence is limited.
5. After a fix changes the relevant diff, re-run affected checks and re-review the latest head SHA. Earlier results do not automatically apply.
6. Critical/high confirmed security findings block merge/release; medium findings require documented owner disposition. Never claim a change is fully secure.

## Evidence
- Never invent repository state, tool availability, test results, citations, version numbers, or compatibility.
- Prefer primary documentation and source repositories.
- Record URLs and checked dates for external claims.
- If a source cannot be checked, mark it unverified.
- If evidence is insufficient, say so and ask for missing input when it blocks progress.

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
- The orchestrator reconciles findings and reports disagreement rather than hiding them.
- Choose models and effort by task risk and measured capability; do not assume a role is an independent model or that an effort setting is supported.

## Skill and plugin security review
- For skill or plugin changes, run tests/validate_skills.py, tests/scan_skills.py --all, and scanner unit tests.
- Review the NVIDIA SkillSpector CI artifact and record findings/dispositions.
- Never execute an untrusted skill, hook, install script, or package to inspect it.
- A clean static scan is not proof of safety or factual accuracy.
