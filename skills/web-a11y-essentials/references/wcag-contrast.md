# WCAG Contrast

Source: [WCAG 2.2 — SC 1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum)

## Thresholds

| Content                                                     | AA                | AAA (SC 1.4.6) |
| ----------------------------------------------------------- | ----------------- | -------------- |
| Normal text, labels, links                                  | 4.5 : 1           | 7 : 1          |
| Large text: ≥ 24px, or ≥ 18.66px bold                       | 3 : 1             | 4.5 : 1        |
| Input borders, focus indicators, icon buttons, key graphics | 3 : 1 (SC 1.4.11) | —              |
| Disabled controls, pure decoration, logotypes               | exempt            | exempt         |

## Computing the ratio

`ratio = (L1 + 0.05) / (L2 + 0.05)`, where `L1` is the lighter color's relative luminance and `L2` the darker's. For relative luminance, linearize each sRGB channel, then take `L = 0.2126·R + 0.7152·G + 0.0722·B`. DevTools' color picker, the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/), Lighthouse, and axe all report the same number.

## Where pairs fail

- Mid-grays on white and light text on saturated color fail more often than they look.
- Placeholder, hover, focus, disabled-but-meaningful, and dark-mode tokens each need their own check.
- Text over an image or gradient needs a scrim or overlay so the ratio holds across the whole background.
- Required fields, errors, chart series, and links need a second signal besides color, such as text, an icon, an underline, or a pattern (SC 1.4.1).

Define passing color pairs once as design tokens, then reuse them.
