Use for: starting values for size, measure, leading, tracking, alignment, paragraphs and hierarchy; punctuation and numerals; print specifics. Latin script; for Russian see `cyrillic.md`, for CSS mechanics see `screen-css.md`.

## Order of decisions
Typeface (`choose-typeface`) → body size → measure → leading → alignment → paragraphs → tracking → hierarchy → fix bad line ends last. Changing one revisits the next: a longer line needs more leading; a bigger x-height looks bigger at the same size.

## Starting values

| Parameter | Screen | Print |
|---|---|---|
| Body size | 16 px minimum, 17–20 px for long reading | 9–11 pt book and report; 8–9 pt dense reference; 11–12 pt for older readers |
| Measure | 45–75 characters, aim 66; 30–40 em | same; 7–10 words |
| Body leading | 1.4–1.6 (24 px at 16) | 1.2–1.3 (10/12.5) |
| Leading, long measure | add 0.05 per 10 characters above 66 | same |
| Leading, headings | 1.1–1.25 above 2x body; never below 1.05 | same, 1.0 for display |
| Leading, small text (12–13 px, 7–8 pt) | 1.5–1.6 | 1.3 |
| Tracking, lowercase text | 0 | 0; never loosen |
| Tracking, capitals and small caps | +0.05 to +0.10 em | same |
| Tracking, display above 3x body | -0.01 to -0.02 em | -1 to -2 percent |
| Tracking, light on dark | +0.01 em | +0.01 em |
| Paragraph signal | one: space of 0.75–1 line, or 1 em indent; never both | same |
| Space above heading vs below | above 1.5–2x below, so the heading sticks to its text | same |

Measure shrinks with size: a 28 px lead paragraph runs 40–50 characters; a 12 px caption 30–45.

## Alignment
- Flush left for anything longer than three lines. Rag: no wedges, no staircases, no single short word as the last line; fix by rewriting, then hyphenation, then width.
- Justified only with hyphenation on and a measure of 50 characters or more; under 35 characters it opens gaps and rivers. Print justified: word spacing 80–120 percent, letter spacing within ±2 percent.
- Centred: up to three lines (titles, quotes, buttons). Break by meaning, not by width.
- Flush right: labels beside numbers, right-to-left scripts.
- First paragraph after a heading has no indent.

## Hierarchy
- Few levels, clearly different: 3 in a document, 5 at most in a system. Adjacent sizes under 1.2x apart read as a mistake, not as two levels.
- Build emphasis in this order: space, weight, size, then colour, case, italics. One signal is enough; bold plus caps plus colour shouts.
- Bold inside text: 600–700 against a 400 body; italics for titles and terms, not for whole paragraphs.
- Underline means link on screen. Do not use it for emphasis.
- Use real heading levels (`h1`–`h6`), lists and `p`; level by structure, size by style. Never skip a level.
- Captions, labels, footnotes: one size down from body (-1 step), same leading step as body.

## Punctuation and numerals (Latin)
- Curly quotes “ ” ‘ ’; apostrophe is ’. Hyphen - joins, en dash – ranges (10–20) and relations, em dash — breaks a sentence (spaced or not: choose one per document).
- Ellipsis as … (one character). Multiplication ×, minus −, not x and hyphen.
- Non-breaking space between a number and its unit (`16&nbsp;px`, `5&nbsp;kg`) and in dates (`3&nbsp;May`).
- Tables, prices, timers, anything aligned in columns: tabular lining figures. Running text: proportional figures, old-style only where the typeface offers them and the text is literary. Capital-heavy text and codes: lining.
- Small caps and real italics come from the font; faux versions (browser-synthesised) distort. Check `font-synthesis: none` when the family lacks a style.
- Abbreviations and acronyms in running text: small caps or +0.03 em when more than 4 capitals in a row.

## Print specifics
- Sizes and leadings come from `typescale.py --print`: every leading is a multiple of half the body leading so text aligns across columns.
- Margins and module heights: `build-grid`.
- Footnotes and captions at 70–85 percent of body on a leading that divides the body leading (6.5 on 13).
- Check proofs at 100 percent on paper; screen preview misjudges 8–9 pt text.
- Hyphenation: at least 2 letters before and 3 after the break, no more than 2 consecutive hyphenated lines, never in headings.

## Quick diagnosis of "hard to read"
| Symptom | Likely cause | Change |
|---|---|---|
| Eye loses the next line | measure over 75, or leading under 1.35 | `max-width` in ch; leading +0.1 |
| Text looks grey and dense | size under 16 px, leading tight, light weight | size up, weight 400 |
| Headings do not stand out | steps under 1.2x apart | scale with ratio 1.25 or more |
| Gaps in text | justified on a short measure, no hyphens | flush left or hyphens on |
| Wall of text | no paragraph signal, no subheads | space between paragraphs, subheads every 150–250 words |
| Dark page glows | pure white on black, thin weight | off-white, weight 380–400, leading +0.05 |
