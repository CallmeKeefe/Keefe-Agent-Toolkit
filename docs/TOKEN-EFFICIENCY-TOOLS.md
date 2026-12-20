# Token-Efficiency Integrations

Reviewed: 2026-12-20. These are independent upstream projects, not first-party skills.

## Ponytail

- Canonical repository: https://github.com/DietrichGebert/ponytail
- Purpose: smallest complete code change; avoid unnecessary dependencies, abstractions, and scaffolding while retaining tests, validation, security, accessibility, and error handling.
- Integration: upstream Claude Code plugin and portable skill/AGENTS.md adapters.
- License evidence: MIT. Root LICENSE blob SHA: 715d483338cea4365f0d91a27799cf61226d6bcf. Skill blob SHA observed: d64edd32265ba21cbf5270158f04e97d96925f27.
- Installation: see docs/SETUP-AND-USAGE.md and the upstream README.
- Best use: coding tasks, implementation review, over-engineering audits.

## Caveman

- Canonical repository: https://github.com/JuliusBrussee/caveman
- Purpose: concise responses while preserving technical meaning; the wider project also offers optional local proxy/tool-output compression components.
- Integration: Agent Skill installer and additional host-specific components.
- License evidence: Apache-2.0 root LICENSE. Root LICENSE blob SHA: d645695673349e3947e8e5ae42332d0ac3164cd7. Skill blob SHA observed: 9a94044529e5ee1576361c891b4a271504518e6f.
- Installation: see docs/SETUP-AND-USAGE.md and the upstream documentation.
- Best use: reducing repetitive narration and keeping responses concise.

## How they differ

| Tool | Main optimization | Does not automatically solve |
|---|---|---|
| Ponytail | Less unnecessary code and implementation work | Large prompts, MCP schemas, verbose tool outputs |
| Caveman skill | Fewer user-facing output tokens | Input tokens, tool schemas, repeated context |
| Caveman optional proxy | Can transform selected tool outputs | Must not be enabled without reviewing data flow, lossiness, compatibility, and recovery |

Do not assume published benchmark numbers transfer to your model, provider, task, or agent host. Measure a representative task before and after.

## Compatibility and conflict

- Both are third-party projects. Install from canonical upstream repositories only.
- Do not enable both as global always-on instructions by default. Their persistent style instructions may overlap or conflict.
- Test each separately on a disposable project and compare correctness, output length, and total usage.
- Keep exact code, paths, commands, identifiers, numbers, errors, negations, and safety warnings unchanged.
- Do not use terse style for complex explanations, consent requests, safety warnings, or irreversible actions.
- The toolkit does not bundle upstream files. Upstream owners retain their own licenses and trademarks.
