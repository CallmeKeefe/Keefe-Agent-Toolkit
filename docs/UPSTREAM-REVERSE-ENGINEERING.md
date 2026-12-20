# Upstream Architecture Study and Reimplementation Map

This document records how the toolkit studies public upstream projects and implements original, compatible workflows. It does not claim ownership of upstream code or imply endorsement.

## Adoption rules

- Study: inspect public documentation, interfaces, repository structure, behavior, and design rationale.
- Link: direct users to the canonical upstream project when its implementation is the right choice.
- Adapt: independently write a procedure for the same general problem without copying protected expression or code.
- Wrap: create a small adapter/configuration that invokes the upstream tool without bundling it.
- Vendor: copy exact files only after file-level license, notice, dependency, and security review.

Attribution is not permission. Public source code is not automatically public domain. Keep upstream work separate and preserve required notices.

## Reviewed ecosystem and local strategy

| Upstream | Public design/functionality studied | Keefe toolkit strategy | Status |
|---|---|---|---|
| Agent Skills specification / Microsoft Agent Skills guidance | Portable SKILL.md structure, concise metadata, progressive disclosure, safe script execution | Original validator and authoring conventions | Format guidance documented; host discovery not tested |
| Matt Pocock Skills | Focused engineering workflows and skill composition | Original planning, implementation, review, and engineering skills | Adapted conceptually; no files copied |
| obra/superpowers | Brainstorm, specification, planning, TDD, review workflow | Original discovery, planning, implementation, testing, and review playbooks | Adapted conceptually; no files copied |
| Addy Osmani Agent Skills | Engineering lifecycle, testing, security, performance, accessibility | Original specialist skills and QA procedures | Adapted conceptually; no files copied |
| VoltAgent Claude Code Skills | Skill discovery index and host-specific packaging | Catalog and provenance-first discovery, not bulk import | Link only; each skill needs review |
| UI UX Pro Max | Design-system reasoning and interface guidance | Original frontend review and design evaluation | Link/adapt general methods; no datasets copied |
| Microsoft Playwright MCP | Browser automation through structured tools | Documented MCP option plus original browser QA skill | External tool; not bundled |
| Chrome DevTools MCP | Browser diagnostics, network, console, performance | Isolated-profile example and browser QA guidance | External tool; configuration example only |
| GitHub MCP Server | Repository, issue, PR, and Actions operations | Least-privilege setup and repository workflow guidance | External tool; no server code bundled |
| Ponytail | Minimal complete implementation and anti-overengineering | Document upstream installation; preserve tests/security/accessibility | External project; not bundled |
| Caveman | Concise output style and optional tool-output compression | Documented as optional, separately tested integration | External project; not bundled |
| Exa MCP | Web search and page retrieval | Search provider comparison and source-verification process | External service; not bundled |
| Tavily MCP | Search, extract, crawl, map, research | Retrieval decision guidance | External service; not bundled |
| Context7 | Version-aware library documentation retrieval | Search strategy and docs-first workflow | External service; not bundled |
| NVIDIA SkillSpector | Static/semantic skill security analysis, risk triage, SARIF/reporting | Official scanner in CI plus transparent local checks and human review | External Apache-2.0 scanner; not reimplemented or vendored |

## NVIDIA-inspired trust pipeline

NVIDIA's public documentation separates static security, semantic deduplication, live evaluation, skill cards, and artifact signing. Keefe adopts the separation of concerns, not NVIDIA certification or signing:

1. Provenance and licensing.
2. Static hygiene plus NVIDIA SkillSpector.
3. Human review of purpose, permissions, scripts, and data flows.
4. Baseline-versus-treatment skill evaluation and factuality review.
5. Commit/PR evidence and release artifact integrity.

The toolkit does not claim NVIDIA verification, does not reproduce SkillSpector's detection engine, and does not claim its local heuristic scanner is antivirus.

## Microsoft guidance

Microsoft's public Agent Skills and GitHub Copilot documentation informs portable metadata, skill discovery, concise descriptions, and host-specific paths. Host support changes over time. The toolkit validates the portable format and documents host-specific adapters separately; it does not claim every host loads this repository automatically.

## What not to recreate

Do not copy upstream source code, prompt text, datasets, icons, trademarks, or proprietary workflows without permission. Do not recreate hosted services or bypass access controls. Prefer an upstream integration when value comes from a maintained external engine, such as a browser runtime or security scanner.
