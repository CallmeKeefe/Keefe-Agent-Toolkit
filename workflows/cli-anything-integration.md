# CLI-Anything Integration Workflow

## Purpose

Evaluate and integrate CLI-Hub or CLI-Anything when a project needs a repeatable agent-native command interface. This workflow is optional; do not add a CLI when an existing API, SDK, native connector, MCP server, or maintained CLI is a better fit.

## Phase A — Identify the need

1. Read repository instructions and the project PRD.
2. Identify the target application/system, user journey, repeatable operations, data sensitivity, and acceptance criteria.
3. Inventory existing CLIs, APIs, SDKs, connectors, and MCP tools.
4. Decide whether a CLI is materially useful; record non-goals.

## Phase B — Discover

1. Read the current CLI-Anything upstream README and host-specific plugin documentation.
2. If approved, install or inspect CLI-Hub in an isolated environment.
3. Search and inspect candidate packages; verify source, license, version, maintenance, platform, capabilities, and permissions.
4. Run supported capability checks, preflight, and doctor commands.
5. Prefer read-only discovery and dry-run. Do not bulk-install.

## Phase C — Select a path

- Adopt a suitable existing harness.
- Adapt an existing CLI/API with a small project-owned wrapper.
- Generate a new harness only when no suitable interface exists and the operations justify maintenance.
- Record the decision and alternatives.

## Phase D — Build or integrate

1. Confirm user approval for dependencies, account connections, external changes, or costs.
2. Use the current upstream CLI-Anything plugin workflow and verify command syntax from its installed help.
3. Design typed, composable commands with structured output and explicit state.
4. Separate read operations from destructive or externally visible actions.
5. Generate concise CLI documentation and a focused `SKILL.md`.
6. Add project-specific setup and removal instructions.

## Phase E — Verify

1. Run unit, subprocess, integration, JSON contract, and realistic end-to-end tests as applicable.
2. Test malformed input, missing permission, timeout, dependency failure, and partial failure.
3. Use synthetic/disposable data and least-privilege credentials.
4. Record exact versions, commands, results, and untested environments.
5. Add regression/evaluation cases; do not claim host compatibility without a real smoke test.

## Phase F — Maintain

Track upstream changes, package versions, license/security advisories, compatibility, and deprecation. Re-run preflight and tests after upgrades. Remove unused packages and credentials.

## Stop conditions

Stop if provenance/license is unclear, the package requires unexplained broad access, production data is needed for initial testing, the install path is unverified, costs are unapproved, or a destructive action lacks explicit approval.

## Final report

Need and decision · chosen integration · source/version/license · permissions/data flow · installation/preflight · test evidence · host compatibility · cost/maintenance · limitations and approval requirements.
