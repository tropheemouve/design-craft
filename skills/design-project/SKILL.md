---
name: design-project
description: "Run a design job across stages, brief to reviewed layout: research, direction, story, composition, grid, type, colour, assembly, review. Use for making something from scratch (landing page, deck, poster series, identity applications, app screens), for where-to-start questions, or when a request crosses into brand or motion. A single deliverable (a grid, a palette) goes to its own skill. Russian: «сделай дизайн с нуля», «с чего начать дизайн»."
---

# Design project

A design job runs in stages, each leaving a result the next one builds on. Do only the stages this job needs, one at a time, and keep the results in `craft/design.md`.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_SKILL_DIR}/references/project-folder.md`).
- Read the project before asking anything: the request, attached files, documents, existing pages and styles, code, brand assets. Look at images. Facts found there go into the Brief with their file named.
- `craft/brand.md`, if it exists, decides audience, position, personality and fixed assets. If the job needs them and nothing in the project gives them, write five assumed lines into the Brief and go on.

## Steps
1. **Route.** One deliverable → its own skill now, no pipeline (the stage table names them; one finished poster, flyer or cover: `make-poster`; feedback from a client: `argue-design`). Run the pipeline only for work across stages. A request that also needs decisions owned by another craft plugin whose skills are available: follow `references/trio.md`, upstream first (brand, then design, then motion).
2. **Brief.** Six lines: what is made and in which formats; for whom; the one outcome; what must be on it; constraints; how it will be judged. At most three questions, assume the rest.
3. **Plan.** Pick stages, scale and mode; show the plan in 3–7 lines; start.
**Mode.** *Solo* (default): do every stage yourself; at each fork make three options, choose by the Brief's criteria, log choice and reason in one line, go on to a built, self-reviewed result; show it with the forks taken and options rejected. *Guided* (the person wants to take part, or only they can settle a contradiction in the Brief): stop at stages 2 and 4 with the options. Missing inputs never stop the work: go on with labelled assumptions and placeholders, and say what to send to replace them.

| # | Stage | Skill | Section | Move on when |
|---|---|---|---|---|
| 1 | Research | `pick-method` | Research | the open question has an answer or a named assumption |
| 2 | Direction | `build-moodboard`, `find-reference` | Direction | taste read from the person's saved images, if any; one of three directions chosen |
| 3 | Story | `design-story` | Story | sequence of screens or pages and its peak are fixed |
| 4 | Composition | `build-composition` | Composition | one of three sketched options is chosen |
| 5 | Grid | `build-grid` | Grid | numbers calculated, content placed by spans |
| 6 | Type | `choose-typeface`, `set-type` | Type | typefaces checked, scale calculated |
| 7 | Colour | `build-palette` | Color | roles have values, every pair has a ratio |
| 8 | Assemble | build the artefact | — | every Brief item is on the layout |
| 9 | Review | `review-layout`, `check-usability` | Review | no finding of the top two ranks is open |

Scale: **S** known format, brand given: stages 4–7 in one reply. **M** stages 2–9. **L** adds stage 1 and a test with people.
Order bends: type before grid when the text is the design; colour first when the brand fixes it; grid before composition for data-heavy screens.
4. **Run** one stage at a time: invoke the skill, save its section, check the gate. Later stages read earlier numbers from the file, never from memory.
5. **Assemble** the real artefact when the environment allows (HTML/CSS, SVG, slides) using only values from `craft/design.md`; render or screenshot it, send it through stage 9, and fix what the review finds before showing it.
6. **Hand over** only if brand-craft or motion-craft skills are in your available skills: what brand should learn from this job, what motion needs next (`references/trio.md`). Otherwise say nothing about them.

## Checks
- Each stage's section is saved before the next stage starts.
- The assembled layout uses no size, colour or spacing that is not in the file.
- The review answers the Brief's outcome line.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the direction and the composition leave the obvious answer for this kind of job in one stated way that comes from the project's own material.

## Output
Before starting: the plan (stages, scale, mode). Solo: at the end, the result, the forks taken with rejected options, what was tested, open questions. Guided: after each stage, the result, gate status and what comes next.
Save: `craft/design.md` → `## Brief`.
Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Presenting and defending the result: `argue-design`.
- Brand gaps found on the way: `brand-craft:brand-project`. Movement for what was designed: `motion-craft:motion-project`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| project folder: files, sections, rules | `references/project-folder.md` |
| how the three plugins pass work; cross-plugin routes | `references/trio.md` |
