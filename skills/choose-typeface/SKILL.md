---
name: choose-typeface
description: "Choose a typeface or a pairing for a site, app, deck, identity or print job: job-based shortlist of 2-3 candidates, weak point of each, licence, fallback stack, and a coverage check of the font file (Cyrillic, currency signs, tabular numerals). Sizes and scale: set-type. Use when picking, replacing or pairing fonts. Russian: «подбери шрифт», «чем заменить этот шрифт»."
---

# Choose a typeface

Choose for the job the text does and for what the file really contains, then for voice. A font claim is only as good as the check behind it.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`). From `craft/brand.md` take personality and `## Assets` (a fixed brand font ends the search: only fallbacks and the pair remain).
- Job: UI, long reading, display, data or tables. Medium: web, app, deck, print. Scripts needed (Latin, Cyrillic, others), currency, budget and licence tolerance.
- Missing → `Assumption:` and go on. Ask only what changes the shortlist (usually script, budget).
- A font file from the person: run the check in step 5 on it.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Name the job** and the features it needs (table: `references/by-job.md`): tabular numerals for prices and tables, italics and a text bold for long reading, optical size for display.
2. **Fix the hard filters:** scripts, currency signs (₽ ₺ €), licence for the medium (`references/licences-delivery.md`). Drop what fails; do not trade them for looks.
3. **Shortlist 2-3 candidates from your own knowledge** (a pairing partner counts as one), never one, never ten. Spread them: at least two differ in character, not just in name. Mark every candidate `unchecked` until step 5 or the foundry page confirms it. Per candidate: why for this job, weak point, where to get it, licence type. Do not name commercial fonts to copy; name what is free to embed unless the person has a budget.
4. **Pair only if needed.** One family or one superfamily is a valid answer. A pair needs clear contrast plus one shared trait; two roles, never three families (rules and test: `references/pairing-stacks.md`).
5. **Check the files.** For each candidate you can get as a file:
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/fontcheck.py" Candidate-Regular.ttf --text "Price 1 250 ₽, ₺, €, ğ" --script cyrl
```
Reports names, variable axes, coverage of `latin`, `latin-ext`, `cyrillic`, `digits`, `punctuation`, `currency`, missing characters of `--text`, features (tnum, lnum, onum, pnum, smcp, case, ss01, liga, kern) and embedding flags. `.woff2` is not supported (no Brotli in the standard library): use the original .ttf/.otf. No file yet: say `unchecked` and give the way to check (download the file and run the command, or open the foundry specimen page and its character-set and features list).
6. **Write the stack:** primary, close metric-matched fallback, generic family; weights actually used; files to load (`references/pairing-stacks.md`, `references/licences-delivery.md`).
7. **Give the test:** the person's real text at working sizes, the longest word, the largest price, a table, the smallest size, both themes if any.

## Checks
- No claim of Cyrillic, ₽, ₺, € or tabular numerals without a `fontcheck.py` result or a named source; otherwise it says `unchecked`.
- 2-3 candidates, each with a weak point and a licence line.
- Candidates are compared at equal x-height, not equal point size (`fontcheck.py` prints x-height).
- The fallback stack covers the same scripts as the primary.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
One-line recommendation → assumptions → table: candidate, status (checked: how / unchecked), job fit, weak point, source and licence → pairing roles and stack in CSS → weights and files to load → test plan.
Save: `craft/design.md` → `## Type` (only its "Typefaces" part: families, roles, stack, weights, licence; sizes and scale are written by `set-type`).
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Sizes, scale, line length and leading for the chosen fonts: `set-type`.
- Type moving on screen: `motion-craft:kinetic-type`. A brand font decision: `brand-craft:brand-guidelines`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| classes by job, features, variable fonts, other scripts | `references/by-job.md` |
| pairing rules, system stacks, fallbacks, metric matching | `references/pairing-stacks.md` |
| licences, web embedding, formats, subsetting, budgets | `references/licences-delivery.md` |
| file inspector | `scripts/fontcheck.py` |
