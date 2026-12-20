# Responsive and Mobile UI Quality Assurance

## Test layers

1. **Static inspection** — layout rules, breakpoints, semantic HTML, keyboard handling, focus, reduced motion.
2. **Browser viewport emulation** — test a small, representative set of narrow, medium, and wide viewports.
3. **Interaction testing** — touch-sized controls, navigation, forms, scrolling, dialogs, keyboard, and error states.
4. **Accessibility checks** — names/roles, focus order, contrast review, labels, headings, and automated checks where available.
5. **Physical-device validation** — confirm important flows on a real phone when available.

## Required reporting distinctions

- “Tested at 390×844 in Chromium emulation” is acceptable when that is what happened.
- “Tested on an iPhone” is not acceptable unless a real iPhone was used.
- “Mobile responsive” should not be claimed based on one screenshot.
- Report browser, viewport, device mode, operating system, test route, and known gaps.

## Practical viewport set

Use representative widths rather than testing every possible dimension:
- 320–360 CSS px: narrow phones
- 375–430 CSS px: common phone widths
- 600–800 CSS px: tablet / compact landscape
- 1024 CSS px: small laptop / tablet landscape
- 1280–1440 CSS px: desktop

These are test targets, not a claim that all devices share these exact dimensions.

## Visual evidence

Capture screenshots for:
- initial page state;
- key workflow states;
- opened navigation/menu/dialog;
- validation/error states;
- long content and scroll positions.

Store only synthetic test data. Avoid names, messages, or personal details from real users.

## Low-resource setup

- Run one browser engine and one browser session first.
- Disable parallel workers on the local machine.
- Prefer Chromium initially; add Firefox/WebKit in CI or when a cross-browser bug warrants it.
- Keep screenshots limited to the changed pages and important states.
- Do not install Android Studio solely for routine responsive checks.

## Physical Android device

If an Android phone is available, use Chrome remote debugging or a trusted device-testing service after reviewing account eligibility, privacy, cost, and permissions. A physical device can reveal touch, browser chrome, keyboard, performance, and viewport issues that desktop emulation cannot fully reproduce.

## Acceptance checklist

- [ ] No horizontal overflow at tested widths.
- [ ] Primary navigation works with touch and keyboard.
- [ ] Forms remain usable when the on-screen keyboard is open.
- [ ] Dialogs and menus fit within the visible viewport.
- [ ] Focus remains visible and logical.
- [ ] Text remains readable without forced zoom.
- [ ] Images/media do not break layout.
- [ ] Reduced-motion preference is respected.
- [ ] Screenshots are captured for critical states.
- [ ] Emulation and physical-device results are clearly distinguished.
