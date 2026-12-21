Use for: contrast thresholds and what they miss, colour-vision checks, not relying on colour alone, print and CMYK.

## WCAG thresholds

| Element | Ratio | Mode in `check` |
|---|---|---|
| body text, small text, placeholder, muted text | 4.5:1 | `text` |
| large text (24 px, or 19 px bold, and up) | 3:1 | `large` |
| input edges, icons that carry meaning, focus ring, chart marks, selected-state indicators | 3:1 | `ui` |
| decorative lines, disabled controls, logos | no requirement | mark as such |

Aim 7:1 for long reading text and for small text on photo or gradient backgrounds. On images, measure the worst spot: `look.py pick` at the lightest and darkest pixels under the text, or put a scrim behind it and check against the scrim.

What the ratio does not cover, so judge it separately:
- Thin weights and tiny sizes fail at the same ratio: below 14 px or weight under 400, add margin (aim 7:1).
- WCAG 2 over-rates some light-on-dark and dark-on-mid pairs; the lightness difference in a grey copy (`color.py gray`) should agree. If the ratio passes but the grey copy is murky, trust the grey copy and raise the gap.
- Hue-only differences (red beside green at equal lightness) read as a ratio near 1.1:1: they are not separated for many viewers, whatever the hues look like.
- Glare, screen brightness and age change readability; the ratio is a floor, not proof.
- APCA is a lightness-contrast model that handles dark mode and font weight better. Report WCAG ratios (the legal reference) and use APCA only as a second opinion when asked.

## Colour alone

Every meaning carried by colour needs a second carrier:

| Meaning | Second carrier |
|---|---|
| error, success, warning | icon and text label ("Error: …"), not just a red border |
| link inside body text | underline, or 3:1 against the body text plus a non-colour cue on hover and focus |
| selected, active | shape: bar, check mark, weight |
| chart series | direct labels, line dash, marker shape; 3–5 series per palette, then group |
| required, on/off toggles | text or position |

## Colour-vision deficiency

About 1 man in 12 has red-green deficiency; blue-yellow and total loss are rare.
1. List the pairs that differ mostly in hue: red/green, green/brown, orange/green, blue/purple, pink/grey.
2. Compare their lightness with `color.py gray HEX HEX`: a lightness gap of 0.15 L or more survives all deficiency types.
3. Under the gap: change lightness first, hue second, and add the second carrier above.
4. Say honestly what was not seen. No simulator was run unless the person gave a screenshot through a tool; name the pairs to test in a simulator (browser dev tools: Rendering → Emulate vision deficiencies).

## Print

Screen hex does not survive print. RGB gamut is larger: saturated blues, greens, oranges and neon colours shift duller in CMYK, often by a visible step.

| Decision | Rule |
|---|---|
| process (CMYK) vs spot (Pantone) | 1–2 brand colours on a long run → spot; photos or 3+ colours → CMYK |
| total ink | at most 280–300% on coated, 240–260% on uncoated and newsprint; check the printer's profile |
| rich black | for large black areas 60/40/40/100 within the limit; text under 14 pt in 100 K only, never four colours (misregistration) |
| small text | single plate where possible; no reversed text under 8 pt in a multi-plate colour |
| paper | uncoated darkens and softens everything by one tone step: lighten the artwork or proof on the stock |
| gradients | steps show at low ink; add 1–2% noise or keep range over 20% |
| black and white photocopy | check the grey copy: tones must still separate |

Process: convert in the design tool to the printer's profile, look at the converted colours (they change), then re-run `check` on the converted hex values. Say the final hex are only an estimate until a printed proof exists. Ask the printer for the profile name; do not invent one.
