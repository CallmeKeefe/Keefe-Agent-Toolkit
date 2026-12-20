# Host Adapter Index

Adapters explain how to map the toolkit's portable content into a specific agent host. They are documentation-first until a host/version has been tested end-to-end.

| Host | Portable skills | Native extensions | Status in this repository |
|---|---|---|---|
| Claude Code | Agent Skills | Plugins, subagents, hooks, commands, MCP, LSP | Experimental first-party plugin package added; local host smoke test pending |
| OpenAI Codex | Agent Skills | Plugins and MCP configuration | Setup guidance; verify current host version |
| Cline | Skills | MCP Marketplace and host-native settings | Setup guidance; verify current host version |
| OpenCode | Skills where supported by current version | Code plugins and configuration | Documentation-only; verify current version |
| Cursor | Agent Skills / project rules where supported | MCP and Cursor-specific rules | Documentation-only; verify current version |
| Gemini CLI (legacy transition) | Agent Skills | Gemini CLI extensions, local subagents, commands, MCP | Experimental Gemini CLI-only package added; product is being replaced by Antigravity; not Antigravity-compatible; host smoke test pending |
| GitHub Copilot | Agent Skills where supported | Repository instructions, agents, MCP, extensions | Documentation-only; verify product surface |

## Adapter rules

- Keep portable Markdown separate from host-specific manifests and hooks.
- Link official host documentation and record the review date.
- Declare minimum versions, OS/runtime requirements, permissions, and setup side effects.
- Test install, update, disable, and uninstall before claiming support.
- Do not treat MCP protocol compatibility as proof that a complete plugin is portable.
- Keep credentials out of committed examples.
- Do not automatically rewrite user configuration.

## Add an adapter

Use `docs/EXTENSION-ARCHITECTURE.md` and `skills/extension-authoring/SKILL.md`. A new adapter needs a host/version matrix, official source links, a reproducible smoke test, and known limitations.
