---
name: review-layout
description: "Review a layout (screenshot, mockup, page, slide, poster, email or CSS as text) for hierarchy, type, grid and alignment, colour, contrast, spacing and imagery, measured with a script, and return a ranked list of fixes with values. Use for critique or why does it look cheap. Behaviour questions (do people get lost): check-usability. Russian: «что не так с макетом», «почему выглядит дёшево»."
---

# Review a layout

Measure first, judge second: every finding carries a number you got from the image or the CSS, and a fix written as a value. Few findings, ranked by what they cost the reader.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- The layout, and what it is for: audience, the one thing the reader must do or take away. Missing → `Assumption:` and go on.
- Image: look at it with `look.py` (step 2). Retina screenshots are 2x: halve pixel sizes to get CSS px.
- Markup or CSS as text: read sizes, colours, spacing from it; compute contrast with `color.py`; say nothing was seen rendered and what to screenshot.
- Only a description: review what is described, say it is unseen, ask for a screenshot.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Purpose and first read.** One line: what it is, for whom, the single job. Then cover the layout mentally and note what is read first, second, third.
2. **Measure the image.** Run the set, then open the PNGs it writes (`g.png`, `s.png`) and look again.
```bash
L="${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py"
python3 "$L" info layout.png
python3 "$L" gray layout.png -o g.png
python3 "$L" squint layout.png -o s.png
python3 "$L" edges layout.png
python3 "$L" palette layout.png --n 8
python3 "$L" pick layout.png 120 64 120 300
```
`gray` prints the tone bands (2–4 groups wanted); `squint` shows what dominates; `edges` lists alignment lines and near-misses; `palette` counts colours and shares; `pick` reads text and background pixels (take a thick stem or the fill, not an antialiased edge).
3. **Hierarchy.** Does `squint` show one dominant mass, and is it the main message? Count sizes, weights and accents. Checklist and norms: `references/checklists.md`.
4. **Structure and alignment.** From `edges`: how many distinct left edges, near-misses, gaps between groups. When a grid is claimed or suspected, overlay it and open the PNG:
```bash
python3 "$L" grid layout.png --columns 12 --gutter 24 --margin 80 --container 1200 --baseline 8
```
5. **Type.** Sizes, ratios between levels, line length, leading, alignment, case, tracking, font count, Cyrillic coverage (numbers: `references/norms.md`).
6. **Colour.** For each text/background pair give a ratio:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-palette/scripts/color.py" contrast "#999999" "#FFD600"
```
Check order survives in `g.png`, colour count and accent share from `palette`, meaning not carried by colour alone.
7. **Details.** Spacing steps, images (crop, stretch, resolution, text over photo), icons, borders, shadows, edge margins, targets on screens.
8. **Rank.** Keep at most seven findings. Order by effect on the reader: what blocks reading or the main message first, then structure, then polish. Merge symptoms that share one cause (symptoms table, `references/checklists.md`).

## Checks
- Every finding has a number from `look.py`, `color.py` or the CSS; no pair called readable or unreadable without a ratio.
- Every fix is a value (24 px, 1.5, #1A1A1A), not "increase" or "improve".
- Reopened `g.png` and `s.png` after the numbers; the ranking matches what they show.
- The review says what could not be checked: no rendering, no real font, no other breakpoints, no print proof.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
```
What it is, for whom: …   First read: 1 … 2 … 3 …
Findings, ranked:
1. Seen: <fact + number>. Hurts: <effect on the reader>. Fix: <value>.
Small things: one line.   Not checked: …   Assumptions: …
```
Save: `craft/design.md` → `## Review`
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- After fixes, re-run steps 2–6 and compare numbers.
- People get lost or err, not just look wrong: `check-usability`. Grid, type or palette rebuilds: `build-grid`, `set-type`, `build-palette`.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| checklists per layer, symptoms → causes → fixes | `references/checklists.md` |
| numeric norms: contrast, sizes, spacing, line length, targets, formats | `references/norms.md` |
| image measuring tool | `scripts/look.py` |
| contrast and tonal scales | `../build-palette/scripts/color.py` |
