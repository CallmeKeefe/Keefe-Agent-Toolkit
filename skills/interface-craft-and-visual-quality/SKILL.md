---
name: interface-craft-and-visual-quality
description: Design and audit polished, coherent, platform-aware interfaces with clear hierarchy, consistent visual language, responsive layouts, accessible interaction states, and real-device verification.
---

# Interface Craft and Visual Quality

## Purpose

Use this skill when creating or substantially refining app screens, navigation, dashboards, settings, onboarding, responsive layouts, or a product-wide visual system. It turns visual-quality preferences into testable implementation and review criteria. Pair it with `ux-research-usability`, `design-reference-research`, `design-system-architecture`, `interaction-design`, `accessibility-audit`, `frontend-design-review`, and `responsive-mobile-qa` as appropriate.

## 1. Understand the product and platform

Before styling, inspect the PRD, target users, actual product workflows, supported platforms, framework, design tokens, app shell, and existing components.

- Identify whether the target is native mobile, responsive web, PWA, desktop, or a combination.
- Use a real app identity: a deliberate app icon, product name, navigation model, and platform-appropriate shell.
- On native platforms, respect the real system status bar, safe areas, home indicator, cutouts, and platform navigation. Do not draw a fake status bar over a web page or imitate system chrome inaccurately.
- Use actual platform conventions where they improve familiarity; do not force iOS patterns onto Android or vice versa.
- Define supported viewport sizes, text scaling, localization, RTL, input methods, and low-end device constraints.

## 2. Apply the interface craft baseline

### Hierarchy and typography

- Give each screen one clear primary purpose and a visible next action.
- Prefer concise, one-line screen titles when they fit. If a title is semantically important or too long, allow a clean wrap rather than clipping or shrinking it excessively.
- Keep body copy and information lists left-aligned in left-to-right interfaces; use logical leading alignment so RTL locales work correctly.
- Avoid placing essential text directly on busy gradients or images. Put text on a stable, sufficiently opaque surface with verified contrast.
- Use a restrained type scale and a small number of typefaces/weights. Preserve readable line length, line height, and scalable text.
- Use short, specific labels. Remove redundant helper text, repeated headings, decorative captions, and unnecessary metadata.
- Names, user-generated content, and localized strings must wrap safely. Never assume a fixed character length.

### Iconography and brand identity

- Use one coherent icon family throughout the product. Normalize size, stroke, optical weight, alignment, and filled/outline behavior.
- Use the actual product/app icon where identity is needed; do not substitute random emoji, unrelated glyphs, or a generic placeholder in a release-ready shell.
- Icons that are controls need accessible names and visible focus/pressed states. Do not rely on icon shape or color alone to convey meaning.

### Images and media

- Prefer real, relevant, properly licensed photography when a screen represents real places, people, products, or events. Do not use generic stock imagery as a substitute for meaningful content.
- Use consistent aspect ratios and crop rules within the same content type. Set focal points deliberately so faces and important subjects are not accidentally cut off.
- Provide useful alternative text for informative images; mark purely decorative images accordingly.
- Use placeholders and empty states honestly when real imagery is unavailable. Never imply generated or stock images are genuine user/customer photos.

### Spacing, surfaces, and cards

- Establish a spacing scale and reuse it. Align edges, baselines, and repeated components; keep equivalent gaps consistent across screens.
- Choose one coherent card/surface language. Do not give every card a different radius, shadow, border, or background.
- Use cards only when grouping improves scanning or communicates a meaningful boundary. Avoid nested cards, excessive bordered boxes, and card-heavy layouts that fragment one task.
- Prefer whitespace, typography, dividers, and clear grouping over extra containers.
- Keep repeated rows and image grids aligned; define crop, gap, radius, and content alignment tokens.

### Color and effects

- Establish hierarchy in grayscale before applying the color palette.
- Add color last, using semantic roles for actions, status, emphasis, and data categories.
- Verify contrast in every theme and state; never use color as the only signal.
- Avoid gradients behind important text and avoid decorative effects that compete with the task.
- Use shadows, blur, glass, and motion sparingly and consistently. Respect reduced-motion preferences and provide useful static fallbacks.

## 3. Design complete interaction states

For every interactive component, specify and verify:

- Default, hover (where relevant), focus-visible, pressed/tap, selected, disabled, loading, success, and error states.
- Clear feedback after a tap or keyboard activation; prevent ambiguous double submission.
- Visible keyboard focus, logical tab order, semantic controls, Escape behavior where expected, and no keyboard traps.
- Touch targets and spacing appropriate to the target platform and WCAG 2.2 requirements.
- No hover-only information or actions; touch and keyboard users must have equivalent access.
- Forms with clear labels, validation timing, inline errors, recovery guidance, and preserved user input where safe.

## 4. Make layouts resilient

- Test narrow and wide viewports, portrait and landscape where relevant, browser zoom, text enlargement, localization, and long names.
- Keep critical actions visible without covering content. Avoid fixed-height text containers that clip translated or enlarged text.
- For mobile web, account for virtual-keyboard resizing, safe-area insets, scroll-to-focused-input behavior, sticky footers, and focused controls obscured by the keyboard.
- For native apps, use platform keyboard-avoidance and safe-area APIs instead of guessed offsets.
- Group settings by user goal and related behavior. Use clear section headings and progressive disclosure; separate destructive or security-sensitive controls from routine preferences.
- Format dates and times in a human-readable, locale-aware way. Use relative dates only when useful; provide an unambiguous absolute date/time when context or auditability requires it. Respect the user's timezone.

## 5. Verify the rendered product

Do not approve a UI based on JSX/CSS inspection or a polished mockup alone.

1. Run the actual app and inspect the rendered interface in a browser/device preview.
2. Capture consistent screenshots at representative mobile, tablet, and desktop sizes.
3. Test real content: long names, empty/loading/error states, large text, translated strings, and dense data.
4. Exercise mouse, touch, keyboard, screen reader semantics, and mobile virtual-keyboard flows.
5. Verify focus visibility, tap feedback, contrast, image crops, alignment, spacing, wrapping, and status/safe-area behavior.
6. Run automated accessibility checks, but manually test critical journeys; automated scores are not proof of usability.
7. Check console/network errors, layout shifts, and performance on a low-end device profile.
8. Record exact viewport/device, browser, commit, screenshots, checks, defects, and untested areas.

## 6. Review checklist

- [ ] Real app identity and platform-appropriate shell; no fake system status bar.
- [ ] Clear screen purpose, concise title, and one obvious primary action.
- [ ] Left/leading-aligned readable text; long names and localized strings wrap.
- [ ] No essential text placed directly on a busy gradient/image.
- [ ] One consistent icon set and consistent icon geometry.
- [ ] Short labels and no unnecessary lines or duplicated copy.
- [ ] Real, relevant, licensed images; consistent aspect ratio and focal crop.
- [ ] Consistent spacing, alignment, surface/card language, and restrained containers.
- [ ] Human-readable localized dates and correct timezone.
- [ ] Keyboard-safe layouts, visible focus, tap states, and no hover-only actions.
- [ ] Settings grouped by user goals with sensible progressive disclosure.
- [ ] Hierarchy works in grayscale; color is added last and remains accessible.
- [ ] Responsive, large-text, reduced-motion, loading, empty, error, and disabled states verified.
- [ ] Rendered screenshots and interaction evidence reviewed on representative devices.

## Required output

Provide the target platform and constraints, key design decisions, component/state inventory, before/after screenshots when available, responsive and accessibility findings, tested interaction paths, performance observations, unresolved issues, and a prioritized remediation list.

## Guardrails

- Do not invent app identity, user photos, product claims, or platform behavior.
- Do not trade accessibility, readability, or task completion for decorative novelty.
- Do not add a design library, icon pack, animation engine, or premium asset without a demonstrated need and explicit approval for dependency/purchase changes.
- Treat the checklist as a quality baseline, not a rigid aesthetic template. Follow product context and platform conventions.
- A visual review is not a substitute for user testing.
