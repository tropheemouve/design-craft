---
name: find-reference
description: "Turn a need for references, a style direction or something in the spirit of X into three clearly different directions from graphic design history, each with techniques to take, fit, limits and what not to copy, then recommend one. Use for moodboards, identity, poster, cover or site style, and explaining a movement. A finished poster: make-poster; palette, type and grid: build-palette, choose-typeface, build-grid. Russian: «подбери референсы», «в духе конструктивизма»."
---

# Find a reference

A reference is a line of reasoning to borrow, not a picture to repeat. Three directions that differ in idea, plus one move that belongs to this project.

## Inputs
Read `craft/*.md` if present (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`) and use what is there.
- Task, medium, audience, mood words, what is tried or banned, any named style. Missing → `Assumption:`; ask at most three questions.
- User's reference images: look before writing.
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" palette ref.png
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" gray ref.png
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" edges ref.png
```
Open the `gray` PNG. Name what makes it work: colour shares, tonal masses, alignment lines. No image: describe nothing visual.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Classify the request.**
   - Named style → direction A, then two that differ.
   - Mood only → choose by mood and use.
   - "Exactly like X" → principles plus the user's own move (step 4); name the influence.
   - Tradition outside the files (Arabic, Cyrillic, Indian, Latin American, African, Chinese, Korean) → say so, give leads and research rules (`references/digital-and-now.md`), send to primary sources.
2. **Pick three that differ in idea.** Differ on at least two of: what carries the message (picture, type, system, ornament, gesture); logic (geometric, hand, collage); audience signal; era. Entries: `references/early-modernism.md`, `references/modernist-systems.md`, `references/postwar-voices.md`, `references/digital-and-now.md`.
3. **Per direction, write:** the essence in one sentence; 3–4 techniques as things to do (composition, type, colour, image); how they fit this task; where they break (entry's Breaks and Signals plus the task's limits); the lazy pastiche; what to look up.
4. **Add one move of the user's own.** Take one fact from the client's world (object, place, material, word) and apply it to one technique, e.g. a chalkboard menu as the headline logic.
5. **Recommend one** and say why in two sentences against the brief; say what would change the choice.
6. **End with what to sketch first:** 3 thumbnails of the recommended direction, 10 minutes each, named by what varies (crop, type size ratio, colour count).

## Checks
- No work, date or quote beyond the references; names and titles only; unsure → "check this".
- No image described that you have not seen.
- Directions differ on two axes; each has a limit and a "don't copy".
- Contrast numbers come from `color.py`.
- Political or cultural baggage named where the entry lists it.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Direction 1/2/3: name → essence → techniques → fit → breaks → don't copy → look up. Then: own move, recommendation, sketch first, assumptions, what could not be checked.
Save: `craft/design.md` → `## Direction`
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- The person's own saved images first: `build-moodboard`. Palette from the chosen direction: `build-palette`. Type: `choose-typeface`. Layout: `build-composition`.
- Brand foundations: `brand-craft:identity-project`. Motion look: `motion-craft:design-boards`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| Art Nouveau, Plakatstil, Futurism and Dada, Constructivism, De Stijl | `references/early-modernism.md` |
| Bauhaus, Art Deco, Swiss, American mid-century, identity programmes | `references/modernist-systems.md` |
| editorial, Polish poster, psychedelia and pop, Japanese modern, punk | `references/postwar-voices.md` |
| New Wave, 1990s digital, flat/system, brutalist web, maximalism, missing traditions | `references/digital-and-now.md` |
| image analysis | `../review-layout/scripts/look.py` |
| contrast | `../build-palette/scripts/color.py` |
