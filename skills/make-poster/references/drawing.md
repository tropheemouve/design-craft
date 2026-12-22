Use for: step 2, drawing the hero in SVG so that it looks made by a person.

## Order of work
1. Draw the hero alone, black on white, in three versions side by side on one page (`hero.html`): another angle, another degree of simplification, another crop. Before drawing write down four real proportions of the thing (length to width, where it is widest, where it bends, the smallest part). Render, open, ask what each one is without the title. A gull that looks like a plane is drawn again or its move is dropped. If none is worth keeping without text, no layout will save it.
2. Add the title. Decide who leads: the hero or the title, never both.
3. Add the facts as one block. Render again.

## Shapes
- **Silhouette first.** Fill it black in your mind: is it still this thing? Turn the object to its most telling side (a cup from the side, a hand from the back, a chair in three-quarter).
- **Few points.** Long confident curves with few nodes: `C` segments that run a third of the shape. Many short segments look nervous, circles and rounded rectangles glued together look like an icon.
- **Mix straight and curved.** A contour of arcs only is soft clip art. Set a straight cut against every long curve.
- **One true detail.** The nick in the ear, the tag on the teabag, the worn heel. One, exact, where the eye lands.
- **No faces by default.** Two dots and a smile make a mascot. If an animal or person is needed: from the back, cropped, as a silhouette, or one part (paw, hand, ear).
- **Scale past comfort.** Hero at 60 to 90 % of the width, or cut by the edge. When it seems big enough, enlarge it by half and look.
- **Hard to draw?** Change the move, not the standard. Body parts, crowds, vehicles in perspective fail in hand-written SVG; objects in side view, letters, tools, plants, vessels, food, shadows and cut shapes work.
- Shapes that must meet, meet exactly: compute the coordinates. Build repeats with a short script or `<use>`, not by hand.

## Letters as material
- `textLength` distorts; change `font-size` or `transform="scale(x,1)"` on purpose instead.
- Cut a word with `clipPath`: the same text twice, two clips, one half shifted.
- Letter as object: draw that letter as a path and set the rest in a font of the same weight. Compare stem widths: they must match.
- Letters that fill a shape: draw them as paths on a guide outline, equal gaps between neighbours.
- Tight display setting: negative tracking of 2 to 5 % for heavy sans, line spacing 0.85 to 0.95; look at every pair. Cyrillic Й, Ё, Ц, Щ, Д need room above and below.
- Align by eye: round and pointed letters stick out of the line a little, so the left edge of О, С, А moves out by 1 to 2 % of the size.

## Material: what is it made of?
A flat shape becomes a thing when one trait of its material is drawn, once, in the right place. Name the trait before drawing: crust is torn along the cuts and paler inside, floured on top; enamel is chipped at the rim; old paper is bent at a corner; wool frays; iron runs down in rust. A smooth brown disc is a drum, not bread. Draw that trait with irregular shapes, two or three flat tones, no gradient.

## A hand in it: `shapes.py`
What a hand does unevenly, or what consists of many parts, is not typed by coordinates. The script prints ready SVG:
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/make-poster/scripts/shapes.py" brush "120,900 300,300 520,860" --width 90 --dry 0.8 --seed 3
```
| Need | Command |
|---|---|
| lettering, a wing, smoke, a figure in a few strokes | `brush`: each stroke is one gesture, three to seven strokes in all |
| loaf, stone, head, puddle, cloud | `blob` |
| cut-paper pieces and letters | `cut` with the main corners of the shape |
| cracks, dry branches, lightning, torn crust | `crack`: X Y is exactly the point of impact |
| sand, crumbs, snow, seeds falling and lying | `grains` |
| shadow, light, dusk, volume in one ink | `tone`, clipped by the shape |

Try three seeds and keep one. One kind of hand per poster, and the title gets the same hand: brush lettering beside a brush drawing, cut letters beside cut paper. Misprint: the second colour shifted by 3 to 6 px with `mix-blend-mode: multiply`. Never any of it on small text. Swiss, Dutch and Object posters may use one such element as the thing that breaks the order.

## Colour
- Choose by the leading contrast: light against dark, warm against cold, one pure among muted. Two or three flat colours and paper.
- Ground first, and it need not be the topic's obvious colour. Night is not always navy, nature not always green, love not always red. The machine's favourites: orange-red as the one accent, cream paper, navy with yellow, dark green with cream. At most one of the four posters uses any of them. Take the pair from the event instead: the enamel of that hospital, the tiles of that station, the inside of a fig.
- Pure colours need unequal areas. The accent sits on the move, nowhere else.
- Small text goes on the calmest pair.

## Signs of the machine: remove on sight
Labels in tiny spaced capitals above every fact; facts in cards, columns with captions "WHEN / WHERE"; pills, buttons, arrows, icons, badges; a thin frame around the sheet; a coloured footer bar; everything centred; soft glow, vignette, starry noise; three equal circles; invented slogans; a hero that sits politely in the middle with equal air around it.
