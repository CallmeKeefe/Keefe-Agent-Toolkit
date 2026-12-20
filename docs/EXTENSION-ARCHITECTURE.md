# Agent Extension Architecture

Agent extensions are host-specific packages. A skill, subagent, hook, plugin, command, MCP server, and IDE extension are different things. This repository keeps portable content separate from host-specific adapters.

## Extension building blocks

| Building block | Responsibility | Portability |
|---|---|---|
| Agent Skill | Reusable task procedure and knowledge | Often portable when the host supports the Agent Skills format |
| Role / subagent | Specialist task, context, and output contract | Host-specific configuration |
| Prompt template | Reusable task brief with variables | Portable text; behavior depends on host/model |
| Command | User-invoked shortcut or workflow | Host-specific |
| Hook | Deterministic lifecycle automation | Host-specific and potentially privileged |
| MCP server | External tools/resources | Protocol-level interoperability; auth and host behavior vary |
| Plugin / extension | Package of host-native components | Host-specific manifest and lifecycle |
| CLI / SDK adapter | Calls an external tool or service | Depends on runtime and environment |

## Repository layout

- `skills/`: first-party portable Agent Skills.
- `agents/`: role definitions; adapters may map them to host-native subagents.
- `workflows/`: ordered human/agent procedures.
- `prompts/`: copy-ready task templates.
- `mcp/examples/`: credential-free MCP configuration examples.
- `adapters/`: host-specific setup and compatibility notes.
- `extensions/`: packaging conventions and future host-native bundles.

## Compatibility contract

Every adapter or extension must declare:
- Target host and tested version.
- Supported operating systems and runtime requirements.
- Installation, update, disable, and uninstall behavior.
- Files created or modified and whether changes are reversible.
- Permissions, network access, local execution, and data flows.
- External services, account eligibility, cost, and terms.
- Known limitations and exact tests performed.

Do not claim universal compatibility because two hosts both support MCP or Markdown skills.

## Safe extension lifecycle

1. Discover the official format and current version.
2. Inspect the manifest and all referenced files.
3. Review license, provenance, dependencies, hooks, and scripts.
4. Identify permissions and side effects.
5. Test in an isolated project with synthetic data.
6. Validate install, update, disable, and uninstall.
7. Record host/version and results.
8. Publish a versioned release with rollback instructions.

## Security boundaries

- Skills and prompts are instructions, not permission boundaries.
- Hooks and scripts execute with host/OS permissions.
- MCP servers can expose data and mutate external services.
- Plugin installation may execute code or alter configuration.
- The host's actual permissions, service scopes, and operating-system controls are authoritative.

Require explicit approval for production deployment, destructive actions, external writes, publishing, billing, and permission changes.

## Current status

This repository currently provides portable skills, role prompts, workflows, prompt templates, MCP examples, and host setup guidance. It does not yet publish a universal installable plugin bundle. Host-native packaging should be added only after a specific host/version has been tested end-to-end.
