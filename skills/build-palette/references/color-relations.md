Use for: choosing the leading contrast, the chord and the area shares; predicting how a colour shifts with neighbours and size; debugging a palette that clashes or looks muddy.

## Leading contrast: pick one

One contrast carries the piece; the others stay quiet. Two strong contrasts at full force read as noise.

| The piece needs | Leading contrast | How to run it |
|---|---|---|
| structure, legibility, hierarchy | light–dark | 2–4 lightness groups, ≥0.2 apart in OKLCH L; hues secondary |
| loud, festive, young, playful | hue | 3+ pure hues at similar chroma; separate them with white, black or neutral gaps |
| depth, mood, near and far | cold–warm | level the lightness of the warm and cold colours (within 0.05 L), or temperature turns into a light–dark contrast |
| tension held in balance, one strong pair | complementary | one colour dominates by area, the other is the spot; never 50/50 at full chroma |
| calm, premium, editorial, one accent | saturation | everything muted (chroma ≤0.05), one colour at full chroma |
| one element must win | area (extension) | small spot of the strongest colour on a large calm field |
| a neutral that looks clean on colour | simultaneous (control it) | tint the grey slightly toward the background hue |

## Chords on the 12-part circle

Run `color.py chord HEX TYPE`. The circle is the painters' red-yellow-blue one: the complement of blue is orange, not the screen's yellow. The script keeps the base lightness, so every chord member then needs its own lightness for its role.

| Chord | Character | Use with |
|---|---|---|
| analogous (3 neighbours) | calm, coherent | wellness, nature, finance; add a light–dark contrast or it goes flat |
| complement | strong, direct | sport, sale, a single call to action; one side as accent only |
| split (base + two neighbours of its complement) | contrast with less clash | most brands and products: the safe default for a two-hue system |
| triad | lively, balanced | kids, games, education, illustration; mute two of the three |
| rectangle / tetrad (square) | rich | illustration, data with many series, editorial systems; one hue dominant, one accent, two supporting |
| hexad | everything | patterns, festivals, maps; rarely a brand |

Adjacent hues one step off a complement vibrate along their edge at equal lightness. Want the vibration (poster, sale)? Keep it. Otherwise separate them with a lightness gap or a neutral line.

## Areas

Starting split: 60–90% dominant (usually a neutral or a calm hue), 10–30% secondary, 5–10% accent. The purer and lighter a colour, the smaller its area. Pure-colour pairs balance by area roughly at yellow : violet 1:3, orange : blue 1:2, red : green 1:1. Break the balance on purpose when one colour must win.

Size changes colour: a hue looks lighter and more saturated over a large area than in a swatch. Choose a large background colour on a full-screen preview, not on a chip. Thin lines and small text lose chroma and look darker: an accent used for 12 px text needs more chroma or less lightness than the same accent as a button fill.

## Neighbours change colour

- A grey on a coloured ground takes on the opposite hue. Tint the grey a little toward the ground (OKLCH chroma 0.01–0.02 at the ground's hue).
- The same colour looks darker on white than on black. Judge text colour on its real background.
- Light colours spread, dark ones shrink: white text on black looks bolder than black on white. Drop one weight step, or add 0.01–0.02 em tracking, for light-on-dark text.
- Mixing complements, or blending them in a gradient, makes mud in the middle. Route the gradient through a neighbour hue on the circle, through white, or interpolate in OKLCH (`linear-gradient(in oklch, …)`).

## Debugging a palette

Measure first: `look.py palette` for real area shares on a screenshot, `color.py gray` for lightness, `color.py check` for pairs. Then change one knob at a time, in this order:

| Symptom | Knob |
|---|---|
| falls apart, nothing leads | lightness: rebuild 2–4 tonal groups; check in grey |
| muddy, dirty | saturation: a mid-grey mixed into every colour; lift chroma of one colour, neutralise the rest fully |
| loud, cheap | area: accent above 10%, or two colours at full chroma; shrink or mute one |
| clash, vibration | neighbours: equal-lightness near-complements touching; add a lightness gap |
| wrong mood | hue: move the leading hue 1–2 steps on the circle, keep its lightness |
| cold or harsh neutrals | tint the neutrals toward the brand hue |

Keep the main colour group fixed while you debug the rest.

## Meaning

Colour meanings are convention and vary by market and sector: red means danger in UI, luck in China, a rise in Chinese stock apps and a fall in Western ones. Do not argue a choice from symbolism alone; tie it to the category, the brand personality and the competitors' colours (different from the nearest competitor is usually worth more than the right symbolism).
