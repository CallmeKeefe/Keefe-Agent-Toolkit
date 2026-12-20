---
name: dependency-supply-chain-review
description: Review package dependencies, lockfiles, licenses, provenance, lifecycle scripts, vulnerabilities, and update risk before adding or upgrading dependencies.
---

# Dependency and Supply-Chain Review

## Objective
Reduce avoidable dependency, licensing, and build-chain risk without treating every advisory as exploitable.

## Procedure
1. Inspect package manifests, lockfiles, package manager, runtime versions, and existing update policy.
2. Identify direct, transitive, optional, development, and platform-specific dependencies.
3. Check package identity, official repository, maintainer continuity, release cadence, and provenance where available.
4. Review advisories using authoritative databases and the project's actual dependency graph.
5. Inspect install/build lifecycle scripts, native binaries, postinstall behavior, and unexpected network access.
6. Check license metadata and repository license; flag missing, custom, or incompatible terms for human review.
7. Prefer supported versions and minimal dependency additions; compare built-in platform features before adding packages.
8. Run the project's existing audit, tests, build, and lockfile consistency checks where authorized.
9. Record exceptions, mitigations, and upgrade/removal recommendations.

## Required output
- Dependency and lockfile scope.
- Findings with package, version, dependency path, advisory/license source, reachability, and impact.
- Recommended action: update, replace, remove, mitigate, or accept with owner approval.
- Commands run and exact results.

## Guardrails
- Do not install or execute an unfamiliar package merely to inspect it.
- Do not delete or regenerate lockfiles without understanding the package manager and project state.
- Assess exploitability only after checking affected code paths, configuration, and runtime reachability.
- Do not copy package source or assets into this repository without file-level license review.
- Never paste secrets into package registries, issue trackers, or public scanners.

## References
Use OSV, GitHub Advisory Database, package-manager documentation, and the relevant upstream project's security policy.
