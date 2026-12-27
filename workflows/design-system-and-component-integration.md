# Design System and Component Integration Workflow

Use when selecting a component library, connecting a design tool, or implementing a Figma/Storybook/registry-driven interface.

## Phase 0 — Reconnaissance

- Read project instructions, PRD, ADRs, package manifests, lockfiles, and current component/token architecture.
- Identify framework, versions, styling system, rendering model, platform targets, accessibility requirements, and performance constraints.
- Inventory existing components, dependencies, Figma/Storybook assets, registries, and MCP connections.
- Record the requested scope and any external-write permissions.

**Gate:** confirmed stack, scope, and existing assets.

## Phase 1 — Component ecosystem decision

- Load `ui-library-research-and-selection`, `component-library-selection`, `design-system-architecture`, `design-system-audit`, and `accessibility-audit`.
- Use the dated UI library catalogue as a discovery shortlist, then verify primary documentation and item-level licenses for the exact candidate.
- Compare only relevant styled systems, headless primitives, and source-first collections.
- Verify current documentation, version compatibility, license, maintenance, accessibility behavior, SSR/RSC support, theming, bundle impact, and migration cost.
- Recommend one primary approach and a small pilot; avoid overlapping dependencies.

**Gate:** documented recommendation and owner approval before dependency changes.

## Phase 2 — Design-tool integration

- Load `design-tool-mcp-workflows` and `tool-discovery-and-permissions`.
- Select only the needed integration: Figma for design context/variables, Storybook for component docs/tests, or shadcn MCP for configured registries.
- Verify publisher, host support, scopes, data flow, credentials, local execution, and read/write capabilities.
- Begin read-only. Obtain approval before Figma writes, package/component installation, publishing, or registry changes.

**Gate:** connection and permission scope documented; no unsupported connection claims.

## Phase 3 — Reference and component mapping

- Load `design-reference-research` and inspect the actual relevant reference flow or design frame.
- Record source, date, observed patterns, inference, and limitations.
- Map design variables to project tokens and Figma components to code components/Code Connect where available.
- Identify missing variants, interaction states, and asset rights.

**Gate:** design brief and component mapping are reviewable.

## Phase 4 — Pilot implementation

- Implement a small approved component set and one representative composed flow.
- Reuse project components and tokens; avoid raw duplicate controls.
- Preserve accessible semantics, keyboard/focus behavior, reduced motion, localization, responsive states, and error handling.
- Keep generated/copied source and third-party registry content under review.

**Gate:** pilot meets acceptance criteria and tests.

## Phase 5 — Verification

- Run lint, typecheck, unit/component/story tests, and production build as applicable.
- Test keyboard and screen-reader behavior, contrast, zoom, reduced motion, responsive layouts, and interaction edge cases.
- Compare rendered implementation against Figma screenshots at relevant viewports.
- Record exact versions, commands, screenshots/links, and any unavailable tests.

**Gate:** evidence supports adoption; otherwise revise or reject the candidate.

## Phase 6 — Documentation and delivery

- Document selected library, version, license, token conventions, component ownership, update strategy, and integration permissions.
- Update the component inventory and design-system documentation.
- Open a focused PR with decision matrix, diff, test evidence, risks, and rollback.
- Merge only after independent review, required checks, and explicit user authorization. Deployment and production changes require separate approval.

## Final report

Report the chosen/rejected options, sources, versions, permissions, components reused/added, tests, visual evidence, limitations, and decisions still requiring the owner.
