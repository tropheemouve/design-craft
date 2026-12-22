---
name: build-composition
description: "Plan the composition of a slide, hero screen, social post, cover, illustration or pattern from masses, shapes and rhythm: reading order, one leading contrast, tone groups, balance, proportion, accents, safe zones. Sketches three different options as PNGs, looks at them and recommends one. Use when a layout is boring, empty, noisy or falls apart. A finished poster: make-poster; columns and margins: build-grid; colours: build-palette. Russian: «предложи варианты композиции», «композиция скучная»."
---

# Build a composition

A composition is read through differences: one leading contrast decides what is seen first, everything else steps back. Decide the reading order, sketch it, and look before you judge.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- Format and where it is met: print size and viewing distance, or platform and frame. Missing → `Assumption:` from `references/formats-and-photo.md`.
- Content: every text line, images, logo, call to action. Mood as a verb or state (quiet, urgent, precise), not a style name.
- A current layout or photo, if any: run `look.py gray` and `squint` on it first and name what reads first now.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Reading order.** List levels 1, 2, 3; exactly one element on level 1 (`references/contrast-and-tone.md`).
2. **Three options**, each with a different leading contrast and structure (size, light–dark, colour, shape, direction, position, texture), one supporting contrast at most, 2–4 tone groups, symmetry or asymmetry chosen on purpose. Triad and structure rules: `references/structure-and-rhythm.md`.
3. **Sketch** all three in one spec: percent coordinates, photos as tonal masses, text as bars, safe zones as `outline`. Syntax: `sketch.py --help`.
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/sketch.py" spec.txt -o sheet.png --thumb 10
```
Spec lines look like `size 420 594`, `option A`, `bar 8 10 84 22 #141414`, `lines 8 80 40 3 1.6 1.6 #141414` (X Y W H in %).
4. **Look.** Open `sheet.png`. Per option: what is first, second, third? Does level 1 still read in the 10 % thumbnail under each frame?
5. **Tonal masses.**
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" squint sheet.png
python3 "${CLAUDE_SKILL_DIR}/scripts/sketch.py" spec.txt --only B -o b.png
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" gray b.png
```
Squint: masses must still show the reading order. Gray on one option alone (the sheet's grey adds a band): 2–4 tone bands above 5 %.
6. **Adjust and re-render** until each option reads in its intended order and the three still differ. Fix near-misses: touch an edge or clear it by ≥ 5 % of the short side.
7. **Text over a photo:** sample under the text with `look.py pick`, then `color.py contrast` (`references/formats-and-photo.md`).
8. **Recommend one** for the brief, with the risk it carries.

## Checks
- The three options differ in leading contrast and structure, not only in colour or font.
- Every claim about tone bands, contrast ratios or thumbnails comes from a script run or the opened PNG.
- Level 1 and text sit inside the format's safe zone.
- No real layout or photo seen: say the sketch tests structure only, not the image, type or colour.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Reading order → for each option: name, structure in one line, leading contrast, placement (what goes where, size, tone), risk → the sheet image path and what squint and gray showed → recommendation and why → assumptions → the spec, so it can be redrawn.
Save: `craft/design.md` → `## Composition` (format, reading order, chosen option, leading contrast, tone groups, safe zones).
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- The person wants the finished poster, not a sketch: `make-poster`.
- Columns and margins for the chosen option: `build-grid`. Type sizes: `set-type`. Colours: `build-palette`.
- Animating it: `motion-craft:shot-composition`. Checking the finished piece: `review-layout`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| reading order, leading contrast, tone groups, accents, negative space, quick fixes | `references/contrast-and-tone.md` |
| symmetry, balance, edges, proportion, rhythm, patterns, three-option triad | `references/structure-and-rhythm.md` |
| formats, safe zones, thumbnails, photo crop and text over image | `references/formats-and-photo.md` |
| sketch renderer | `scripts/sketch.py` |
| gray, squint, pick | `../review-layout/scripts/look.py` |
| contrast ratio | `../build-palette/scripts/color.py` |
