Use for: deciding whether to pair, pairing two typefaces, writing system font stacks and fallback stacks.

## Pairing

Default: one family, or one superfamily with a sans and a serif cut. Pair only when two roles need different voices (headings versus text, interface versus reading, numbers versus prose).

A pair works when both hold:
1. **Clear contrast** in at least one visible dimension: serif and sans, wide and narrow, geometric and humanist, light and heavy, upright and slanted. A near-miss (two similar grotesques) looks like a mistake.
2. **One shared trait**: similar x-height, similar stroke contrast or axis, similar proportions or letter width, the same designer or foundry, or the same construction logic.

Rules:
- Two roles, two families. A third family only for code or a logo.
- Set both at the same text size and compare at equal x-height; adjust the size of the secondary until the lowercase heights match, then re-set the leading.
- Do not pair two display faces, or two faces with strong personality.
- Contrast through scale and weight inside one family is cheaper and safer than a second family.
- Both must cover the script. The pair fails if the heading font lacks Cyrillic and falls back to a different design mid-line.

Test: set one heading, two lines of text, a number and a button label in the pair; if the heading and text look like the same page, pass; if they look like two documents, change the shared trait.

## System font stacks

Zero download, instant render, native feel. Use for apps, tools, admin, prototypes, and as the last fallback everywhere.

```css
font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
font-family: ui-serif, "Iowan Old Style", "Palatino Linotype", Georgia, serif;
font-family: ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
```
`system-ui` varies by platform: the result differs between macOS, Windows and Android, so brand-critical type should not rely on it. System fonts may lack ₽, ₺ or tabular figures on some platforms: check on the real devices.

## Fallback stack

Order: primary → a close system match with similar metrics → generic family. Add an emoji and a script fallback if text may include them.

```css
@font-face {
  font-family: "Body Fallback";
  src: local("Arial");
  size-adjust: 97%;          /* values from measuring both fonts */
  ascent-override: 92%;
  descent-override: 24%;
  line-gap-override: 0%;
}
body { font-family: "Brand Sans", "Body Fallback", sans-serif; }
```
- `font-display: swap` for text; `optional` where a layout shift is worse than a missed font.
- The fallback must reduce layout shift: compare x-height and average width of primary and fallback (`fontcheck.py` prints x-height) and set the override values from the measured ratios, then test with the network throttled.
- Fallback for a font without Cyrillic is a different font: state which one appears so the person can judge it.
- Preload only the one or two files used above the fold: `<link rel="preload" as="font" type="font/woff2" crossorigin>`.
