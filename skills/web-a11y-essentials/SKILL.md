---
name: web-a11y-essentials
description: Web accessibility for semantic HTML, ARIA, and WCAG contrast. Use when writing or reviewing markup or UI components (HTML, JSX, TSX, Svelte), choosing text or UI colors, or when accessibility, screen readers, keyboard access, or WCAG come up, even if accessibility was not requested.
---

# Web A11y Essentials

Build **native first**: a native element carries its role, focus, and keyboard behavior for free. ARIA only changes what assistive technology announces and adds no behavior, so `<div role="button">` still needs `tabindex`, Enter and Space handling, and click logic that `<button>` already has.

## Steps

1. **Markup.** Pick the element that describes the content, not the one that looks right. For landmarks, headings, lists, tables, forms, and the anti-patterns to flag, read [references/semantic-html.md](references/semantic-html.md).
2. **ARIA.** Add it only where no native element fits. Before writing `role=` or `aria-*`, read [references/aria-attributes.md](references/aria-attributes.md). A custom widget follows its [APG pattern](https://www.w3.org/WAI/ARIA/apg/patterns/) and keeps its ARIA state in sync with the UI.
3. **Contrast.** Compute the ratio for every text and UI color pair you style, including hover, focus, disabled, placeholder, and dark-mode variants. Thresholds and edge cases are in [references/wcag-contrast.md](references/wcag-contrast.md).
4. **Check.** The work is done when every item below holds.

- [ ] One `<main>`, one `<h1>`, no skipped heading levels, and landmarks for top-level regions.
- [ ] Every control is a native `<button>`, `<a href>`, or form element; a custom one is focusable, keyboard-operable, and has a role with synced state.
- [ ] Every input has a `<label>` (or `aria-labelledby`); errors use `aria-describedby` plus `aria-invalid`.
- [ ] Every meaningful image has a descriptive `alt`; decorative ones have `alt=""`.
- [ ] No ARIA repeats what the native element already provides.
- [ ] Text meets 4.5:1 (3:1 for large text), UI boundaries and focus indicators meet 3:1, and color is never the only signal.
- [ ] A keyboard-only pass reaches and operates everything, with visible focus in a logical order.

## Neighbouring skills

- **[modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/main/skills/modern-web-guidance)**, when installed: check it before building a dialog, popover, disclosure, custom select, or form validation. A current native API (`<dialog>`, `popover`, `<details>`) often replaces a hand-built ARIA widget.
- **[frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)**, when installed: it owns the visual direction. This skill checks that the chosen palette, type, and states stay readable and operable.
