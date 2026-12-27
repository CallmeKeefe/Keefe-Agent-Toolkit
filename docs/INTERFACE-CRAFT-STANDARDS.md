# Interface Craft Standards

Last reviewed: **2026-12-27**. These are practical defaults for product UI work, not a one-size-fits-all visual theme. Apply platform conventions and user needs first.

## Product and platform authenticity

- Use a genuine product identity: app icon, product name, and coherent navigation.
- Show native status bars and system chrome only in actual native contexts or accurate device previews. Web apps should not fake an iOS/Android status bar.
- Respect safe areas, cutouts, system bars, keyboard behavior, orientation, text scaling, and platform navigation.

## Visual hierarchy and content

- Make each screen's purpose and next action obvious.
- Prefer one-line titles when they fit; allow meaningful wrapping instead of clipping.
- Use logical leading alignment; in LTR interfaces, body text is generally left-aligned.
- Keep labels short and useful. Remove repeated copy and unnecessary metadata.
- Keep essential text off busy gradients and photos; use stable surfaces and test contrast.
- Let names, translated text, and user-generated content wrap.

## Visual consistency

- Use one icon family, consistent geometry, and a real product app icon.
- Use real, relevant, licensed photos when photographs are needed. Keep aspect ratios and focal crops consistent within a content type.
- Define spacing, radii, typography, borders, and surfaces as reusable tokens.
- Use one coherent card language. Avoid unnecessary cards, nested containers, and arbitrary shadows.
- Establish hierarchy in grayscale; apply semantic color last.

## Interaction and accessibility

- Design default, hover, focus-visible, pressed/tap, selected, disabled, loading, success, and error states.
- Support keyboard navigation, touch, screen readers, reduced motion, zoom, and larger text.
- Do not make essential functionality hover-only or color-only.
- Keep forms and primary actions usable when a mobile virtual keyboard is open.
- Group settings by user goals and use progressive disclosure.

## Content and dates

- Use human-readable, locale-aware dates and times with the correct timezone.
- Prefer relative dates for quick scanning only when they are unambiguous; expose exact dates for important records.
- Use concise language without deleting information users need to make a decision.

## Verification

Inspect real rendered screens at representative mobile, tablet, and desktop sizes. Test long names, localization, large text, image crops, focus, touch feedback, keyboard occlusion, safe areas, and loading/error states. Keep screenshots and findings tied to the tested commit and viewport.

## Primary references

- [Apple Human Interface Guidelines — Design Principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- [Apple Human Interface Guidelines — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Apple Human Interface Guidelines — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Apple Human Interface Guidelines — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [Material Design 3](https://m3.material.io/)
- [MDN — Responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)

Always re-check current platform guidance and validate the actual implementation. References do not establish that a product is compliant.
