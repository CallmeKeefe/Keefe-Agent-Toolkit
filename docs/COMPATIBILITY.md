# Compatibility Matrix

Last checked: 2026-12-20. This matrix records documented host capabilities, not completed integration tests of this repository.

| Host / tool | Skills | MCP | Plugins / extensions | Current assessment |
|---|---|---|---|---|
| Claude Code | Native Agent Skills | Yes | Claude Code plugins and marketplaces | Documented; toolkit discovery not yet tested locally |
| Cline | Skills interface | Yes | Cline extensions/settings | Documented; toolkit discovery not yet tested locally |
| OpenAI Codex CLI / desktop | Agent Skills and plugin-packaged skills | Yes | Portable plugin format and marketplaces | Official plugin docs available; toolkit packaging not yet tested |
| Gemini CLI | Agent Skills and extension support documented | Yes | Gemini CLI extensions | Legacy/transition: official site says Gemini CLI is being replaced by Antigravity; do not treat it as a long-term baseline without checking migration status |
| Google Antigravity | MCP integration documented by supported tools | Varies by client/version | Antigravity-specific extensions | Candidate; this toolkit's skill discovery has not been verified |
| OpenCode, Cursor, VS Code agents | Varies by product/version | Varies | Host-specific | Verify current host documentation before claiming compatibility |
| DevSwarm | Not independently verified for this toolkit | Depends on configured MCP client | Depends on runtime | Unverified until a test workspace confirms discovery and execution |

| GitHub Copilot | Agent Skills for cloud agent, code review, CLI, and supported VS Code agent modes | Host-managed integrations | Copilot extensions and repository custom instructions | Documented by GitHub; toolkit discovery not yet tested |

## Compatibility levels

- **Documented**: upstream documentation explicitly describes the capability.
- **Configured**: a configuration example exists, but has not been tested here.
- **Tested**: a recorded test was run on a named version and operating system.
- **Unverified**: no reliable evidence yet.

Do not promote a row to Tested without recording exact versions, operating system, commands, and results.

## Important distinctions

- Agent Skills are portable instructions; host-specific plugin manifests are not.
- A plugin may bundle skills and MCP configuration, but it does not automatically grant permissions or authenticate accounts.
- MCP configuration does not prove that the remote service is available or that the account has access.
- A successful metadata check does not prove that a skill triggers correctly in an agent host.
