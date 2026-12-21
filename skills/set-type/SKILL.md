---
name: set-type
description: "Set text so it reads: body size, line length, leading, tracking, alignment, paragraphs, type scale and hierarchy, punctuation and numerals, for screen (CSS) and print, Latin and Cyrillic. Use for unreadable text, a blog or interface type system, document or slide styles. Choosing the typefaces: choose-typeface. Russian: «настрой типографику», «текст плохо читается»."
---

# Set type

Size, measure, leading and alignment move together: fix the body text first, derive everything else from it by calculation, then test on real copy.

## Inputs
Read `craft/*.md` if present (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`) and use what is there.
- Medium: screen (CSS) or print (page size, pt); text language and script; typeface (from `## Type`, else ask `choose-typeface` or assume a system stack).
- The text itself: length, headings, tables, prices. Missing → `Assumption:` 16 px at 1.5 on screen, 10/13 pt in print, long-form prose.
- Existing CSS or a screenshot: read it first, list what is wrong against `references/setting-rules.md` (diagnosis table). Screenshot: `look.py info` for size, then measure characters per line by counting.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Diagnose** an existing text: size, characters per line, leading, alignment, number of levels. Write the numbers down.
2. **Body**: size and leading by medium and script (numbers: `references/setting-rules.md`; Russian: `references/cyrillic.md`).
3. **Scale**: pick a ratio by contrast needed: 1.125–1.2 for interfaces and dense pages, 1.25 default, 1.333–1.5 for editorial and posters. Calculate, never by hand:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/typescale.py" --base 16 --ratio major-third --down 2 --up 5
python3 "${CLAUDE_SKILL_DIR}/scripts/typescale.py" --base 17 --script cyrillic --fluid 360 1440 --min-base 16 --dark
python3 "${CLAUDE_SKILL_DIR}/scripts/typescale.py" --print --base 10 --leading 13 --ratio perfect-fourth --width 105
```
It gives sizes in rem, line heights snapped to 4 px (tighter for large sizes), measure in ch, CSS custom properties, `clamp()` between two viewports, print leadings that realign with the body leading, and warnings for sizes under 12 px. Take values from its output; on a warning change parameters and rerun.
4. **Measure**: put `max-width` (the `--measure` value) on text blocks. Print: choose the column width so the script's characters per line fall in range (`--width`).
5. **Alignment and paragraphs**: flush left unless justified has hyphenation and 50+ characters; one paragraph signal; hyphenation, `text-wrap: balance` for headings and `pretty` for paragraphs (CSS: `references/screen-css.md`).
6. **Details**: tabular figures for tables and prices, quotes and dashes of the language, non-breaking spaces (Russian: `references/cyrillic.md`).
7. **Dark mode and small screens**: weight, leading and minimum sizes (`references/screen-css.md`). Contrast of text colours: `${CLAUDE_PLUGIN_ROOT}/skills/build-palette/scripts/color.py contrast FG BG`.
8. **Test on real text**: the longest heading, the longest word, a table. Count characters in three body lines.

## Checks
- Every size, leading and measure comes from `typescale.py` output or shown arithmetic.
- Body: 16 px or more on screen, 45–75 characters (Cyrillic 55–65), leading 1.4–1.6, unitless in CSS; root size not overridden.
- At most 5 levels; adjacent sizes at least 1.2x apart; no text under 12 px.
- Not tested on real copy or a real device: say so and name the check (characters per line, 200 percent zoom, 320 px width).
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Body spec in one line → scale table (step, size, line height, use) → CSS block or print style list → rules of details (alignment, paragraphs, numerals, quotes) → assumptions → what was not tested.
Save: `craft/design.md` → `## Type` (its part: "Scale and setting"; the typefaces stay as `choose-typeface` wrote them).
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Typefaces if not chosen: `choose-typeface`. Columns the text sits in: `build-grid`.
- Review of the finished page: `review-layout`. Text moving on screen: `motion-craft:kinetic-type`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| starting values, alignment, hierarchy, punctuation, print, diagnosis | `references/setting-rules.md` |
| rem and zoom, min sizes, fluid, wrapping, hyphenation, numerals, dark mode | `references/screen-css.md` |
| Russian and Cyrillic setting | `references/cyrillic.md` |
| scale, line heights, measure, CSS, fluid, print leadings | `scripts/typescale.py` |
