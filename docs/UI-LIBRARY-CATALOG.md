# UI Library and Design Resource Catalogue

Last reviewed: **2026-12-27**. This is a discovery catalogue, not an endorsement, benchmark, or instruction to install every candidate. Confirm current versions, item-level licenses, framework compatibility, pricing, and maintenance before use.

## Candidate catalogue

| Resource | Category and useful fit | Compatibility / delivery | License and adoption caveats |
|---|---|---|---|
| [affectUI](https://www.affectui.com/docs/introduction) | React components, screens, blocks, illustrations, and motion for AI products and SaaS | Source-first TSX; shadcn CLI or manual copy; agent tooling documented | Site lists a free MIT subset and paid Pro content. Verify the exact item's license and plan before use. |
| [Libraries.dev](https://libraries.dev/introduction) | Focused visual-effect libraries such as border effects, thinking indicators, voice effects, and image transitions | npm components wrapping existing markup; several GPU-backed effects | Published npm libraries are MIT; Pro content, skills, Studio, and models have separate terms. Review runtime cost and fallbacks. |
| [Bencho](https://bencho.dev/about) | Interactive React blocks and micro-interactions, including dashboards, charts, and controls | Live previews and source copy; Pro MCP capability | Free blocks are MIT; Pro source and MCP are separately gated. Verify each block and dependency. |
| [BoardUI](https://www.boardui.com/getting-started) | React design system for dashboards, agent interfaces, tables, and data-rich layouts | React 19 / Tailwind CSS v4; copied React + Tailwind source; React Aria behavior | CLI is MIT, but installed BoardUI source has separate license terms. Confirm exact component license before redistribution. |
| [beUI](https://beui.dev/about) | Animated React/Next.js components and a React Native collection | Web: React, TypeScript, Tailwind CSS v4, Framer Motion; Native: Reanimated | Free component source is MIT; Pro templates/blocks have separate terms. Check reduced-motion and keyboard behavior in the actual composition. |
| [Transitions.dev](https://transitions.dev/detail.html?doc=introduction) | Motion system, transition library, component builder, and codebase motion review | CSS/React options, builder, skill, and motion-agent workflow | Confirm the license and free/Pro boundary for each transition and generated component before copying. |
| [Arc UI](https://uiarc.dev/docs) | React components, blocks, and app screens designed for AI-assisted frontend work | TSX/CSS modules; shadcn registry, MCP, Markdown docs | Free components are MIT; Pro source has separate terms and redistribution restrictions. |
| [Kobra](https://kobra.systems) | React components with tuned motion, micro-interactions, and interface sound | Tailwind CSS and Base UI; source-first components and agent tooling | Paid component collection with a separate free Figma kit. Verify current price, item terms, and accessibility behavior independently. |
| [Evil Charts](https://evilcharts.com/docs) | Design-led animated chart components for React and shadcn-style interfaces | Recharts/SVG and Apache ECharts/Canvas implementations | Official docs describe the project as open source; verify the exact repository/package license and dependencies before reuse. Choose renderer per chart workload. |

## Additional foundations worth comparing

These are broader foundations and tooling, not direct substitutes for the catalogue above:

- [shadcn/ui](https://ui.shadcn.com/docs) — source-first component registry and local ownership model.
- [Base UI](https://base-ui.com/) — unstyled accessible React primitives.
- [Radix Primitives](https://www.radix-ui.com/primitives) — low-level accessible React primitives.
- [React Aria Components](https://react-spectrum.adobe.com/react-aria/components.html) — accessible interaction components and hooks.
- [Motion](https://motion.dev/docs/react) — React animation and gesture library; avoid introducing a second animation engine without a reason.
- [Storybook](https://storybook.js.org/docs) — component development, documentation, and visual/test workflows.
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) — accessibility success criteria; validate the composed product, not only library claims.

## Apply the selected library with consistent product craft

Use the [Interface Craft Standards](INTERFACE-CRAFT-STANDARDS.md) and the `interface-craft-and-visual-quality` skill after choosing a library. A component collection does not define the whole product: establish the app shell, typography, icon family, spacing, image treatment, color semantics, complete interaction states, responsive behavior, and keyboard safety as one coherent system. Verify the rendered application rather than assuming library demos prove product quality.

## Selection notes

1. Start with the project's existing framework, tokens, and component inventory.
2. Choose a primary component foundation; add one specialist motion/effects/chart resource only when it solves a real gap.
3. Check SSR/RSC compatibility, bundle cost, low-end device performance, keyboard and screen-reader behavior, reduced motion, localization, and responsive states.
4. Treat each component, template, icon, sound, model, and asset as a separate licensing/provenance check.
5. Preview generated/copied files before installation. Require approval for package changes, premium source, MCP connections, design-file writes, and purchases.
6. Keep the catalogue current: re-check docs, changelogs, releases, licenses, and pricing before each adoption.

## Research limitations

- Feature counts and pricing can change; this catalogue intentionally avoids treating counts as quality scores.
- Marketing accessibility statements require independent testing in the actual application.
- No packages were installed, no MCP servers were connected, and no component source was copied while compiling this catalogue.
- No visual, performance, accessibility, or compatibility benchmark has been run across these candidates.
