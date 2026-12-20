# Keefe Orchestrator — Claude Code Plugin

A Claude Code plugin for coordinating a main orchestrator with specialist subagents.

## Components

- `skills/orchestrate/SKILL.md`: the main orchestration workflow.
- `agents/`: planner, researcher, implementer, reviewer, QA, and security auditor.
- No hooks, MCP servers, shell installers, or third-party dependencies are bundled.

## Local test

From the toolkit repository root:

```powershell
claude --plugin-dir .\extensions\claude-code\keefe-orchestrator
```

Then invoke `/keefe-orchestrator:orchestrate <your task>`. Verify discovery with the installed Claude Code version.

## Parallel sessions

Use subagents for isolated-context research and review. For parallel code-writing, create one Git worktree per worker first. To launch a separately monitored background session, start Claude from inside that worker's worktree with `claude --bg --agent keefe-orchestrator:implementer "<task>"`, then monitor it with `claude agents`.

Do not run multiple writers in the same working tree. Background sessions consume quota independently. Default to two workers.

## Safety

Workers do not merge, deploy, publish, or change permissions. The main session owns integration and final review. Require explicit user approval before merging.
