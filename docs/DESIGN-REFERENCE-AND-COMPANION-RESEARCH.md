# Design Reference and AI Companion Research

Last researched: **2026-12-23**. This is a curated starting point, not an endorsement or claim that every tool has been installed or tested. Recheck upstream documentation, pricing, availability, and licenses before adoption.

## Design research and workflow references

| Resource | What it contributes | Disposition |
|---|---|---|
| [Mobbin](https://mobbin.com/) | Searchable real-world mobile/web screens, flows, UI elements, and animations | Reference library; respect account access, terms, and screenshot rights |
| [Figma Claude Skills](https://www.figma.com/resource-library/claude-skills-for-design/) | Figma context, design generation, library generation, token sync, and accessibility handoff skill references | Official workflow reference; use Figma MCP only when a real Figma file/workspace is available |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searchable design-system guidance, palettes, typography, patterns, and stack-aware recommendations | Candidate upstream skill; MIT root license checked; install from upstream or adapt original procedures |
| [Designer Skills](https://github.com/julianoczkowski/designer-skills) | End-to-end design process: grill-me, design brief, IA, tokens, tasks, frontend design, design review | Candidate upstream plugin/skill pack; Apache-2.0 root license checked; upstream install preferred |
| [Anthropic frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Distinctive art direction and non-generic frontend generation | Official skill reference; check current repository and license before redistribution |
| [Snyk UI/UX skills article](https://snyk.io/articles/top-claude-skills-ui-ux-engineers/) | Comparative overview of frontend-design and design-system workflow skills | Secondary discovery source, not a license authority |
| [AITMPL Skills](https://www.aitmpl.com/skills/) | Discovery directory for agent skills | Index only; review each upstream source and license |
| [Claude Cowork Design & Creative](https://claudecowork.im/resources/categories/design-and-creative) | Discovery index for design and creative skills/plugins | Index only; review each upstream source and license |
| [Collective Brain Skills](https://collectivebrain.de/en/skills/) | Additional skill discovery | Index only; verify individual provenance and compatibility |
| [7 Claude Code Design Skills](https://medium.com/@julian.oczkowski/7-claude-code-design-skills-that-follow-a-real-design-process-b871b8673d05) | Process-oriented design workflow discussion | Secondary article; inspect upstream repository for actual implementation |

## AI companion and learning references

| Resource | Relevant patterns | Cautions |
|---|---|---|
| [OpenAmika](https://github.com/zeekk0/OpenAmika) | Live2D character, voice interaction, long-term memory, provider abstraction, desktop-pet mode | Root LICENSE is MIT, but Live2D Cubism Core, character identity, voice, and model assets have separate terms. Local setup documents an NVIDIA GPU with 8 GB+ VRAM and substantial storage. Study architecture and interaction; do not assume the full stack is suitable for low-end devices. |
| [Brilliant](https://brilliant.org/) | Interactive visual learning, one concept at a time, guided problem-solving, feedback without immediately revealing answers | Study learning interaction patterns, not proprietary content or branding |
| [Figma design resources](https://www.figma.com/resource-library/) | Design-system and component workflow references | Product-specific assets remain subject to their own rights |

## REA: reverse-engineering agent plugin

- Repository: [morluto/rea](https://github.com/morluto/rea)
- Documentation: [REA installation](https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md)
- License: MIT root license checked.
- Plugin version reviewed: 7.1.0 (the manifest inspected during this research).
- Claude Code install documented upstream:
  ```text
  /plugin marketplace add morluto/rea
  /plugin install rea@rea
  ```
- Verify installation with `claude plugin list` and the Claude Code `/mcp` command. The plugin's REA MCP server and skill are separate from provider/analysis-engine setup.
- Do not also run a second REA setup registration for the same Claude client; upstream warns this can start duplicate REA servers.
- REA is for lawful research, education, interoperability, preservation, and analysis of software the user owns or is authorized to examine.
- Use it to inspect OpenAmika's architecture and authorized Avenra/toolkit behavior, not to bypass licensing, access controls, or protections.

## Licensing notes

- OpenAmika's root LICENSE is MIT, but its LICENSE file explicitly carves out separate Live2D Cubism Core terms and character/brand rights; model and voice assets have separate terms.
- REA root LICENSE is MIT.
- UI UX Pro Max root LICENSE is MIT.
- Designer Skills root LICENSE is Apache-2.0.
- A repository root license does not automatically cover every bundled model, font, asset, vendor library, or hosted service.
- This toolkit currently adds original procedures and links only; it does not vendor upstream skill source or third-party assets.

## Recommended reusable workflow

Use `design-reference-research` → `design-reference-to-delivery` → `visual-critic`. For an educational AI companion, add `metacognitive-companion-design` and the Companion Experience Designer role. Select tools only after confirming the project needs them.
