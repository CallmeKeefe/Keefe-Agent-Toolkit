# Connector and Integration Matrix

Reviewed: 2026-12-20. This is a decision guide, not a promise that every integration is installed, free, available to every account, or compatible with every host.

## Select the integration type

| Type | Best for | Main trade-off |
|---|---|---|
| Native ChatGPT/agent connector | Supported services with managed authentication and structured actions | Availability and permissions depend on product/plan/account |
| MCP server | Standardized external tools and resources across compatible clients | Server trust, scopes, auth, and host compatibility must be reviewed |
| Official SDK/API | Application-owned integration and precise control | Requires implementation, secret management, and maintenance |
| CLI | Repeatable developer operations and concise output | Local execution and environment permissions |
| Agent-native CLI ecosystem (CLI-Hub / CLI-Anything) | Discover existing harnesses or build a tested CLI interface for an application | Package provenance, license, filesystem/network scope, host compatibility, and destructive command gates |
| Webhook/event | Asynchronous notifications and event-driven automation | Signature verification, retries, replay protection, and delivery guarantees |
| File import/export | Offline or one-time transfer | Manual freshness and validation |

## Service categories

| Category | Examples | Typical tasks | Review focus |
|---|---|---|---|
| Source control | GitHub, GitLab, Azure DevOps | Repositories, issues, pull requests, CI | Repository scopes, code privacy, write permissions |
| Project management | Linear, Jira | Issues, cycles, project status | Workspace boundaries, mutation permissions |
| Communication | Slack, Microsoft Teams | Search, notifications, collaboration | Message privacy, channel scopes, retention |
| Knowledge | Notion, Confluence, Google Drive | Search and document retrieval | Document ACLs, inherited sharing, retention |
| Design | Figma MCP, Storybook MCP, shadcn MCP/registries | Read design files, variables, components, stories, registry items; approved design writes or component installs | File/workspace access, local dev-server exposure, registry provenance, package installs, write scopes, asset rights |
| Browser QA | Playwright, Chrome DevTools, BrowserStack | Browser automation, debugging, device testing | Browser profile isolation, session data, test environment |
| Backend/platform | Supabase, Firebase, Cloudflare, Vercel | Database, auth, hosting, deployment, logs | Production separation, secret scopes, destructive actions |
| Cloud infrastructure | AWS, Azure, Google Cloud, Docker | Resource discovery and operations | Billing, IAM, production-write access |
| Data systems | PostgreSQL, SQLite, warehouses | Querying, schema inspection, analytics | Read-only roles, PII, query cost, tenant isolation |
| Observability | Sentry and platform logs/metrics | Error and performance investigation | Secret scrubbing, user data, retention |
| Research | Exa, Tavily, Context7 | Web search, extraction, current docs | Query logging, provider terms, source quality |

## Agent-native CLI selection

Use [CLI-Hub](https://github.com/HKUDS/CLI-Anything) to discover and inspect existing harness CLIs when a project has a concrete repeated operation. Use the CLI-Anything harness-generation methodology only when no suitable CLI/API/SDK/native connector/MCP integration exists and a maintainable command interface is justified. These are optional tools, not a default dependency.

Follow the [CLI-Anything Agent-Native skill](../skills/cli-anything-agent-native/SKILL.md): verify upstream source and license, inspect exact capabilities and permissions, run preflight, install only the required capability, and test in an isolated environment. Never bulk-install or infer host compatibility from a marketplace listing.

## Connector readiness checklist

Before connecting:
1. State the exact user task and operations needed.
2. Verify official publisher, canonical source, license, maintenance, and version.
3. Inspect tool schemas and classify read, write, delete, deploy, publish, and billing actions.
4. Map data sent to the service and data returned to the agent.
5. Check account eligibility, OAuth scopes, pricing, quotas, retention, and regional processing.
6. Start with a dedicated test account and read-only scope.
7. Use synthetic data; avoid production or personal records during initial tests.
8. Test malformed inputs, permission denial, rate limits, timeouts, retries, and revocation.
9. Document host/version compatibility and exact tested operations.
10. Disconnect unused integrations and review access periodically.

## Permission tiers

| Tier | Capability | Default |
|---|---|---|
| R0 | Public metadata and documentation | Allowed after source review |
| R1 | Read-only access to explicitly selected project data | Preferred starting point |
| W1 | Create/update non-critical records | Explicit task approval |
| W2 | Delete, publish, deploy, spend, alter permissions, or access production | Separate explicit approval per operation |

These tiers are a local review convention, not a feature enforced by MCP itself. Enforce permissions in the host, service account, and platform.

## Decision rule

Choose the smallest integration that solves the user task. Do not add an MCP server when a native connector or simple CLI is safer and sufficient. Never install a bundle of integrations just to increase the tool count.
