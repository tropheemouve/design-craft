---
name: argue-design
description: "Explain, present and defend a design decision and handle feedback: answer make the logo bigger or I don't like it, present a concept or redesign, write the rationale for a proposal or case study, give and take critique, decide when the client is right. Fixing the layout itself: review-layout; the story of a talk or deck: design-story. Russian: «клиент просит увеличить логотип», «как защитить концепцию»."
---

# Argue a design decision

Feedback is a worry dressed as a solution. Answer the worry through the goal everyone agreed on, concede what is right, and settle the rest with a test, not with taste.

## Inputs
Read `craft/*.md` if present and use what is there (rules: `${CLAUDE_PLUGIN_ROOT}/skills/design-project/references/project-folder.md`): goal, audience, constraints from `craft/brand.md` → Brief, Position; `craft/design.md` → Brief, Direction.
- The exact feedback, who said it, their role and power to decide, the stage (concept, revision, after sign-off).
- What the decision is and why it was made. Missing → ask; never make up a rationale for it.
- The design itself, if the dispute is about how it looks. With an image, look before defending it: if the request points at a real flaw (logo lost in the squint test, weak contrast), the flaw comes first, the argument second.
- No agreed goal on record → `Assumption:` state the likely goal, and make agreeing on it the first move.
- Work first, ask after: give the whole result in this reply on the facts given plus labelled `Assumption:` lines, then at most three questions whose answers would change it. Never reply with questions alone.

## Steps
1. **Request vs worry.** Restate the request in one line, then the worry behind it in one line (noticed, trusted, modern, safe with the boss). Unclear → the first thing to say is a question. Patterns: `references/feedback-types.md`.
2. **Sort the dispute.** List every element in play and tag each:

| Tag | Test | Who decides |
|---|---|---|
| goal | changing it helps or hurts an agreed goal or constraint | the goal: argue it |
| evidence | can be measured or tested (legibility at size, contrast, task success) | the result: measure or test it |
| taste | neither of the above | the person who owns the product, usually the client; say so plainly |

3. **Concede first.** Name where the other side is right, even partly, and what you will change. If the design is weak on that point, say so to the user.
4. **Test, don't argue.** For each goal or evidence item give one test: what to show, to whom, which result would change your mind. Measure, don't assert:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-palette/scripts/color.py" contrast "#1A6B8F" "#FFFFFF"
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review-layout/scripts/look.py" squint layout.png
```
Squint shows whether the disputed element survives as a mass. Offer a variant when a test is too slow.
5. **Words to say**, in this order: thank and restate → name the worry → recall the agreed goal → how the decision serves it → the concession → the test or variant → who decides and when. Write them in the user's language, in the register of the relationship.
6. **Fallback.** What to give up freely, what to hold, and the point at which you do it their way and record it.
For a presentation, proposal or case study use `references/presenting.md`; for critique sessions and committees, `references/critique.md`.

## Checks
- No research, data, user quote or industry norm in the answer that the user did not supply or a tool did not produce. Unsure → phrase it as a test to run.
- Every taste item is labelled taste with its owner.
- Nothing suggests hiding a flaw, a cost or a trade-off from the client.
- At least one concession and one test are present.
- Every guess is marked `Assumption:` or `[confirm]` in the sentence where it stands, inside ready-to-use copy too; general beliefs about competitors and buyers count as guesses.
- Not the default: the result leaves the obvious answer in one stated way (weak → strong pairs: `references/examples.md`).

## Output
Request → worry → table of elements (tag, who decides) → what to concede → the test or variant → words to say, numbered → fallback.
Save: nothing unless the person asks to log the decision; then `craft/design.md` → `## Review` as a dated decision note (decision, reason, who agreed, test if any).
Say it is saved only after the write succeeded.
Reply in the user's language; keep terms of art in English in brackets where it helps.

## Next
- The dispute exposes a real flaw: `review-layout`, `build-palette`, `check-usability`.
- A test with users is needed: `pick-method`. A full presentation narrative: `design-story`.
- The disagreement is about strategy, not form: `brand-craft:position-brand`.
Skills of another plugin apply only if they are in your available skills; otherwise skip those lines.

## References
| Need | File |
|---|---|
| what a strong result looks like, weak → strong | `references/examples.md` |
| recurring feedback: worry, question, response | `references/feedback-types.md` |
| presenting a concept, number of options, rationale template | `references/presenting.md` |
| giving and taking critique, committees, when the client is right | `references/critique.md` |
| contrast measurement | `../build-palette/scripts/color.py` |
| squint, gray, palette on an image | `../review-layout/scripts/look.py` |
