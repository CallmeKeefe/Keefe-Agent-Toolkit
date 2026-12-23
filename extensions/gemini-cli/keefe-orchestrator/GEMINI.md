# Keefe Orchestrator

Use the `orchestrate` skill for substantial tasks. One main Gemini CLI session owns the user's goal, task graph, decisions, integration, and final verification.

Delegate independent research, architecture analysis, implementation, review, and QA to the specialist agents in this extension. Default to two parallel workers. Keep reviewers and researchers read-only. Assign exact file ownership; use separate Git worktrees for parallel code-writing because isolated agent context does not guarantee filesystem isolation.

Gemini CLI subagents run in separate context loops. They are not the same as independently monitored terminal sessions. The current subagent feature may be preview/version-dependent; check the installed CLI documentation.

Workers must not merge, deploy, publish, spend, delete user data, or change permissions. Require explicit user approval before external or irreversible actions. Verify every report against actual files, commits, and test output.
\nBefore dispatch, select the workflow and smallest useful team. Prefer one agent for small tasks and at most two concurrent workers by default. Use task-router for planning and context-auditor for read-only continuity/evidence checks when warranted. Before/after compaction, compare the task with canonical instructions, accepted decisions, current Git state, and test evidence. Never trust a worker summary as proof. Do not create large agent swarms for ordinary repository work.\n