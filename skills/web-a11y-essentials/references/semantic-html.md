# Semantic HTML

Source: [MDN — Semantics](https://developer.mozilla.org/en-US/docs/Glossary/Semantics)

Ask what the content _is_ (a list, a self-contained post, a captioned figure) and pick the element that says so. Strip the CSS: the bare HTML should still read as a well-structured document.

## Elements that carry meaning

- **Landmarks:** `<header>`, `<nav>`, `<main>` (one per page, never inside another landmark), `<aside>`, `<footer>`. `<section>` usually carries a heading; `<article>` is content that stands alone, such as a post, card, or comment.
- **Headings:** `<h1>`–`<h6>` form the outline. Size comes from CSS, never from the choice of level.
- **Actions and links:** `<button>` runs an action; `<a href>` navigates. An `<a>` without `href` is not a link.
- **Disclosure:** `<details>` with `<summary>` expands and collapses with no JavaScript.
- **Data:** `<table>` with `<caption>`, `<thead>`, and `<th scope>` holds tabular data only. `<dl>`/`<dt>`/`<dd>` holds term-value pairs.
- **Media and time:** `<figure>` with `<figcaption>` for captioned media; `<time datetime>` for machine-readable dates.
- **Text:** `<strong>` and `<em>` carry importance and emphasis; `<b>` and `<i>` carry none.
- **Forms:** `<label for>` on every input; `<fieldset>` with `<legend>` for a group.

## Anti-patterns to flag

- A `<div>` or `<span>` styled as a heading, button, or link.
- `<div onclick>` as a button: not focusable, not keyboard-operable, not announced as a control.
- `<table>` used for layout.
- Several `<h1>`s, or skipped levels, used for visual hierarchy.
- An `<a>` that runs an action, or a `<button>` that navigates.
- An input without a label.
