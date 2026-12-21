# Second Wind: design

An invented workshop, made up to show the plugin at work. Brand decisions come from brand-craft's `brand.md`: the kite you mend, one panel always white.

## Brief
Updated 2026-12-21 by design-project
- One poster, 500 × 700 mm. Someone passing should read "Flies again." and see that one panel is different.

## Composition
Updated 2026-12-21 by build-composition
- Three options in `poster.txt`: A centred kite, B sail larger than the sheet, C headline on red. Chosen: B.
- Leading contrast: size. Three tone groups above 5 % (`look.py gray`).

## Grid
Updated 2026-12-21 by build-grid
- 6 × 8 modules; margins 20 top, inner, outer and 67.9 bottom, mm
- Column 70.8 mm, gutter 7.1 mm; a module holds 10 lines of text

## Type
Updated 2026-12-21 by set-type
- Text 15/20 pt, ratio 1.5, headline 256.5 pt. Mona Sans.

## Color
Updated 2026-12-21 by build-palette

| Pair | Ratio | Held to | Result |
|---|---|---|---|
| ink #0A0D12 on paper #F3F5F7 | 17.80 | 4.5 | pass |
| caption #55616A on paper | 5.81 | 4.5 | pass |
| deep red #C81E20 on paper | 5.24 | 4.5 | pass |
| ink on red #E72B2C | 4.42 | 4.5 | **fail** |
| white on red | 4.39 | 3.0 | pass, headlines only |
| red on paper | 4.02 | 3.0 | pass, headlines only |

Rule: small text never sits on the red. Where it must, the ground becomes deep red #C81E20 and white on it gives 5.73.

## Review
Updated 2026-12-21 by review-layout
1. Seen: the s of "Flies" cuts 2.5 mm into the sail. Fix: sail moved right. Now 41 mm clear.
2. Seen: the g of "again." runs 6 mm into the caption. Fix: caption moved to the foot of row 8. Now 21 mm clear.
3. Seen: the caption stops 1.5 mm from the sail. Fixed by both moves. Now 67 mm clear.

Not checked: a print proof, viewing distance.
