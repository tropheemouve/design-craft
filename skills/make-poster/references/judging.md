Use for: steps 3 to 6. You judge the rendered picture as someone who did not make it.

## First, the blind reading
Look at the small copies on the sheet, then at the full size. Answer in writing before you score:
1. What do I see first? What is it, literally?
2. What is this event? When and where?
3. What happens in the picture, what did I complete myself?
4. Which one would a passer-by photograph?

A subagent gets the PNG paths and these four questions, nothing about the brief or the intention. If it does not name the event or misreads the hero, the poster failed, whatever the plan said.

## Then five questions, 0 to 2 points each
| Question | 0 | 1 | 2 |
|---|---|---|---|
| Move | picture of the topic | an idea that needs explaining | seen in a second, and only here |
| First glance | several things compete | one leads, timidly | one thing, from across the street |
| Drawing | icon, clip art, broken shape | correct, impersonal, no material | a shape worth keeping without text |
| Type | default font, many sizes | clean | part of the picture, has a voice |
| School | none, or a costume | recognisable | its logic serves the event |

8 or more: a finalist. 5 to 7: redraw if the move has 2, otherwise drop. Below 5: drop. Do not raise a score because the work took long. If all four get 8 at first sight, you are being kind: rank them and name what the last one lacks.

## The decisive point
Every move has one spot where it happens: the crack under the blow, the edge where the word turns into sand, the gap where the letter was. The eye goes there and forgives nothing. Enlarge it and look:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/make-poster/scripts/poster.py" zoom a.html 300 180 260 260
```
Do the parts touch where they must? Does the force have a direction and a weight? Is the cause visible, not only the result? Redraw this spot before anything else on the sheet.

## What to fix first
Always the highest line that is wrong. Lower lines do not matter until it is right.

| What you see | Do |
|---|---|
| I had to explain it | another move; do not add a caption |
| polite, fits everywhere | enlarge the hero by half, crop it, empty the rest |
| hero and title fight | one of them down to a third, or fuse them |
| looks like an app or a web page | remove cards, labels, bars; two sizes of type; facts in one block |
| looks like an icon set | redraw the contour with fewer nodes and one true detail; change the angle |
| clever, but could advertise something else | let one thing from this very event in: its hour, its place, its danger |
| right but cold | name the feeling, change the one thing that carries it: colour, tilt, a gesture |
| dead area | crop the sheet to the hero or move the text; emptiness must have a shape |
| near miss | touch or clear by 5 % of the short side |
| small text is parked in a corner | give it a job: it lies on the shelf, stands under the ceiling, follows the cut |
| facts hard to find | one block, one edge, at least 1.6 % of the height |
| the two finalists look related | swap the ground, or replace the weaker one |

## Push: three leaps for one idea
Keep the move, change its staging. Every version must be recognisable as different from across the room.

| Leap | Try |
|---|---|
| Scale | the acting part alone fills two thirds of the sheet and leaves it; the rest of the title shrinks to a line |
| Ground | the strongest colour the event can bear, edge to edge; the acting part in its opposite; or full black |
| Voice | a face with the opposite temper: slab, fat geometric, condensed, stencil, cut paper; or letters drawn as paths |
| Place | title at the foot, up the side, across the diagonal, split over the edges |
| Time | the moment before or after: the letter has not fallen yet, has already left, is one of many |

Questions for the sheet: which one would be seen in a corridor with ten others? Which one has the feeling of the event? The most correct one is often not the answer to either.

## Between rounds
- Keep the previous PNG (`a1.png`, `a2.png`) and put both on one sheet. If the new one is not better at a glance, return to the old one.
- Change one big thing per round. Three small corrections are not a round.
- After the last round compare the finalists with the banned five once more: redrawing pulls back to the average.

## The last look
Cover the title: is the picture still about this? Cover the picture: is the title still set with intent? Mirror and shrink in mind: does the mass hold? Read every fact against the brief, letter by letter. The kind of event (play, lecture, concert) is a fact too: it stays on the sheet.
