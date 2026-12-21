---
name: build-palette
description: "Build and debug a colour palette for a brand, site, interface, deck, poster or packaging: one leading contrast, chord, area shares, neutrals, tonal scales, roles with hex, light and dark themes, contrast checked by script. Use for picking colours, adding an accent, dark mode, clashing or muddy colours. Russian: «подбери палитру», «проверь контраст цветов»."
---

# Build a palette

Colour works through relations: tone first, then hue, then area. A palette is a set of roles with measured pairs, not a set of swatches.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`). Fixed brand colours and personality come from `craft/brand.md`.
- Medium (screen, print, both), themes needed (light, dark), mood, nearest competitors' colours, fixed colours.
- Missing → `Assumption:` screen, light and dark theme, one accent.
- An image (logo, photo, screenshot): take colours from it, do not guess by eye:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" palette img.png --n 8
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" pick img.png X Y
```
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Leading contrast**: one of light-dark, hue, cold-warm, complementary, saturation, area. The rest stay quiet. Table and area shares: `references/color-relations.md`.
2. **Tonal structure**: 2–4 lightness groups. Check in grey; if it falls apart there, hue will not save it.
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/color.py" gray "#A24520" "#2C654A"
```
3. **Chord** on the 12-part circle from the base colour, then give each member its own lightness:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/color.py" chord "#2563EB" split
```
4. **Neutrals**: 8–10 greys tinted 0.01–0.02 chroma toward the base hue. **Scales**: 50–900 per hue in OKLCH, with contrast on the real background:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/color.py" scale "#2563EB" "#FBF6F1"
```
5. **Roles and states** with hex, light and dark: `references/interface-roles.md`. Print or one-colour output: `references/accessibility-print.md`.
6. **Brand colour fixed**: place it where it keeps its job (logo, large shape, accent) and derive the text variant. If it fails a check, do not change it: derive a text shade, and log the conflict (upstream rule in the project-folder file).
7. **Check every pair** (all text, ui, states, both themes). One line per pair in a temp file, `TEXT BG [text|large|ui] label`:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/color.py" check pairs.txt
python3 "${CLAUDE_SKILL_DIR}/scripts/color.py" contrast "#1A1A1A" "#FFFFFF"
```
Fix failures by moving lightness, not hue. Exit code 1 = something fails.
8. **Debug** an existing palette: measure (`palette`, `gray`, `check`), then change one knob in the order in `references/color-relations.md`.

## Checks
- Every ratio in the answer is script output, with the threshold it was held to (text 4.5, large text and ui 3). No pair is called readable without a ratio.
- Statuses and selected states differ by more than colour (icon, label, shape).
- Grey copy still shows the hierarchy. Simulated colour-blind view not available: say so and name the pairs that rely on red-green.
- A swatch is not the area: say which colours were judged only as chips.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
One sentence for the palette idea → leading contrast and chord → area shares → roles table (role, light hex, dark hex, checked pair and ratio) → what failed and the fix → assumptions → what was not checked → tokens if asked (CSS custom properties, or DTCG JSON for a design tool).
Save: `craft/design.md` → `## Color`
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Type colours and sizes: `set-type`. Colour inside the layout: `build-composition`, then `review-layout`.
- Colour in motion: `motion-craft:visual-structure`. Brand colour rules: `brand-craft:brand-guidelines`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| contrasts, chords, area, neighbours, debugging | `references/color-relations.md` |
| roles, states, dark theme, scales, tokens | `references/interface-roles.md` |
| WCAG, colour blindness, print | `references/accessibility-print.md` |
| contrast, check, gray, scale, chord | `scripts/color.py` |
| colours from an image | `../review-layout/scripts/look.py` |
