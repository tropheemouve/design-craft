---
name: build-grid
description: "Build a column, modular or baseline grid for print or screen and test a layout against it: columns, modules, gutters, margins, vertical rhythm, CSS. Use when laying out a magazine, report, book, deck, poster, catalog, landing page or dashboard, when margins and columns must be calculated, or when a screenshot should be checked against a grid. Type sizes and line length: set-type. Russian: «сделай сетку», «посчитай поля и колонки»."
---

# Build a grid

A grid comes from the content: body text sets the vertical step, the mix of blocks sets the number of columns. Calculate it, then test it on the real layout.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- Medium and size: page format in mm, or viewport widths in px.
- Content mix: long text, how many image sizes, tables, captions, cards.
- Body type size and leading. Missing → `Assumption:` 9/12 pt for print, 16–18 px at line-height 1.5 for screen.
- A layout image, when the task is to check a layout or find its grid: start at step 5.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Pick the grid type** from the content: one column for continuous reading; 2–4 columns for blocks of several widths; modules (columns × rows) for many images or repeated units; a baseline grid on top when lines must match across columns. Table: `references/choosing-a-grid.md`.
2. **Pick the count.** The fewest columns that produce every block width needed.
3. **Print: calculate, never by hand.**
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/grid.py" --page 210 297 --margins 17 30 22 12 --columns 4 --rows 5 --size 9 --leading 12 --gutter 12 --text-span 2
```
Margins: top, bottom, inner, outer, mm. Type, leading, gutter: pt. A module holds a whole number of text lines; the remainder goes to the bottom margin. Report the row step and the picture height as the script names them. Take sizes and guide positions from the output; on a warning change the parameters and rerun. Margin proportions and matching captions and headings to the text step: `references/print-grid.md`.
4. **Screen: calculate each breakpoint** (usually 390, 768, 1440).
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/grid.py" screen --width 1440 --columns 12 --gutter 24 --margin 80 --container 1200 --font 17 --text-span 7
```
It prints span widths, the line-length estimate and the CSS rule. Defaults per viewport, spacing scale, what collapses when: `references/screen-grid.md`.
5. **Test on the layout.** With an image of the layout, overlay the grid and open the PNG it writes:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" grid layout.png --columns 12 --gutter 24 --margin 80 --container 1200 --baseline 8
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" edges layout.png
```
Block edges must sit on column edges. `edges` lists the real alignment lines and flags near-misses of a few pixels. Print page: add `--page 210 297`, lengths in mm. To find the grid of an existing layout, run `edges` first and fit columns to the strongest lines.
6. **Place the content.** Which blocks take which spans; where headings, captions, folios or navigation sit; the one element allowed to break the grid.

## Checks
- Every number in the answer comes from script output.
- The body text span gives 45–75 characters per line.
- Captions, headings and gaps are multiples of the text step (print) or the spacing unit (screen).
- No image to test on: say the grid is untested and give the overlay command.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Grid type and why, one line → numbers (print: mm and pt; screen: CSS per breakpoint) → placement by spans → what may break the grid → assumptions → what was tested and what was not.
Save: `craft/design.md` → `## Grid`.
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Type sizes and scale on this grid: `set-type`. Arranging the blocks: `build-composition`.
- Checking the finished layout: `review-layout`.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| grid type, number of columns and modules | `references/choosing-a-grid.md` |
| print: margins, module math, matching sizes, spreads | `references/print-grid.md` |
| screen: viewports, spacing scale, CSS patterns | `references/screen-grid.md` |
| calculator (print; `screen` mode) | `scripts/grid.py` |
| overlay and alignment lines | `../review-layout/scripts/look.py` |
