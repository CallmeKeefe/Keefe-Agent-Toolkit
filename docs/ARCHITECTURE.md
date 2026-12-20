# Architecture

## Layers

1. **Skills** — portable procedures in `skills/`, following the Agent Skills `SKILL.md` convention.
2. **Workflows** — ordered human/agent processes in `workflows/`.
3. **Role definitions** — reusable prompts and responsibilities in `agents/`.
4. **MCP examples** — credential-free examples in `mcp/`; actual connections are configured per host.
5. **Host adapters** — setup guidance for Claude Code, Cline, Gemini CLI, and other clients.
6. **Source registry** — attribution, licensing, and provenance in `SOURCES.md`.

## Why not one giant plugin?

Skills can be portable, but plugins, hooks, subagents, and MCP configuration are host-specific. A universal plugin manifest does not make a Claude plugin installable in Cline or Gemini CLI. This repository therefore keeps a canonical skill library and documents native adapters separately.

## Suggested execution flow

Research → clarify → inspect → design/specify → plan → implement → test → independent review → human approval → release.

## Evidence contract

Every material conclusion should be labeled as one of:
- **Verified** — directly supported by inspected source, repository state, or executed test.
- **Inferred** — a reasoned conclusion from available evidence.
- **Assumption** — temporarily accepted but not yet checked.
- **Recommendation** — a proposed course of action.
- **Unknown** — evidence is unavailable or insufficient.

For claims about external facts, attach a source URL or primary artifact where practical. A URL alone does not prove that the source supports the claim.


## Trust and quality layer

Skill packages are reviewed through provenance/licensing, static security checks, human semantic review, and task evaluation. CI uses a local heuristic scanner and NVIDIA SkillSpector in static-only mode. These checks do not grant permissions, prove malware absence, or establish that a skill improves model output. See docs/SECURITY-REVIEW-PIPELINE.md.
