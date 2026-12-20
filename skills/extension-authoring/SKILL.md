---
name: extension-authoring
description: Build maintainable agent-host extensions with correct manifests, skills, hooks, subagents, configuration, permissions, and release practices.
---
# Agent Extension Authoring

## Procedure
1. Identify the target host and exact supported version; extension formats are not universally portable.
2. Read current official extension documentation and inspect a minimal official example.
3. Define the extension's user problem, scope, components, permissions, and non-goals.
4. Separate portable skills from host-specific hooks, agents, commands, and MCP configuration.
5. Use the smallest manifest and dependency set that solves the task.
6. Make setup reversible and avoid implicit global configuration changes.
7. Validate manifest schema, paths, command availability, and version constraints.
8. Test install, update, uninstall, missing dependencies, denied permissions, and failure recovery.
9. Document data access, network behavior, telemetry, and external side effects.
10. Publish versioned releases with changelog, provenance, compatibility matrix, and rollback notes.

## Output
Host/version target, manifest, component inventory, permissions, installation lifecycle, tests, release notes, and compatibility caveats.

## Guardrails
Never label a host-specific extension as universal. Do not run hooks or installers during review. Keep privileged operations opt-in and require approval for external writes.
