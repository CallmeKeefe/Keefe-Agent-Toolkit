# Prompt Library

Reusable prompt templates for common software tasks. Copy a template, fill its variables, and adapt it to the project's real constraints.

## Principles
- Prompts define a task contract; they do not grant permissions.
- Keep trusted instructions separate from untrusted source material and tool output.
- Prefer one clear outcome and explicit acceptance criteria.
- Do not include credentials, private customer/student data, or proprietary material.
- Record model, host, version, and evaluation evidence when comparing prompt behavior.
- Ask before deployments, purchases, data deletion, external writes, or merges.

## Templates

| Template | Use |
|---|---|
| [User intent and product brief](user-intent-brief.md) | Turn an ambiguous request into a clear product outcome |
| [UI/UX audit](ui-ux-audit.md) | Review a product experience across design, accessibility, and usability |
| [Frontend architecture review](frontend-architecture-review.md) | Inspect frontend structure and rendering decisions |
| [Backend and API security review](backend-api-security-review.md) | Review backend boundaries, APIs, data, and security |
| [Project launch and readiness audit](project-launch-and-readiness-audit.md) | Run a comprehensive product, UX, cross-platform, security, privacy, and release audit |
| [MCP/connector evaluation](mcp-connector-evaluation.md) | Evaluate an external tool before connecting it |
| [Independent PR review](independent-pr-review.md) | Review a proposed change without editing it |
| [Component library and design MCP audit](component-library-and-design-mcp-audit.md) | Evaluate UI libraries, Figma/Storybook/registry MCP, permissions, and adoption evidence |

Templates are starting points, not universal checklists. Remove irrelevant sections and add project-specific requirements.
