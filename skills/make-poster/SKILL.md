---
name: make-poster
description: "Make a finished poster, playbill, flyer or cover from a short request: finds ideas, picks a poster school (Swiss, Polish, object poster, constructivist, Japanese, punk), draws four different posters, looks at them, throws out the weak, redraws the best and hands over the finalists with a recommendation. Use whenever a poster has to be made or made beautiful, even if the request is one line and names no style. Composition sketches only: build-composition. Russian: «сделай афишу», «нарисуй плакат», «постер для мероприятия»."
---

# Make a poster

A poster is one idea seen from across the street. The first idea is the one everybody has, so the work goes in rounds: many ideas, four real drawings, a hard look, a redraw, a choice.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- The facts that must be on it, word for word. Missing facts stay out or become `[confirm]`; never invent a slogan, a sponsor, a price.
- Format: assume 3:4 at 900 × 1200 px if none is given, and say so.
- A style, photo or brand given by the person outranks the choice of school below.
- Do not stop to ask. Make the posters, then ask at most two questions.

## Steps
All seven steps run every time, on any model and for a one-line request: the first drawings are material, not the result. A reply without a comparison sheet and a finished `check` is not ready.
Work in a folder of its own: `a.html`, `b.html`, `c.html`, `d.html`, each a single file with inline SVG.

1. **Ideas on paper** (`references/ideas.md`). Write down the five pictures the topic brings to mind: they are banned as heroes. Find the odd facts of the brief. Write ten moves, one line each: school + what happens to which shape or letter + what the viewer gets. Keep four that differ in school, in kind of move and in ground colour. At least one is made of type alone, at least one of a drawn shape, and at most one stands on white, cream or pale grey.
2. **Four posters**, finished ones with all the text, not sketches.
   - Per poster read only its school's entry in `references/schools.md`: construction, type, colour, trap.
   - Draw by `references/drawing.md`: a drawn hero is tried in three versions on one sheet before it gets a layout. Flat vector is the default. 3D, glow, gradients and mascots are out.
   - Choose fonts that exist and hold the letters. Four posters, at least three different typefaces:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/poster.py" fonts "Title and facts of the poster"
```
3. **Look.**
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/poster.py" shot a.html b.html c.html d.html --size 900x1200
python3 "${CLAUDE_SKILL_DIR}/scripts/poster.py" sheet a.png b.png c.png d.png -o round1.png
```
   Open `round1.png`, then each PNG at full size. Judge what is on the picture, not what you meant (`references/judging.md`): score the five questions, write the weakest thing about each in one sentence. Enlarge the spot where the move happens (`poster.py zoom`). If you can start a subagent, give it only the PNG paths and the blind questions; its reading outranks yours.
4. **Cut and redraw.** Drop at least one. If none scores 8 or more out of 10, go back to step 1 with new moves instead of polishing. Redraw the best two or three: fix the weakest thing first, by a big step (twice the size, half the elements, another crop), not by a nudge. Render, look, compare with the previous round.
5. **Push the best idea.** A found idea is usually staged too politely. Take the strongest poster and stage the same move three more times, each a clear leap (`references/judging.md`, Push): another scale and crop, another ground and colour pair, another typeface or school. One sheet with the current version and the three. Keep what wins at a glance, even if it is the old one. Do the same for the second finalist with one leap.
6. **Faults.**
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/poster.py" check a.html b.html c.html --size 900x1200
```
   Fix every `FAULT`; decide on every `look` line. Then open the full-size PNG again: the script does not see text running into a drawing.
7. **Choose.** Put the finalists on one sheet, name the best and say why in the words of the brief. Name the files `1-word.png`, `2-word.png` so that the sheet, the files and the reply use the same names. Hand over two or three; one if the others are clearly weaker. Never pad the choice with a poster you would not hang.

## Checks
- Every poster handed over was opened at full size after its last change.
- The move can be said in one sentence without the word "symbolises", and a stranger would get it without that sentence.
- The hero is none of the five banned pictures, and the finalists do not share a school, a typeface, an accent colour or a layout.
- A black grotesque on white or cream is the plugin's own habit: it is recommended only if it beat a coloured version of itself on one sheet, and the reply says so.
- All given facts are there, spelled as given; nothing was added.
- `check` ends with no `FAULT`; numbers in the reply come from the script.
- If no browser is found, say the posters were not looked at.

## Output
The sheet and the finalists' PNG paths first. Then per finalist two sentences: the move, and why this school fits. Then: which one to take and why; what was thrown out and for what reason, in one line; assumptions. No process diary.
Save: `craft/design.md` → `## Composition`, only when the file exists, a project skill started the job or the person asked. Say it is saved only after the write succeeded.
Reply in the user's language.

## Next
- Print size, bleed, a series: `build-grid`. A palette for the whole campaign: `build-palette`.
- Defending the choice to a client: `argue-design`. Making it move: `motion-craft:motion-concept`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| getting past the first idea, twelve moves | `references/ideas.md` |
| ten schools: construction, type, colour, trap | `references/schools.md` |
| drawing shapes, letters, cut edges and texture in SVG | `references/drawing.md` |
| five questions, blind reading, what to fix first, how to push an idea | `references/judging.md` |
| history behind a school | `../find-reference/references/` |
| leading contrast, balance, edges | `../build-composition/references/` |
| colour contrasts and areas | `../build-palette/references/color-relations.md` |
| render, sheet, zoom, faults, fonts | `scripts/poster.py` |
| brush, cut paper, cracks, grains, blobs, halftone as SVG | `scripts/shapes.py` |
