---
name: pick-method
description: "Pick design research, ideation, prototyping and testing methods for a question, then build a timed work plan or workshop agenda with steps, people and materials whose times add up. Use for researching users, analysing interviews, testing a prototype, planning a brainstorm, sprint or session, or when unsure where to start. Russian: «подбери метод», «спланируй воркшоп»."
---

# Pick a method and plan the work

Methods follow the question and the constraints, never the other way round. Chain 2–5 methods so each output feeds the next, and say what the plan cannot prove.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`).
- The question: what must become known or be produced.
- Constraints: time available, people on the team, access to users (how many, how soon), product stage, budget.
- Missing → `Assumption:` and go on. Ask at most three questions, only those that change the chain.
- Live product: ask whether funnel analytics exist; they show where, the methods show why.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Restate** the question in one line and the constraints as a short list.
2. **Classify the question:** understand people, make sense, frame, generate ideas, choose, prototype, test, measure. Select by constraint first (table and ready chains: `references/plan-and-limits.md`).
3. **Pick 2–5 methods** from the catalogue: `references/methods-understand-and-frame.md`, `references/methods-ideate-and-choose.md`, `references/methods-prototype-test-measure.md`. Use the steps and time in the row; adapt for remote [R] or solo [S].
4. **Chain them.** Write one line per link: `A → output → input of B`. Drop a method whose output nothing uses.
5. **Time the plan.** Table: step, method, who, materials, minutes. Add intro, breaks, lunch over 5 hours, debrief and 15% buffer (numbers: `references/plan-and-limits.md`). Repeat session steps for each participant. Show the sum.
6. **Handle people.** When users take part: consent, minimal data, storage, incentive (`references/plan-and-limits.md`). No access to users: label team views as hypotheses and name the cheapest way to test them.
7. **State the limits:** what each method gives and does not give, with the weakest link of the plan.
8. **Hand over:** what artifact goes to which next step.

## Checks
- Arithmetic: working minutes + breaks + buffer ≤ time available; print the sum.
- Every method's output is used by the next or by the hand-over.
- Participants counted: sessions × (duration + reset) fit the day.
- No percentages or "users prefer" claims from fewer than 30 answers.
- A consent line exists whenever a real person is recorded.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Question and constraints (assumptions marked) → chain (arrows) → plan table with sums → consent and data → what it proves and what it does not → hand-over list.
Save: `craft/design.md` → `## Research`
Save only when the file exists, a project skill started the job or the person asked; otherwise offer. Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- Turn findings into a path and scenes: `design-story`. Check an existing screen against behaviour: `check-usability`.
- Gather visual or product references first: `find-reference`. Audience or positioning question: `brand-craft:position-brand`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| choose by constraint, chains, timing, consent, limits | `references/plan-and-limits.md` |
| interviews, observation, surveys, affinity, journey map, framing | `references/methods-understand-and-frame.md` |
| brainstorm formats, workshops, voting, matrices | `references/methods-ideate-and-choose.md` |
| prototypes, usability and structure tests, A/B, metrics | `references/methods-prototype-test-measure.md` |
