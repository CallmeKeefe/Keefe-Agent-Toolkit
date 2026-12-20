# Extension Packages

This directory is reserved for **reviewed, host-specific extension packages**. The current repository release does not claim to provide one universal installable plugin.

## Why this is separate

A plugin format is defined by its host. Claude Code plugins, Codex plugins, OpenCode code plugins, and Cline configuration are not interchangeable. Portable skills and prompts remain in their own directories.

## Package requirements

Every package must include:
- Target host and tested version.
- Native manifest validated against the host's current schema.
- Clear README with install, update, disable, and uninstall steps.
- Exact skills, agents, commands, hooks, MCP servers, and dependencies included.
- Permission, network, filesystem, credential, and data-flow declarations.
- Source/license provenance for every bundled third-party file.
- Smoke tests and compatibility limitations.
- Version and changelog.

## Safety rules

- No hidden hooks or automatic external writes.
- No credentials in manifests or examples.
- No broad filesystem or shell permissions by default.
- No production deployment or destructive action without explicit approval.
- Do not copy upstream files unless file-level licensing and notices are verified.

## Current status

No host-native package is published here yet. Use the portable skills, prompts, role definitions, and workflows directly until a specific adapter has been validated.
