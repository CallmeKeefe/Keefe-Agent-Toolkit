# Compatibility Matrix

Last checked: 2026-12-20. This matrix describes documented support, not a completed integration test of this repository.

| Host / tool | Skills | MCP | Plugins / extensions | Notes |
|---|---|---|---|---|
| Claude Code | Native skill support; use its documented project/user skill locations | Yes | Claude Code plugins and marketplaces | Use Claude-native plugin packaging only in a dedicated adapter |
| Cline | Skills supported through its Skills interface | Yes | Cline extensions/settings | Follow current Cline docs; do not assume Claude plugin compatibility |
| Gemini CLI | Native Agent Skills; supports `.gemini/skills` and `.agents/skills` locations | Yes, subject to host configuration | Gemini extensions | Gemini extension and subagent formats are host-specific |
| Other Agent Skills clients | Varies by product/version | Varies | Varies | Verify the host's current docs before claiming compatibility |
| DevSwarm | Not yet independently verified for this toolkit | Depends on its configured MCP client | Depends on its runtime | Treat as unverified until a test workspace confirms discovery and execution |

## Compatibility levels

- **Documented**: upstream documentation explicitly describes support.
- **Configured**: a configuration example exists, but has not been tested here.
- **Tested**: a recorded test was run on a named version and operating system.
- **Unverified**: no reliable evidence yet.

Do not promote a row to Tested without recording exact versions, operating system, commands, and results.
