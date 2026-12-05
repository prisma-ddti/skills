# ARIA Attributes

Source: [MDN — ARIA Attributes](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes)

A wrong ARIA value is worse than none, because it misleads the user. **States** (`aria-expanded`, `aria-checked`, `aria-pressed`, `aria-selected`, `aria-invalid`, `aria-busy`) change at runtime, so JavaScript must update them with the UI. **Properties** (`aria-label`, `aria-labelledby`, `aria-describedby`, `aria-controls`, `aria-haspopup`, `aria-required`) stay fixed.

## Most-used attributes

| Attribute          | Purpose                                        | Example                                                |
| ------------------ | ---------------------------------------------- | ------------------------------------------------------ |
| `aria-label`       | Accessible name when no visible text           | `<button aria-label="Close dialog">×</button>`         |
| `aria-labelledby`  | Name taken from other element(s) by id         | `<section aria-labelledby="t"><h2 id="t">Billing</h2>` |
| `aria-describedby` | Link supplementary description / help / error  | `<input aria-describedby="pw-help">`                   |
| `aria-hidden`      | Remove decorative content from a11y tree       | `<svg aria-hidden="true">`                             |
| `aria-expanded`    | Disclosure/menu/accordion open state           | `<button aria-expanded="false" aria-controls="menu">`  |
| `aria-controls`    | Element this control affects                   | `<button aria-controls="panel-1">`                     |
| `aria-current`     | Current item within a set                      | `<a href="/" aria-current="page">Home</a>`             |
| `aria-pressed`     | Toggle-button state                            | `<button aria-pressed="true">Bold</button>`            |
| `aria-checked`     | Checkbox/radio/switch state (custom)           | `<div role="switch" aria-checked="true">`              |
| `aria-selected`    | Selection in lists/tabs/grids                  | `<div role="tab" aria-selected="true">`                |
| `aria-disabled`    | Perceivable-but-inert control                  | `<button aria-disabled="true">`                        |
| `aria-invalid`     | Field failed validation                        | `<input aria-invalid="true">`                          |
| `aria-required`    | Field is required                              | `<input aria-required="true">`                         |
| `aria-haspopup`    | Control opens a menu/dialog/listbox            | `<button aria-haspopup="menu">`                        |
| `aria-live`        | Announce dynamic updates                       | `<div aria-live="polite">Saved</div>`                  |
| `aria-atomic`      | Announce the whole region, not just the change | `<div aria-live="polite" aria-atomic="true">`          |

## Naming rules

- A visible `<label for>` beats `aria-label`: sighted users see it too, and it survives translation.
- `aria-labelledby` wins over `aria-label`, and `aria-label` overrides the element's visible text.
- `role="presentation"` and `role="none"` take no `aria-label` or `aria-labelledby`.

## Mistakes to flag

- A `role` the element already has: `<button role="button">`, `<nav role="navigation">`.
- `aria-hidden="true"` on a focusable element: the keyboard still reaches it, but the screen reader announces nothing.
- A custom widget with ARIA but no keyboard support: no `tabindex`, no Arrow, Enter, or Escape handling.
- ARIA state that drifts out of sync with the visible UI.
