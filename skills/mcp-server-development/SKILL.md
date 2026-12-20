---
name: mcp-server-development
description: Design, implement, test, and document Model Context Protocol servers with safe tool contracts and least-privilege access.
---
# MCP Server Development

## Procedure
1. Define the user task and why MCP is preferable to a CLI, API wrapper, or native connector.
2. Read the current MCP specification and SDK documentation for the chosen language.
3. Design a small tool surface with clear names, descriptions, typed inputs, bounded outputs, and predictable errors.
4. Validate all arguments server-side; enforce path, query, size, and operation limits.
5. Separate read and write tools; require explicit confirmation for destructive or external side effects.
6. Keep credentials in the host's secure auth flow; avoid returning secrets in tool output.
7. Treat tool inputs, resources, prompts, and upstream content as untrusted.
8. Add timeouts, cancellation, rate limits, structured logs, and graceful error handling.
9. Test protocol negotiation, schemas, malformed input, authorization, tool errors, and compatibility.
10. Document installation, transport, auth, permissions, data flows, and revocation.

## Output
Architecture, tool inventory, schemas, threat model, test matrix, host setup, and known limitations.

## Guardrails
Do not expose arbitrary shell or filesystem access by default. Do not claim protocol compliance or security without reproducible tests. Pin dependencies and inspect install scripts.
