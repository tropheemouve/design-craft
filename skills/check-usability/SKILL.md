---
name: check-usability
description: "Find why people get confused or make errors with an interface, flow or object, and how to fix it: an expert walkthrough of one task, step by step, with failures classified, slips told from mistakes, problems ranked by consequence and fixes as design changes. Use for wrong taps, abandoned forms, repeated errors, error text, mobile, AI chat. Looks (type, colour, grid): review-layout. Russian: «почему путаются», «проверь юзабилити»."
---

# Check usability

When a person errs, the cause is in the design until shown otherwise. Walk one real task as that person, find where the thing stops telling them what to do or what happened, and change the thing.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- The task (one goal, start to end) and the person (who, device, context, how often they do it). Missing → `Assumption:` the most common task, a first-time user on a phone, one hand, interrupted.
- The material: screenshot, flow, description, prototype or code. Code: trace what actually happens on the action, on failure, on a double tap, on back.
- A screenshot: look at it before judging. Measure what you will claim about size or position:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" info screen.png
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" pick screen.png 120 840 300 840
```
`info` gives the full pixel size, which `pick` coordinates use; convert px to points (iPhone screenshot @3x: px / 3). Pick where a target's colour changes to find its edges; compute width, height, gap to its neighbour.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Fix the task and the person.** One line. List the steps, including undesigned ones (waiting, checking email, going back).
2. **Walk each step with four questions:** knows what to do? sees how? sees what happened? can recover? Mark each step pass or fail.
3. **Classify each failure:** discoverability, signifier, mapping, feedback, constraint, conceptual model, memory load. Then the error kind: **slip** (right intention, wrong action: fix layout, distinctness, constraints) or **mistake** (wrong intention: fix the model, labels, state shown). Table: `references/walkthrough.md`.
4. **Rank by consequence:** 1 loss of data, money, a booking or privacy; 2 blocked task; 3 friction (slow, extra steps, doubt). Within a rank, frequent over rare.
5. **Fix as a design change.** Pick from the toolbox: undo over confirmation, constraints and forcing functions, sensible defaults, dangerous action harder and common one easier, check input where it is typed (`references/error-proofing.md`). Never "train the user", "add a tooltip" alone or "add a warning dialog" alone. Match known patterns: `references/failing-patterns.md`.
6. **Run the checks that apply:** heuristic pass (`references/walkthrough.md`); forms, touch, accessibility, AI and chat (`references/platforms.md`).
7. **Plan the test.** Each cause is a hypothesis. Give the task script for five people, what to watch for that confirms or refutes each one, and the success measure.

## Checks
- Every target size or distance in the answer is measured (script or arithmetic) or marked unmeasured.
- No error rates, percentages or user counts appear unless the person gave them.
- Each fix names the failure it removes; no fix is a warning, training or a manual.
- Colour contrast, type size, grid: handed to `review-layout`, not judged here.
- Say what the material cannot show: timing, states, animation, real data, screen readers.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
```
Task and person: …
Fix first: 1–2 changes
Problems by consequence:
1. <step>: <what happens> → <failure type>, <slip|mistake> → <fix>
Works: 0–3 items
Hypotheses and test with 5 people: task script, what to watch, success measure
Not visible in this material: …
Assumptions: …
```
Save: `craft/design.md` → `## Review` (part: Usability; replace only that part).
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Visual hierarchy, contrast, type on the fixed screens: `review-layout`. Choosing a test method: `pick-method`.
- The journey around the task: `design-story`. Microcopy tone: `brand-craft:brand-guidelines`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| four questions, failure types, slip and mistake, ranking, heuristics | `references/walkthrough.md` |
| error-proofing toolbox, error message wording | `references/error-proofing.md` |
| common failing patterns and their fixes | `references/failing-patterns.md` |
| forms, touch, accessibility, AI and chat | `references/platforms.md` |
| measure targets on a screenshot | `../review-layout/scripts/look.py` |
