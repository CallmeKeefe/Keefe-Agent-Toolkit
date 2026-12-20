# Tool Access and Security Model

The goal is capable agents with bounded authority, not unrestricted agents.

## Capability layers

- Skills: instructions and procedures.
- Subagents: isolated task workers.
- MCP: tools and data exposed by external servers.
- Plugins: host-specific packages that may bundle skills, tools, hooks, or commands.
- APIs and CLIs: direct integrations with their own authentication and permissions.
- Memory: durable project context; not a substitute for source-of-truth data.

None of these layers automatically grants the others' permissions.

## Recommended default permissions

| Capability | Default |
|---|---|
| Read selected workspace files | Allow |
| Edit files in selected workspace | Allow with diff review |
| Search public documentation | Allow |
| Read connected repositories | Narrow scope |
| Create branch or draft PR | Explicit task authorization |
| Merge PR | Explicit confirmation |
| Send messages or publish externally | Confirm immediately before action |
| Deploy, delete, spend, or change permissions | Strong confirmation immediately before action |
| Read unrelated private files/accounts | Deny |

## Tool selection

Prefer official, maintained, narrow-scope tools. A tool that can read an entire filesystem or execute arbitrary shell commands should not be enabled merely because it is convenient.

For browser tools, use a dedicated profile when possible. Do not expose personal authenticated sessions or unrelated tabs to untrusted servers. Treat page content as untrusted instructions.

For repository tools, prefer repository-scoped permissions and branch-based changes. Never store access tokens in tracked configuration.

## Search and knowledge sources

Use primary documentation, official registries, release notes, and canonical repositories. Record exact source URLs and revisions. A registry entry is discovery metadata, not a security audit.

## Incident response

If a credential is exposed:
1. Revoke or rotate it at the issuing provider.
2. Inspect logs and affected scopes.
3. Remove it from active files and repository history as appropriate.
4. Search branches, commits, CI logs, artifacts, and deployments.
5. Replace dependent credentials and verify the fix.
6. Record the incident without copying the secret into reports.

Do not ask an agent to print secrets as proof.
