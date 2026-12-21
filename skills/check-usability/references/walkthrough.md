Use for: walking a task step by step, classifying each failure, telling slips from mistakes, ranking problems.

## The four questions, per step

| Question | Fails when | Typical evidence in the material |
|---|---|---|
| Knows what to do? | the next step is not suggested; the goal is split across screens | no clear primary action; the step lives in a menu; the person must recall a code or a rule |
| Sees how? | the control is hidden, ambiguous or looks inert | icon without label, gesture-only action, text that looks like a link but is not, a button that looks disabled |
| Sees what happened? | no response, late response, or response away from the point of action | nothing changes within 0.1 s; spinner without progress over 1 s; result shown only by email; toast that vanishes in 2 s |
| Can recover? | the action is irreversible, input is lost, the way back is unclear | no undo; form cleared on error; back button leaves the flow; session expiry wipes a draft |

Response times: under 0.1 s feels instant (press state, toggle); 0.1–1 s needs no indicator; 1–10 s needs a spinner or skeleton; over 10 s needs progress with an honest estimate and a way to leave and come back.

## Failure types

| Type | Symptom | Fix direction |
|---|---|---|
| Discoverability | person cannot find that the action exists | put the action where the goal is; show it, do not hide it in menus or gestures |
| Signifier | the action is there but nothing says where or how | visible label, button shape, cursor and press state, placeholder is not a label |
| Mapping | control and effect do not match in place or direction | put the control next to what it affects; order controls like the objects; up means more |
| Feedback | person cannot tell if it worked or what state it is in | immediate change at the point of action; state stays visible; result named in words |
| Constraint | the wrong action is as easy as the right one | disable or remove invalid options, restrict input format, force order where order matters |
| Conceptual model | person's idea of how it works differs from how it works | name things as the person does; show the state and its cause; make sync, drafts, holds visible |
| Memory load | the step needs something the person must hold in mind | carry data forward, show it on screen, prefill, let them copy, no codes to retype |

One problem can have two types; name the one whose fix removes the problem.

## Slip or mistake

Did the person intend the right thing? Yes → slip. No → mistake.

| Kind | Example of your own | Fix |
|---|---|---|
| Similarity slip | two adjacent buttons of the same size and shape, one deletes | separate, differ in form and weight, move the dangerous one away |
| Capture slip | a frequent path takes over a rare one sharing the first steps | make the rare path differ from its first step |
| Mode error | the same key does different things in two states | remove the mode, or show it loudly where the eyes are |
| Memory-lapse slip | person forgets the last step (attachment, card in machine) | fewer steps; forcing function; reminder at the moment |
| Rule-based mistake | right rule, wrong situation read (thought it was a draft) | show the real state clearly at the decision |
| Knowledge-based mistake | no rule, wrong guess | a model the screen explains: preview, consequence stated before the action |
| Memory-lapse mistake | interrupted, resumes with the wrong goal | keep the goal and progress in view; restore context after interruption |

Slips are frequent among experts and are fixed by layout and constraints. Mistakes are fixed by information. Calling a slip "user didn't read" is the most common wrong diagnosis.

## Ranking

| Rank | Consequence | Examples |
|---|---|---|
| 1 | loss: data, money, booking, privacy, safety | deleted without undo, paid twice, message sent to the wrong person |
| 2 | blocked task | cannot find the action, form will not submit, dead end |
| 3 | friction | extra steps, doubt, retyping, slow response |

Within a rank, order by how often the step is used and how many people reach it. Ask "why" until the answer is a property of the design, not of the person.

## Quick heuristic pass (after the walkthrough, not instead)
Status visible · words of the person, not the system · undo and exit everywhere · consistent with the platform · errors prevented · recognition over recall · shortcuts for frequent users · nothing on screen that is not needed for the step · errors explained with a way out · help findable at the point of need.
