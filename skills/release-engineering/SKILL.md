---
name: release-engineering
description: Prepare a software release through versioning, changelog, reproducible builds, CI verification, artifact checks, rollback planning, and controlled publication.
---

# Release Engineering

## Objective
Make releases traceable, reproducible, and recoverable.

## Procedure
1. Confirm approved scope, target environment, versioning scheme, and release owner.
2. Inspect branch, working tree, diff, tags, and commit history.
3. Review changelog, migration notes, dependency changes, and third-party notices.
4. Run the documented quality gates and record exact commands/results.
5. Verify build artifacts, checksums/signatures where applicable, and provenance.
6. Review secrets, permissions, environment configuration, and deployment targets.
7. Define rollout, health checks, rollback triggers, and recovery steps.
8. Obtain explicit approval before publishing, deploying, or changing production state.
9. After release, verify the deployed version and record outcome.

## Required output
- Version and included changes.
- CI/test/build evidence.
- Artifact and provenance details.
- Deployment/rollout and rollback plan.
- Approval and post-release verification record.

## Guardrails
- Never claim a release is deployed based only on a successful build.
- Package publication, public release creation, and deployment are human-controlled release steps.
- Do not skip failed checks without documenting owner-approved exceptions.
- Protect signing keys and release credentials.
