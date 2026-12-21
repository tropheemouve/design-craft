---
name: design-story
description: "Design an experience as a story: user journey, scenario, storyboard of screens or touchpoints, emotional curve, persona as hypothesis, future scenarios, structure of a talk, pitch or case study, and editing of interface and slide copy. Use for onboarding, a service, landing page, exhibition or talk that loses people. Video or animation story: motion-craft:motion-concept. Russian: «опиши путь пользователя», «сделай раскадровку»."
---

# Design a story

People live a product in time: design what they do, feel and get at each step, then put the peak and the ending where they count.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- What is designed (flow, service, page, space, talk), for whom, their goal, the business goal.
- Research, if any. None → every persona, job and feeling is a hypothesis: write `Assumption:` and list how to confirm it.
- Existing screens or copy: read them step by step as the person would; note where they stop.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Pick the form** (`references/scenarios-storyboards.md`): journey table for a flow over time; scenario for one goal; storyboard when the sequence must be seen; future scenarios for strategy; talk structure for a deck or case study; was → now for copy.
2. **Name the hero and the change.** Who, what they want, what stops them, what is different at the end. One sentence: `When <situation>, <person> wants <outcome>, but <obstacle>.` Mark it a hypothesis unless research shows it.
3. **List actions, not screens.** 5–9 stages. Fill the journey table (columns, stage sets, emotional scale: `references/journey-and-arc.md`).
4. **Shape the arc.** Hook at the first stage, rising action, one peak, a deliberate ending. First real value (the promise comes true) as early as possible; design the ending as carefully as the peak.
5. **Add the states** per stage: empty, loading, error, success, and notifications that bring the person back. Each says what to do next.
6. **Storyboard** the key path: frame, what changes, why the person moves on.
7. **Talk or page:** problem → stakes → turn → proof → ask; slide headlines alone must tell the story (`references/talk-and-copy.md`).
8. **Copy.** Rewrite weak lines as was → now with a reason (rules: `references/talk-and-copy.md`).
9. **Ethics pass.** Remove every dark pattern; replace it with the honest version (`references/ethics.md`).

## Checks
- Every stage has an action and a feeling; one clear peak; the ending is not a dead end.
- The first value arrives by stage 2–3, not after setup.
- No invented research, quotes or numbers; feelings without data are marked expected.
- Headlines or screen titles read in a row tell the story alone.
- No dark pattern remains; consent and cancel are as easy as sign-up.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Hero and change, one line → main artefact (journey table, storyboard, scenario or talk outline with headlines) → peak and ending, named → states and notifications → copy as was → now with reasons → assumptions and how to test them.
Save: `craft/design.md` → `## Story`.
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Test the flow with people: `check-usability`; pick the research method to confirm the persona: `pick-method`.
- Lay out the key screens: `build-grid`, `build-composition`. Present it: `argue-design`.
- Film or animation of the story: `motion-craft:motion-concept`. Brand voice and story: `brand-craft:brand-story`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| journey table, stages, emotional curve, peak and ending, states, first run, notifications | `references/journey-and-arc.md` |
| scenario types, storyboard format, persona and job statements, future scenarios | `references/scenarios-storyboards.md` |
| talk, pitch, case study and landing structure; interface and slide copy | `references/talk-and-copy.md` |
| dark patterns and honest alternatives | `references/ethics.md` |
