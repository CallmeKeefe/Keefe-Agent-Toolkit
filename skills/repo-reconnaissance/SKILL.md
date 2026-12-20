---
name: repo-reconnaissance
description: Inspect an unfamiliar or existing code repository before making changes. Use before debugging, refactoring, implementing features, reviewing a PR, or continuing work from another session.
---

# Repository Reconnaissance

## Procedure
1. Confirm repository root, current branch, HEAD, and working-tree status.
2. Inspect project instructions: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/`, and relevant agent configuration.
3. Inspect README, package/build manifests, lockfiles, and architecture docs.
4. Map the relevant routes, modules, tests, and ownership boundaries.
5. Identify runtime, framework, package manager, supported versions, and platform assumptions.
6. Inspect recent commits and the diff relevant to the task.
7. Keep reconnaissance read-only: use local inspection and non-mutating baseline checks; defer state-changing actions to an explicitly scoped implementation plan.
8. Report findings before editing.

## Required report
- Verified repository and branch state.
- Relevant architecture and files.
- Existing tests and baseline results.
- Uncommitted or user-owned changes.
- Risks, missing information, and proposed plan.

## Safety
Never reset, clean, checkout over, or overwrite user changes. Do not claim to have inspected files that were not actually read.
