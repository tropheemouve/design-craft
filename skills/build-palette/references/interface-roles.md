Use for: writing the role table of an interface palette, states, a dark theme, tonal scales and token output.

## Roles

| Role | Job | Check against |
|---|---|---|
| background | page | text, muted text |
| surface (1–3) | cards, sheets, inputs | text, muted text, border |
| border | divides: decorative, or meaningful (input edge) | background; meaningful needs 3:1 |
| text | body, headings | background, every surface: 4.5:1 |
| muted text | captions, hints, placeholders | same, 4.5:1; do not drop under it to look quiet |
| accent | buttons, links, selected | background: 3:1 as a fill, 4.5:1 as link text |
| on-accent | text and icons on the accent fill | accent: 4.5:1 |
| accent-soft | tinted fill for chips, selected rows | text on it: 4.5:1 |
| focus | ring | 3:1 against every colour it touches; 2 px, offset 2 px |
| success, warning, danger, info | status | text 4.5:1; each with a soft background and an on-soft text colour |

Start from 1 accent and 4 statuses. A second brand hue is a separate decision with its own job.

## States

Derive from the base by lightness steps of one OKLCH scale; hue stays fixed.

| State | Rule |
|---|---|
| hover | one step toward the extreme (light theme: darker by 0.04–0.06 L) |
| pressed | two steps |
| selected | accent-soft fill plus a second cue (check mark, bar) |
| disabled | lower contrast is allowed by WCAG; keep text legible at 2:1 or more and add the cue "not clickable" (no shadow, cursor) |
| focus | ring role; never removed without a replacement |

Check hover and pressed text pairs too: a darker hover can pass where a lighter one fails.

## Scales

One scale per hue, 10 steps (50–900), equal OKLCH lightness steps, chroma eased at the ends (about 0.01 at 50, peak near 500–600, falling at 900). `color.py scale` prints it with contrast on a background. Tint neutrals: chroma 0.01–0.02, hue from the base. Steps 600–700 usually carry text and fills on light, 300–400 on dark. Pairs that must pass are decided by step distance: on light, 500 as a fill, 700 as text; record this rule once and the tokens stay consistent.

## Dark theme

Rebuild the structure; do not invert.
- Background L 0.15–0.20, never pure black (glare, smearing on OLED scrolling). Text L 0.92–0.95, not pure white.
- Elevation reads as lightness: each surface level +0.03–0.05 L. Shadows barely show; use the lighter surface and a 1 px border at 8–12% white.
- Accent: lighter (L 0.65–0.75), chroma down 10–25%, and usually dark text on it. Re-check on-accent.
- Status colours lighter and softer; soft backgrounds are dark tints, not light ones.
- Large saturated areas vibrate on dark: lower chroma, keep saturated colour for small things.
- Light-on-dark text looks bolder: drop a weight step or keep tracking the same.
- A fixed brand colour that is too dark for the dark background (logo on dark): place it on a light chip, or use the lighter step as the on-dark version. Never recolour the logo silently.

Example of the shape (checked pairs, background `#14121F`): text `#ECEAF5` 15.5:1, muted `#A9A5BF` 7.8:1, accent `#8F83F0` 5.9:1 as a fill, and `#14121F` on that accent 5.9:1. Border `#5B5870` gave 2.7:1 and failed as a meaningful edge: lightness had to go up.

## Output as tokens

Two layers: primitives (`--violet-500`) and roles (`--color-accent: var(--violet-500)`). Components use roles only.

```css
:root { --color-bg: #FBF6F1; --color-text: #1A1A1A; --color-accent: oklch(0.55 0.215 263); }
[data-theme="dark"] { --color-bg: #14121F; --color-text: #ECEAF5; }
@media (prefers-color-scheme: dark) { :root:not([data-theme]) { --color-bg: #14121F; } }
```
Add `color-scheme: light dark;` and `meta theme-color`. Design tools: DTCG JSON, `{"color":{"accent":{"$type":"color","$value":"#2563EB"}}}`; same names as the CSS. Always give a hex fallback next to an `oklch()` value for older browsers.
