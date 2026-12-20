# Multi-Agent Delivery Workflow

1. Understand the user outcome, constraints, acceptance criteria, and approval boundaries.
2. Inspect project instructions, branch, working tree, recent commits, and existing tests.
3. Decide whether parallel work is worthwhile; default to two workers.
4. Build a dependency graph and assign exact file ownership.
5. Dispatch read-only research and architecture tasks first.
6. Resolve shared decisions and publish interface contracts before implementation.
7. For parallel writers, create one branch and Git worktree per task.
8. Collect structured reports; verify actual changes and evidence.
9. Integrate changes centrally and resolve conflicts.
10. Run tests and security checks; commission independent review of the combined diff.
11. Fix findings and rerun affected checks.
12. Open/update a PR with scope, evidence, risks, and test results.
13. Obtain explicit user approval before merge, deploy, release, or other external action.
