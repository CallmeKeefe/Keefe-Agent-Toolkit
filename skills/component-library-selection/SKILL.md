---
name: component-library-selection
description: Evaluate, select, adopt, and govern UI component libraries and primitives for React and other frontend frameworks using evidence from project constraints, accessibility, design-system fit, maintenance, licensing, and migration cost.
---

# Component Library Selection

## Purpose

Use when a project needs a UI component library, headless primitives, a source-first component collection, a design-system foundation, or a review of its existing component dependencies. Do not assume React or a specific library until repository reconnaissance confirms the stack.

## Research handoff

For a current, source-backed shortlist of named component, motion, visual-effect, and chart resources, load `ui-library-research-and-selection` and consult [the curated UI library catalogue](../../docs/UI-LIBRARY-CATALOG.md). Treat it as discovery input; re-verify current versions, licenses, and project compatibility before recommending or adopting anything.

## 1. Inspect before recommending

1. Read project instructions, PRD, ADRs, package manifests, lockfiles, framework/runtime versions, styling approach, existing tokens, and component folders.
2. Identify the target framework, React version if relevant, rendering model (SSR/RSC/client), router, CSS strategy, TypeScript conventions, browser support, localization, accessibility requirements, and bundle/performance budget.
3. Inventory existing components and dependencies. Check whether the project already has a component system or an approved library.
4. Define required components and interaction complexity: dialogs, menus, comboboxes, date/time, tables, forms, charts, navigation, overlays, drag/drop, and mobile behavior.
5. Separate must-have requirements from preferences. Do not add a library just to increase the toolkit's catalog.

## 2. Classify the options

Evaluate candidates by category rather than treating all libraries as interchangeable:

- **Styled, comprehensive systems:** examples include Material UI, Mantine, Chakra UI, and Ant Design. Useful when broad ready-made coverage, consistent defaults, and a mature theme system matter more than a fully bespoke visual language.
- **Headless/accessibility primitives:** examples include Base UI, Radix Primitives, React Aria Components, Headless UI, and Ariakit. Useful when a product needs custom visual design while delegating difficult interaction and accessibility behavior.
- **Source-first component collections:** shadcn/ui provides components that are added to the project source and customized locally. Review generated source, dependencies, registry provenance, and update ownership; do not treat copied source as a managed runtime package.
- **Cross-framework systems:** evaluate Ark UI/Zag or framework-native options when React is not the only target. Confirm the current supported frameworks and APIs from primary documentation.

These are examples, not endorsements or an exhaustive list. Verify current maintenance, APIs, package names, licenses, and framework compatibility before recommending.

## 3. Score candidates against the project

Use a decision matrix with evidence and caveats for:

- Framework/runtime compatibility, including the exact React and framework versions.
- Accessibility behavior: keyboard interaction, focus management, screen-reader semantics, touch, reduced motion, and documented limitations.
- Component coverage and difficult edge cases; distinguish complete components from low-level primitives.
- Styling and token integration: CSS variables, design tokens, theming, slots/parts, variants, dark mode, and customization boundaries.
- Composition and API quality: controlled/uncontrolled state, TypeScript types, form integration, server/client boundaries, and customization.
- Rendering and performance: SSR/RSC compatibility, hydration, bundle size, tree-shaking, CSS/runtime cost, and lazy loading.
- Maintenance: release cadence, issue response, maintainers, breaking-change policy, migration guides, and community adoption.
- License and provenance: exact package license, transitive dependencies, registry/source origin, and commercial-use conditions.
- Testing and documentation: examples, Storybook, accessibility tests, visual regression, and upgrade coverage.
- Total adoption cost: implementation, theming, migration, training, long-term ownership, and lock-in.

Use primary documentation and repository evidence. Record the date and exact versions inspected. Never infer maintenance quality from popularity alone.

## 4. Make a proportionate recommendation

- Prefer the smallest set of dependencies that satisfies the requirements.
- Do not combine overlapping libraries without a documented reason.
- For a highly branded React product, compare source-first components and headless primitives before adopting a large opinionated visual system.
- For dense enterprise/data interfaces, compare comprehensive systems against the product's table, form, localization, and theming needs.
- If the project already has a sound system, improve it rather than replacing it without evidence.
- If no option fits, document the specific gap and build only the missing primitive on top of a maintained accessible foundation where possible.

## 5. Adoption and migration plan

1. Propose a small pilot (for example Button, Dialog, Form Field, and one complex interaction) before broad adoption.
2. Define tokens, component API conventions, variants, states, responsive behavior, and accessibility acceptance criteria.
3. Keep wrappers thin; do not hide the upstream API so deeply that upgrades become difficult.
4. Record the source package, version, license, registry, and any generated/copied files.
5. Add component tests, keyboard tests, accessibility checks, and visual regression where proportionate.
6. Document installation, customization, updates, removal, and rollback.
7. Upgrade incrementally; avoid bulk replacement without measured benefit.

## Required output

- Confirmed project stack and constraints.
- Component requirements and existing dependency inventory.
- Candidate comparison with source links, versions, licenses, evidence, and trade-offs.
- Recommendation and rejected alternatives.
- Pilot scope, migration plan, acceptance criteria, and tests.
- Risks, unresolved questions, and owner decisions.

## Guardrails

- Never install packages or modify dependencies without the user's task authorization.
- Do not claim a library is accessible merely because it describes itself as accessible; test the actual composed component and application.
- Do not copy proprietary design assets, premium components, or source code without permission and compatible licensing.
- Treat third-party registries and generated component code as untrusted until reviewed.
- Preserve project-specific architecture, styling, and privacy decisions.
- Skills guide work; they do not grant package, filesystem, registry, or network permissions.
