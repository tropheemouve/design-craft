Use for: seeing what a strong result looks like and how it leaves the default answer.

## 1. Website of a children's dental clinic in Vilnius (light theme, screen)

**Request**: "Dantukai, a children's dental clinic in Vilnius, ages 2-12, parents book online. Friendly, not scary, not hospital. Every competitor is white and sky blue. Need a palette with hex and proof it is readable."

**Default answer**: sky blue `#7EC8E3` accent, white background, light grey `#AAA` captions, a cartoon-tooth mascot on a pastel gradient. Everything labelled "friendly".
Weak: the competitors' palette, unmeasured captions, no areas.

**Strong answer**
Idea: warm cream and berry, the colours of a sweet shop rather than a surgery, with one sunny yellow for the child's side of the page.
Leading contrast: cold-warm against the category (everyone else is cold). Chord: split from berry `#B3365C`; yellow `#F6C945` is re-lit for large shapes, green `#1F7A55` is hand-picked for success only. Grey check: berry L 0.53, yellow L 0.85, cream L 0.98, ink L 0.28: groups stay apart in grey.

| Role | Hex | Checked pair | Ratio |
|---|---|---|---|
| background | `#FFF8EE` | text `#2B2540` | 13.81:1 |
| muted text | `#6A6280` | on background / on surface `#FCE9C8` | 5.42:1 / 4.80:1 |
| accent (link, book button) | `#B3365C` | on background | 5.53:1 |
| on-accent | `#FFF8EE` | on accent | 5.53:1 |
| yellow band | `#F6C945` | heading `#2B2540` on it (large, 3) | 9.26:1 |
| success | `#1F7A55` | on background | 5.01:1 |
| input border | `#8C849F` | on background (ui, 3) | 3.36:1 |

Failed and fixed: yellow against cream is 1.49:1, so it never draws an edge or a text; it is only a filled band with dark ink on it.
Area: 78% cream, 14% surface and ink, 5% yellow (hero band, price badges), 3% berry (book button, links). Hover `#8F2447` (7.92:1).
Avoided: sky blue and white.
Not checked: yellow judged only as a chip; no colour-blind view, success and error differ by icon and label.

**Why it is stronger**
- The one pair that cannot work (yellow on cream, 1.49) is banned in the plan, not found in review.
- Berry stays at 3% of the area, so the single booking button is the loudest thing on the page.

## 2. Poster for a jazz week in Kraków (print, Russian text)

**Request**:
```
Афиша «Неделя джаза», A2, Краков, 9–15 сентября, тираж 400, печать в 3 краски на кремовой бумаге. Нужны цвета, которые видно с 5 метров.
```

**Default answer**: dark blue to purple gradient, neon pink title, white text, saxophone silhouette. Four-colour process assumed.
Weak: gradient and neon cannot be printed in 3 inks, and the title contrast is unmeasured.

**Strong answer**
Idea: a club wall at night, oxblood velvet with one brass lamp. Leading contrast: light-dark with one warm spot. Three inks plus the paper: paper `#F1E6D0`, oxblood `#6E1423`, teal `#1F6F70`, ochre `#E3A62B`.
Grey check: L 0.36, 0.50, 0.76, 0.93: four steps, holds in black and white.

| Pair | Ratio | Use |
|---|---|---|
| paper on oxblood | 9.49:1 | title, reversed out |
| oxblood on paper | 9.49:1 | dates, venues, small text |
| ochre on oxblood | 5.45:1 | the numeral of the week, large only |
| teal on paper | 4.75:1 | programme text on the lower band |
| ochre on paper | 1.73:1 fails | never text; shapes only |
| teal on oxblood | 1.99:1 fails | never touching; keep paper between them |
| ochre on teal | 2.73:1 fails | not used together |

Area: oxblood 60% (full bleed), paper 25% (lettering and a lower band), teal 9% (the band's rules and a thin frame), ochre 6% (one brass circle and the date numeral).
Avoided: gradient and neon; flat spot inks only.
Not checked: ink on real stock (ask the printer for a drawdown); overprint of ochre on teal.

**Why it is stronger**
- It is built for the stated press run: 3 inks, flat fills, paper counted as a colour.
- Three failing pairs are listed, so the layout cannot walk into them.
- The Russian title is reversed out at 9.49:1, large and readable at 5 m.

## 3. Debugging dark mode for a freight-tracking dashboard (brand blue fixed)

**Request**: "Shipment tracking dashboard for dispatchers, brand blue `#2563EB` is fixed, dark mode looks muddy and the table lines vanish. Fix it, keep the blue."

**Default answer**: invert the light theme, pure black `#000`, brand blue everywhere, grey `#555` borders, white text.
Weak: pure black smears, blue links fail, and no pair is measured.

**Strong answer**
Measure first: brand blue on `#14161C` is 3.49:1, fine as a button fill or icon (ui, 3); on the card surface `#1D2028` it drops to 3.15:1, too low for link text (4.5). Keep `#2563EB` for fills; derive a link shade, `#7C9CF5` at 6.82:1. White label on the blue button: 5.16:1.

| Role | Hex | Pair | Ratio |
|---|---|---|---|
| background / surface | `#14161C` / `#1D2028` | body `#E6E8EF` | 14.77 / 13.30 |
| muted | `#9AA1B2` | on bg / surface | 6.98 / 6.29 |
| accent fill | `#2563EB` | on bg (ui) | 3.49 |
| link | `#7C9CF5` | on bg | 6.82 |
| danger text | `#F2767B` | on bg | 6.59 |
| table border | `#7A8296` | on surface (ui, 3) | 4.23 |

Failed and fixed: borders `#5A6070` (2.59) and `#4B5262` (2.08) on the surface; moved lightness only, hue kept. A decorative row divider may stay at 8% white; the input edge may not.
Log: brand blue fails as text on dark; the text variant is derived, the logo is unchanged.
Avoided: invert-and-pure-black. Not checked: OLED smear on long tables; test on a phone.

**Why it is stronger**
- It respects the client's fixed colour and solves the conflict with a derived shade and a log line.
- "Lines vanish" gets two measured failures and one fix.

## Tells of a default answer
- Blue-to-violet gradient, or a pastel gradient, as the identity.
- Pure white on pure black, or a dark theme made by inversion.
- Accent colour that never appears in the layout, or appears in 40% of it.
- The category's own colours (sky blue for dentists, navy for logistics) with no reason to match them.
- "Readable" or "accessible" with no ratio next to the pair.
- Colour named by mood ("friendly") instead of by tone, hue and area.
- Swatches only: no area shares, no grey check, no named unchecked items.
- A brand colour altered to pass, or ignored where it fails.
