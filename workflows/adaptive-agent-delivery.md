# Adaptive Agent Delivery Workflow

Use this workflow for substantial tasks where routing, context continuity, or multi-agent coordination materially affects delivery.

1. **Intake:** extract the user's goal, deliverable, acceptance criteria, constraints, non-goals, risk, and approval boundaries.
2. **Reconnaissance:** inspect project instructions, current Git state, existing changes, relevant decisions, and tests. Do not overwrite user work.
3. **Route:** select the narrowest matching workflow and load only the necessary skills. Use `adaptive-agent-routing`.
4. **Check context:** establish canonical memory sources and an initial context checkpoint. Use `context-integrity-watchdog` for long-running, resumed, or compaction-prone work.
5. **Decide delegation:** compare independent tasks against coordination cost. Choose single-agent execution when sufficient.
6. **Set capacity:** compute a conservative worker cap from ready independent tasks, host support, user cap, quota, local resources, and lead capacity. Default to at most two concurrent workers; use more only with evidence and explicit rationale.
7. **Build task graph:** define dependencies, task IDs, role, exact ownership, read/write permissions, expected artifacts, acceptance criteria, and validation.
8. **Dispatch:** send concise task contracts and relevant canonical references. Read-only workers may share a repository view; parallel writers need separate worktrees.
9. **Monitor:** detect stalls, duplicated work, context loss, contradictions, unsupported claims, quota pressure, and resource pressure. Cancel or queue low-value tasks.
10. **Checkpoint:** persist verified decisions, changed files, branch/commit, test outcomes, blockers, and next action before compaction or handoff.
11. **Verify:** independently inspect every worker claim, source, changed file, commit, test output, and artifact.
12. **Integrate:** one lead owns merge of worktrees/branches, conflict resolution, combined diff, and final tests.
13. **Review:** request independent code/security/UX review proportional to risk. Resolve findings with evidence.
14. **Approval:** workers never merge, deploy, publish, spend, delete user data, or change permissions. Obtain explicit user approval for externally visible or irreversible actions.
15. **Report:** distinguish verified, reported, assumed, and blocked work; include exact checks, remaining risks, PR/commit status, and next action.

**Exit condition:** the requested deliverable and acceptance criteria are verified, or the remaining blockers are clearly reported. Agent count is not a success metric.
