---
name: build-moodboard
description: "Turn a collection of images a person likes (a Pinterest board, saved posts, a folder of screenshots, competitors' pages) into a measured taste profile and a moodboard: recurring colours, tone, composition, type and image patterns, what is absent, where taste fits the task and where it fights it. Use before choosing a look for a blog or brand. Directions from design history: find-reference. Russian: «собери мудборд», «проанализируй мой Pinterest»."
---

# Build a moodboard

A collection of saved images is evidence of taste, not a style to copy. Measure what repeats, name what the numbers cannot see, and turn both into a few rules the project can use.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- The collection: a folder of images, attached files, screenshots of a board, or a board link when a browser tool is available. 20–60 images; under 12 is a thin sample: say so.
- What it is for: the project, its audience, what must change. Missing → `Assumption:`.
- These are other people's works saved for reference: analyse patterns, never reproduce an image or its distinctive device; the sheet is working material, not for publishing.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Gather.** Files given: use them. Only a link and a browser tool: open the board, scroll, save screenshots of the grid in sections; ask before acting in a signed-in account. No way to get images: ask for an export or twenty screenshots.
2. **Measure.**
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/moodboard.py" pins/ -o sheet.png --cols 6
```
Per image: main colours, lightness, saturation, temperature. For the set: recurring colours with the number of images each appears in; shares of light and dark, muted and vivid, warm and cool; contrast; formats. It writes a numbered contact sheet with the colour strip.
3. **Look.** Open the sheet, then five to eight single images that carry a pattern. Name what repeats in the layers numbers cannot see: composition, type, imagery, texture, motifs, era or school (what to look for: `references/reading-a-collection.md`). A pattern is something in at least a quarter of the images; cite image numbers.
4. **Absences and odd ones.** What never appears (a colour family, people, type, ornament) says as much as what does. Images that fit no pattern: list them as outliers.
5. **Clusters.** When the set holds two or three different tastes, name each, list its images, and say which fits the project.
6. **Write the taste as rules.** Five to seven lines the next skills can execute: colours with hex and roles, tone and contrast, composition habit, type character, image treatment, the one recurring device, what to avoid (`references/from-taste-to-rules.md`).
7. **Test against the task.** For this audience and medium: what transfers as is, what must be adapted, what stays private taste. Check any text colour before proposing it:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-palette/scripts/color.py" contrast "#8A5A44" "#F4EDE4"
```
8. **Assemble the board.** Nine to fifteen numbered images from the sheet, grouped by cluster, the colour strip with hex values, and the rules, on one page.

## Checks
- Every colour claim comes from script output; every pattern cites image numbers and a count.
- Nothing is described that was not looked at; files that could not be read are listed.
- No single image is proposed as the thing to copy.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
What was analysed (count, source) → measured profile (table) → patterns by layer with image numbers → absences and outliers → clusters → the taste as rules → fit to the task: keep, adapt, leave → board selection → assumptions and what was not seen.
Save: `craft/design.md` → `## Direction` (part: Taste; replace only that part).
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Directions from design history that match or challenge this taste: `find-reference`. Palette with roles and contrast: `build-palette`. Typefaces: `choose-typeface`.
- Who the blog or brand is for and what it stands for, asked in the same request: `brand-craft:personal-brand` or `brand-craft:position-brand` next, before the look is fixed. The look of a film: `motion-craft:design-boards`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what to look for in each layer of a collection | `references/reading-a-collection.md` |
| turning taste into rules; taste against the task | `references/from-taste-to-rules.md` |
| what a strong result looks like, weak → strong | `references/examples.md` |
| measuring script and contact sheet | `scripts/moodboard.py` |
| contrast of proposed text colours | `../build-palette/scripts/color.py` |
