---
name: frontend-architecture
description: Design maintainable frontend structure, rendering boundaries, state, routing, performance, accessibility, and failure handling.
---
# Frontend Architecture

## Procedure
1. Inspect the current framework, routes, rendering model, dependencies, and project conventions.
2. Map user journeys to pages, layouts, components, and data boundaries.
3. Decide server/client rendering and state ownership based on actual interaction and data needs.
4. Define loading, error, empty, offline, and permission states.
5. Keep domain logic separate from presentation where that improves testability.
6. Minimize global state, client JavaScript, duplicated fetching, and unnecessary dependencies.
7. Establish form validation, safe rendering, navigation, focus management, and accessible semantics.
8. Review caching, bundle size, image/font loading, and Core Web Vitals with measurements.
9. Define unit, component, integration, accessibility, and end-to-end coverage.
10. Record architecture decisions and migration risks.

## Output
Component/route map, data and state flow, rendering decisions, performance budget, accessibility plan, test strategy, and trade-offs.

## Guardrails
Do not rewrite a working stack without evidence. Do not claim performance or compatibility improvements without reproducible measurements.
