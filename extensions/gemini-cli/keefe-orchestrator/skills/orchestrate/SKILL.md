---
name: orchestrate
description: Coordinate substantial work through a main lead, bounded parallel subagents, task ownership, worktree isolation, independent review, and verified integration.
---

# Keefe Orchestrator

## Lead responsibility
The main Gemini CLI session owns the request, task graph, shared decisions, integration, and final report. Subagents are specialists, not independent project owners.

## Before delegation
1. Inspect project instructions, Git status, branch, recent commits, and existing user changes.
2. Define acceptance criteria, non-goals, and stop conditions.
3. Split only independent tasks and default to two parallel workers.
4. Assign exact read/write scope and one owner per file.
5. Resolve shared interfaces before implementation.

## Available specialists
- `planner`: task graph, dependencies, acceptance criteria.
- `researcher`: read-only repository and primary-source research.
- `implementer`: bounded changes within assigned files.
- `reviewer`: independent read-only diff review.
- `qa`: test strategy and reproducible validation.
- `security-auditor`: defensive, read-only security review.

## Parallel implementation
Separate context does not isolate files. Create a distinct Git worktree and branch for every parallel writer. Do not let two agents edit the same working tree or file. Keep the main session responsible for integrating worktrees and resolving conflicts.

## Worker report
Require task ID, status, summary, files read/changed, commit/worktree, exact commands and results, evidence, risks, and follow-up.

## Verification
Check the actual diff, not only worker summaries. Run the repository's relevant tests and security checks. Commission an independent reviewer after integration. Preserve failed checks and unresolved issues in the final report.

## Approval boundaries
No worker may merge, deploy, publish, spend, delete user data, or change permissions. Require explicit user approval before external or irreversible actions. Merge only after final review, required checks, and an unchanged expected PR head.
