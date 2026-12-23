# Keefe Orchestrator — Gemini CLI Extension

> **Transition warning:** Gemini CLI's official site announces that Gemini CLI is being replaced by Antigravity. This package targets the Gemini CLI extension format only; it is not compatible with Antigravity unless a separate adapter is implemented and tested.

This extension adds the `/keefe:orchestrate` command, an on-demand orchestration skill, and eight specialist subagents.

## Link locally

From the toolkit repository root:

```powershell
gemini extensions link .\extensions\gemini-cli\keefe-orchestrator
```

Restart Gemini CLI, then verify with `/extensions list` and `/agents list`. Invoke `/keefe:orchestrate <your task>`.

## Notes

Gemini CLI subagents run in isolated context loops; they are not equivalent to independently monitored terminal sessions. The host currently documents subagents as preview/under active development. Verify behavior against your installed version.

Parallel code-writing requires separate Git worktrees and non-overlapping file ownership. Default to two workers. The task-router and context-auditor roles are read-only and should be invoked only when task complexity or continuity risk warrants them. Workers cannot merge, deploy, publish, or change permissions.
