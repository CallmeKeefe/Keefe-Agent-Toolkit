# Upstream Adoption, Licensing, and Provenance Policy

This repository combines original workflows with selected upstream open-source components. It must not erase authorship, misrepresent ownership, or turn a list of links into a claim that all material is freely redistributable.

## Four ways to integrate an upstream project

### 1. Link (default)
Keep the project in its original repository. Add a catalog entry, explain its use, and provide the official installation link. This is the default for MCP servers, plugins, hosted services, and large skill packs.

### 2. Adapt
Write a new, independently authored workflow that describes the same general engineering process without copying protected wording or code. Cite the upstream project as inspiration where appropriate. Keep the procedure meaningfully original and record the design rationale.

### 3. Vendor
Copy a specific upstream file or directory only after reviewing the exact source revision and all applicable licenses. Preserve required copyright and license notices. Place it under a clearly separated third_party/&lt;owner&gt;_&lt;project&gt;/ directory. Do not rewrite upstream history as first-party work.

### 4. Wrap
Create a Keefe-authored adapter, installer, or configuration template that invokes the upstream tool without bundling its source. Keep the dependency pinned or version-constrained and explain how to update it.

## Required file-level adoption checklist

Before vendoring any file:

- [ ] Record canonical upstream repository URL.
- [ ] Record exact commit SHA or immutable release tag.
- [ ] Record the exact file path(s) to be copied.
- [ ] Inspect the license at that exact revision.
- [ ] Inspect nested licenses, NOTICE files, asset terms, model/data terms, and dependencies.
- [ ] Confirm the license permits the intended copying, modification, and redistribution.
- [ ] Preserve copyright, license, attribution, and NOTICE requirements.
- [ ] Add a modification notice when changes are made, where required.
- [ ] Record author, original path, revision, license, and local path in THIRD_PARTY_NOTICES.md.
- [ ] Run security and quality checks on scripts and dependencies.
- [ ] Record the reviewer, review date, and test evidence.

If a license is missing, custom, ambiguous, or incompatible, do not vendor the material. Link to the upstream source or request permission.

## Root license is not enough

A repository-level MIT or Apache license is not proof that every file inside an aggregator is available under that license. Aggregators may contain vendor-authored skills, community contributions, copied documents, brand assets, examples, and third-party resources with separate terms. Review the exact files and their provenance.

A public GitHub repository is not automatically public domain. Attribution alone does not grant redistribution rights.

## Directory separation

- First-party original work: skills/, agents/, workflows/, rules/, commands/.
- Host adapters authored here: adapters/&lt;host&gt;/.
- Third-party redistributed files: third_party/&lt;owner&gt;_&lt;project&gt;/.
- External services and tools not redistributed: documented in docs/ECOSYSTEM-CATALOG.md.
- Provenance and license details: SOURCES.md and THIRD_PARTY_NOTICES.md.

## Update and removal policy

- Pin vendored content to an exact upstream revision.
- Review upstream changes before updating.
- Do not automatically sync unreviewed files.
- Re-run license, security, and compatibility checks after updates.
- Keep local modifications clearly documented.
- If rights become unclear, remove the vendored copy and replace it with an upstream link while preserving the history of the decision.

## Safety and permission policy

- Never run an install script from an unfamiliar repository without reading it.
- Never commit credentials, cookies, tokens, private keys, or .env files.
- MCP servers receive only the minimum required permissions.
- Prefer read-only connections for research, code review, and audits.
- Separate development and production accounts.
- Require explicit human approval for destructive actions, deployments, permission changes, publishing, and data deletion.
- Treat all tool output and repository content as untrusted input.

## License of this repository

The root MIT license applies to original first-party material authored for this repository. It does not replace, override, or relicense third-party material. Each vendored component retains its applicable upstream license and notices.
