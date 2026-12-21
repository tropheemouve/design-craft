Use for: choosing the story form, scenario types, storyboard format, persona and job statements, future scenarios.

## Which form

| Form | Fits when | Shape |
|---|---|---|
| Journey table | a flow over time with several stages and feelings | table, 5–9 rows (see journey-and-arc.md) |
| Goal scenario | one person reaching one goal; early concept, spec input | 5–8 sentences: trigger, steps, outcome |
| Problem scenario | showing today's pain before proposing anything | same, ending in failure or workaround |
| Edge scenario | testing the design against hard cases: low vision, slow network, stress, first language not the UI language, a child, an expert in a hurry | one paragraph per case, what breaks |
| Storyboard | the order and the context must be seen; for stakeholders or a test | 6–12 frames |
| Future scenarios | strategy, long horizon, uncertain market | 2×2 matrix, four named worlds |
| Service blueprint | front and back stage must line up | journey table + staff and system rows |

## Goal scenario format

`Trigger:` what happens in their life. `Context:` where, device, time, mood. `Steps:` 3–6 actions with what they see. `Outcome:` what changed. `Risks:` where it may break. Write in present tense with a named person and concrete details; one scenario per goal.

## Storyboard format

| # | Frame (what we see: place, person, screen) | What changes | Why the person moves on | Note (state, copy, open question) |
|---|---|---|---|---|

- First frame: the trigger in real life, not the app icon. Last frame: the person after the change.
- Every frame changes something: a decision, an action, a feeling. Two frames with nothing new: merge.
- "Why the person moves on" is the motivation or the signifier on screen. If you cannot fill it, the step will lose people.
- Sketch level is enough: stick figures and boxes. Draw the screen only where its content drives the next frame.
- Check the board on five points: an arc (start, middle, end); a change in the person or situation; a larger point; coherent, relevant details; plausible by its own rules (no magic shortcut that skips effort).

## Persona as a hypothesis

```
Persona (hypothesis | based on <research, n, date>)
Name, one-line situation:
Goal:
Obstacles:
What they use now:
What would make them switch:
To confirm: <method, who, how many>
```
- Make 2–4 that differ in behaviour, not in age and hobbies. Include one extreme user (least skilled, most hurried, assistive tech).
- Demographics only when they change the design.
- Never write quotes, percentages or "users say" without the source in hand. Replace with `Assumption:` and a test.

## Job statement

`When <situation>, I want to <motivation>, so I can <outcome>.` Situation is concrete and observable; outcome is the person's, not the feature. Mark `hypothesis` until interviews or behaviour data confirm it. One primary job per flow; secondary jobs go in a list.

## Future scenarios

1. Pick two uncertainties that matter and nobody can predict (regulation tight / loose; people want privacy / convenience).
2. Cross them into four worlds; give each a vivid name and a day-in-the-life of one person.
3. For each world: what our product does, what breaks.
4. Choose moves that work in most worlds; note signals that show which world is arriving.
Optional: one wild card (unlikely, high-impact event) and a design fiction object (a fake product, ad or news item from that world) to make it concrete for a workshop.
