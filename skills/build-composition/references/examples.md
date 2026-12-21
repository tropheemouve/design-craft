Use for: seeing what a strong result looks like and how it leaves the default answer.

## Example 1: A3 poster, Russian-language stand-up night, Belgrade, read from 3-5 m

**Request**: A3 poster (1 : 1.414) for `Стендап без цензуры`, Belgrade, 14 March, 21:00, Klub Podrum, 1 200 RSD. Posted in shop doorways and read from 3-5 m. Two inks plus one accent, no photos.

**Default answer**: centred headline in a bold sans, a microphone icon under it, date and venue in a smaller centred line, purple-to-pink gradient. Everything centred, three similar sizes.
Weak: no level 1, the microphone could sell any event, and the date, the one fact a passer-by needs, is the smallest thing.

**Strong answer**
- Reading order: 1 the date as a giant `14` (the fact that decides whether to come), 2 the headline `Стендап без цензуры`, 3 `Belgrade · Klub Podrum · 21:00 · 1 200 RSD` in one block, bottom left.
- Options, same content, different leading contrast:

| Option | Structure | Leading contrast | Risk |
|---|---|---|---|
| A | `14` as two tall night-blue strokes, the `4` running off the right edge, text stacked left | size | the numerals read as bars, not a date: fixed by the headline bar saying `14 марта` |
| B | one cream spotlight cone from the top edge in a night-blue field, text low left | light-dark | quiet from 5 m; the cone carries no information |
| C | one night-blue wedge from the right edge across the sheet, text on the cream side | direction | the wedge pulls the eye off the text |

- Sheet at `--thumb 10`: A keeps the `14` as the first mass in the thumbnail, B shows a V-shaped light wedge, C a triangle. Gray on each option alone: A 25 % dark, 73 % light; B 79 % dark, 19 % light; C 32 % dark, 66 % light. The orange bar is 2 % in all, under 5 %, so two tone bands plus a small accent. B reads at 3 m but has no second level.
- Recommendation: A. Fixed on re-render: the first `4` stroke sat in the middle of the sheet, so the crossbar was widened to reach the right edge and the numeral now touches it on purpose.

```
# sketch.py spec (A3, safe margin outline)
size 1000 1414
outline 6 4.3 88 91.4 #888888
option A
bg #F3EAD7
bar 50 -6 14 78 #10222B
bar 70 -6 30 78 #F3EAD7
bar 70 -6 14 78 #10222B
bar 70 40 30 12 #10222B
bar 6 6 36 6 #E4572E
lines 6 14 32 2 3 1.6 #10222B
lines 6 86 30 3 1.0 1.2 #10222B
```
Avoided: centred headline plus icon; the date is the hero because the poster is judged in two seconds from a doorway.

**Why it is stronger**
- The 3-5 m viewing distance sets the scale: the `14` fills 50 % of the sheet width and 78 % of its height, the footer is never asked to read from the street.
- The cropped numeral ties the poster to the sheet's edges, and a Cyrillic headline with Latin place names needs no illustration.
- One accent (orange bar, 2 % of area) marks the headline, so the two-ink brief holds.

## Example 2: Story, bouldering gym, Innsbruck, new set of routes

**Request**: Instagram Story 1080 x 1920 for a bouldering gym in Innsbruck: `Neuer Set: 24 Boulder`, new routes from Saturday 7:00, entry as usual, chalk-and-slate brand with one signal yellow.

**Default answer**: climbing photo with a dark overlay, white centred title, rounded button `Jetzt klettern`, thin yellow frame. Title and button sit in the zones the app covers.
Weak: nothing says new or how many, and the button falls into the bottom 20 % where the reply bar sits.

**Strong answer**
- Reading order: 1 one big yellow hold (the new route's top), 2 headline `Neuer Set: 24 Boulder`, 3 `ab Sa 7:00 · Eintritt wie immer`.
- Structure: position and a colour accent. A line of four grey holds climbs diagonally from the lower right to the single yellow hold at the upper left: the route is the reading path. Slate field, large and empty, is the wall.
- Checks: safe zone outline set to the story rule (top 14 %, bottom 20 %, right 12 % clear): headline y 66-72 %, details y 74-79 %, last hold ends at x 84.5 %, all inside. Gray: 94 % dark, 4 % light, 1 % mid; only one band is above 5 %, so the plan is a dark field with a small bright accent, not a multi-tone one. The yellow hold (16 % of the width) is the first mass in the thumbnail, then the headline bar.
- Risk: sketch tests structure only; the real photo, type and colour are not checked. A very dark field leaves the grey holds faint, so check them on a phone.

```
size 1080 1920
outline 0 14 88 66 #888888
option A
bg #2B2F33
circle 80 58 9 #7C8790
circle 62 49 7 #7C8790
circle 46 40 8 #7C8790
circle 30 31 6 #7C8790
circle 38 21 16 #F2C230
bar 8 66 52 6 #ECE8DF
lines 8 74 38 2 1.8 1.4 #ECE8DF
```

**Why it is stronger**
- The holds are the product drawn as shapes, so the story says bouldering without a stock photo.
- One yellow hold says "the new one" and the four grey ones stand for the older set: novelty is shown, not written.
- Text avoids the zones where reply and send controls sit.

## Tells of a default answer
- Everything centred, three text sizes within 1.5 x of each other.
- No element cropped by an edge, even margins on all sides.
- Gradient background standing in for a leading contrast.
- An icon (microphone, lightbulb, rocket) that could belong to any event.
- The decisive fact (date, price, place) is the smallest text.
- Three "options" that differ only in colour or font.
- Button or logo inside the platform's overlay zone.
- Tone claims ("high contrast", "balanced") with no gray or squint run behind them.
