Use for: writing the CSS of a type system: units, zoom, minimum sizes, fluid sizes, text-wrap, hyphenation, numerals, dark mode, checks.

## Units and user zoom
- Leave `html` at the default (100 percent). Never `html { font-size: 62.5% }` or a px value: it overrides the reader's browser setting.
- Font sizes in `rem`; measure in `ch` or `em`; padding that follows the text in `em`; borders in `px`.
- Line height unitless (`1.5`), so it follows any size. A fixed `px` line height breaks when text is enlarged.
- Never set `max-height` or fixed `height` on text containers; 200 percent text zoom must not clip or overlap (WCAG 1.4.4, 1.4.10 reflow at 320 px).
- Text must survive the user overrides in WCAG 1.4.12: line height 1.5, paragraph space 2x size, letter spacing 0.12 em, word spacing 0.16 em. Test by applying them in a bookmarklet or devtools.
- No `user-scalable=no`, no `maximum-scale` in the viewport meta.

## Minimum sizes on mobile
| Element | Minimum |
|---|---|
| Body, input text | 16 px (input under 16 px makes iOS Safari zoom on focus) |
| Secondary text, captions | 12 px, 13–14 px better |
| Legal, timestamps | 11 px only if not essential, never for actions |
| Button and link labels | 14 px, 16 px for primary |
| Tap targets | 44x44 px (24x24 px absolute floor), text may be smaller than its target |
| Line height of tap lists | 1.3 or more, rows at least 44 px |

## Fluid type
Compute with `typescale.py --fluid MIN_VW MAX_VW`. Rules:
- Body grows at most 16 to 18 px; headings carry most of the growth.
- `clamp()` must include a `rem` term so zoom still enlarges text; max at most 2.5x min.
- Check at 320, 390, 768, 1280 and at 200 percent zoom.
- Container queries (`cqi` units) when a card or sidebar needs its own scale; viewport units alone ignore the container.

## Wrapping
```css
h1, h2, h3, blockquote { text-wrap: balance; }  /* up to ~6 lines, no orphans in headings */
p, li { text-wrap: pretty; }                   /* avoids a one-word last line */
.prose { max-width: 60ch; }
```
Both are progressive enhancement: unsupported browsers ignore them. `balance` on long paragraphs does nothing (limit of a few lines).
Add `overflow-wrap: break-word` to prose and `min-width: 0` to grid and flex children so long words and URLs do not widen the page.

## Hyphenation
```css
html { hyphens: auto; }
.prose { hyphenate-limit-chars: 6 3 3; }
h1, h2, code, .nowrap { hyphens: none; }
```
`hyphens: auto` works only with `lang` on the element or `html` (`lang="en"`, `lang="ru"`). Set `lang` on foreign-language fragments too. Use it for narrow columns and justified text; flush-left on a wide column does not need it.

## Numerals
```css
table, .price, .timer { font-variant-numeric: tabular-nums; }
.ratio { font-variant-numeric: diagonal-fractions; }
.zero { font-variant-numeric: slashed-zero; }  /* codes, IDs */
```
Tabular figures stop numbers shifting when they update. Right-align number columns; align decimals. Check the font has the feature: if not, the property does nothing.

## Dark mode
- Light text on dark looks heavier and larger: variable fonts weight 380 for 400 (350 for 300), static fonts keep 400 and drop anything under 400.
- Line height +0.05, letter-spacing +0.01 em.
- Do not use pure white on pure black: off-white (#E6E6E6–#F0F0F0) on #121212–#1A1A1A softens halation. Check pairs with `color.py contrast`; body 4.5:1 or more, and not above about 16:1.
- Small and light text suffers most: raise small text by one step, never below 13 px.
```css
@media (prefers-color-scheme: dark) { body { font-weight: 380; letter-spacing: 0.01em; } }
```
`font-optical-sizing: auto` and the `opsz` axis give small text sturdier shapes when the font has it.

## Font loading
`font-display: swap` plus a metric-matched fallback (`size-adjust`, `ascent-override`) so text does not jump. Subset to the languages in use; Cyrillic needs its own subset (`unicode-range: U+0400-04FF`).

## Verify
Open the page at 200 percent zoom and at 320 px width; paste real copy of the longest title and the longest word; count characters in three body lines (should be 45–75); turn on the WCAG 1.4.12 overrides.
