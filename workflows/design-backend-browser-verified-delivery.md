# Design, Backend, and Browser-Verified Delivery

1. **Reconnaissance:** inspect repository instructions, runtime, routes, design system, tests, deployment configuration, and current branch.
2. **Research:** use design-reference-research for consequential visual decisions; record sources and access limits.
3. **Design plan:** critique the existing UI, rank issues, define acceptance criteria, and preserve the product's identity.
4. **Backend plan:** map API/data boundaries, authorization, migrations, provider calls, and failure modes.
5. **Implementation:** assign independent research/review tasks to subagents; isolate parallel writers by worktree and file ownership.
6. **Local verification:** start the project using its documented command, wait for readiness, and run unit/integration tests.
7. **Browser verification:** use Playwright CLI/MCP or Chrome DevTools MCP to inspect real rendered pages, responsive states, console, network, and computed styles.
8. **Hosted verification:** if authorized, inspect the exact preview deployment and runtime logs; do not assume a deployment tool grants local access.
9. **Independent review:** request separate code, security, accessibility, and visual reviews; resolve findings or document accepted risks.
10. **Delivery:** update changelog, state, tasks, sources, and AI usage records; report commit SHA, checks, screenshots, environment, and limitations.

## Approval gates
Never merge, deploy, modify production resources, rotate credentials, run destructive migrations, or publish externally without explicit owner approval.
