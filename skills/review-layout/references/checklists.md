Use for: the checklist of each layer in review order, and the table that turns a vague impression into a cause and a fix.

## Checklists (whole to detail)

**Purpose and first read**
- One job per screen or page; the first-read element is the job.
- Squint test: with `squint`, the dominant mass is the main message, not decoration or a photo background.
- Reading order equals importance; nothing important is read last.

**Hierarchy**
- 3–4 levels (title, subhead, body, caption), each recognisable at a glance.
- Levels differ by more than one cue where it matters (size and weight, or size and tone), by at least the ratios in `norms.md`.
- One accent per view; two shouting elements cancel each other.
- To strengthen a level, in this order: space, weight, size, then colour.

**Structure and alignment**
- Related items sit closer to each other than to anything else; gap between groups at least 1.5x the gap inside.
- Few left edges: from `edges`, 2–4 per section. Near-misses of 1–4 px are errors, not style.
- Margins equal on both sides and consistent across sections; image and caption share edges.
- Grid claimed: block edges land on column edges in the overlay; one deliberate break at most.
- Centred only short text (up to about 3 lines, buttons, titles); long text flush left.

**Type**
- Sizes in use: 3–5, from a scale, never 13/14/15 side by side.
- Body 45–75 characters per line, leading 1.4–1.6; headline leading 1.1–1.25.
- Capitals and small labels letterspaced +5–10%; lowercase body not letterspaced.
- One typeface family, or two with a clear job each; weights 2–3. No stretched or squashed glyphs.
- Cyrillic: the font really has Cyrillic (not fallback glyphs mixed in), all-caps blocks kept short, leading +0.05.
- Numbers in tables tabular; no lone word on the last line of a paragraph or headline.

**Colour**
- Order survives in `gray`: 2–4 tone groups, text clearly darker or lighter than its ground.
- Every text pair meets the thresholds in `norms.md`; checked with `color.py`, including text on photos and on tinted panels.
- 1 brand colour plus neutrals plus status colours; accent under about 10% of area.
- Meaning never by colour alone (icon, label, underline too).
- Greys on a coloured ground look tinted: pull a little of the ground hue into the grey.

**Details**
- Spacing from one scale (4/8 px steps, or the text step in print); no off-scale values.
- Every border, shadow, panel and rule has a job; remove it and see if anything is lost.
- Images: aspect ratio kept, resolution at least 2x display size on screens, one crop idea, subject not cut by the edge, text over photo has a scrim or a quiet area.
- Icons one style, one stroke weight, aligned to the text's optical centre.
- Screens: targets, field labels visible, focus states, reading order equals markup order.

## Symptoms → causes → fixes

| Looks like | Usual causes | Fix |
|---|---|---|
| Cheap, amateur | more than 5 sizes; default spacing everywhere; levels too close in size; centred long text; mixed alignments; saturated pure red/yellow/blue; stock-font mix | cut to 4 sizes at ratio 1.25–1.5; spacing from the 8 px scale; flush left; one accent; 2 fonts maximum |
| Flat, no focus | all elements the same size or weight; no tone mass; five equal cards | one element 2x the size or weight of the next; one dark or filled mass |
| Chaotic | 6+ left edges; near-misses; gaps of random size; no grid | snap to one grid; merge near-miss edges; spacing steps from one scale |
| Heavy, shouting | everything bold or capitalised; heavy rules; many accents; exclamation marks | one bold level; sentence case; remove rules that do not separate; one accent |
| Empty or unfinished | content small in a big field; margins uneven; no anchor | scale the key element up 1.5x; one strong edge or mass; trim the outer margin |
| Crowded | gaps equal to line height everywhere; no group gaps; text to the edge | 24–48 px between groups, 8–16 inside; margin at least 16 px phone, 24+ desktop |
| Hard to read | small or light text; ratio under 4.5; line over 80 characters; leading 1.0–1.2; tracked lowercase; busy background | size, colour and leading from `norms.md`; line 45–75; solid panel under text |
| Dated | gradients and bevels as default; light-weight thin type on tint; drop shadows on text; ornamental rules | flat fill; one weight step heavier; remove the effect |
| Muddy colour | mid-tone greys next to saturated ground; many hues at equal value; pure black on pure colour | tint greys with ground hue; lift value gaps; limit to one accent |
| Doesn't feel like one thing | mixed corner radii, icon styles, photo treatments, two button styles | one radius, one icon set, one image treatment, one primary button |
| Slide unreadable | paragraphs; body under 24 pt; low-contrast grey on a photo | one idea; 3–5 lines; 28+ pt body; 36+ pt title; scrim |
| Image feels pasted | stretched or low-res; wrong crop; different light from layout; no shared edge | restore ratio; crop to the subject; align to a column; tint or frame consistently |

Several symptoms with one cause (too many sizes + weak levels + default spacing) become one finding with the cause named.
