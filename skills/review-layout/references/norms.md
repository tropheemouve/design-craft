Use for: the numbers a review compares against. Starting values, not laws: if the project sets its own, the project wins.

## Contrast (WCAG 2.x ratio, from `color.py contrast`)

| Element | Minimum | Better |
|---|---|---|
| Body text, under 24 px (or under 18.7 px bold) | 4.5:1 | 7:1 for small, thin or long reading |
| Large text, 24 px or 18.7 px bold and up | 3:1 | 4.5:1 |
| UI parts: input borders, icons that carry meaning, focus rings | 3:1 against neighbours | |
| Placeholder, disabled text | not required, but under 3:1 reads as absent | 4.5:1 for placeholder |
| Text over photo or gradient | measure at the worst spot: `pick` several points | solid panel or scrim 40–60% black |
Dark theme: avoid pure #FFFFFF on pure #000000 for long text; #E6E6E6 on #121212 is about 14:1 and calmer.
Tone groups in the image (`info`): 2–4 bands above 5% each.

## Size ratios between levels

| Pair | Minimum ratio | Comfortable |
|---|---|---|
| title : body | 2.0 | 2.5–3.5 |
| subhead : body | 1.25 | 1.4–1.6 |
| body : caption | 1.2 | 1.25–1.33 |
| adjacent levels at all | 1.2; anything below blurs into one level | scale 1.25 (major third) or 1.333 |
Distinct sizes in a layout: 3–5. Distinct weights: 2–3. Fonts: 1–2 families. Distinct accent hues: 1 (2 with a status colour).

## Text

| Item | Value |
|---|---|
| Line length, body | 45–75 characters (65 ideal); `max-width: 65ch` |
| Line length, slides and cards | 25–45 characters |
| Body leading | 1.4–1.6 (1.5 screen, 1.2–1.3 print at 9–11 pt); Cyrillic +0.05 |
| Headline leading | 1.1–1.25 |
| Body size, screen | 16–18 px; never below 14; mobile 16 minimum |
| Body size, print | 9–11 pt book, 10–12 pt reports |
| Caption, legal, labels | 12 px / 7–8 pt floor |
| Tracking | capitals and small labels +5–10%; large headlines −1–2%; lowercase body 0 |
| Alignment | long text flush left, ragged right; centre up to 3 lines |
| Paragraph signal | space or indent, not both; space = 0.5–1 line |

## Spacing

| Item | Value |
|---|---|
| Scale | 4, 8, 12, 16, 24, 32, 48, 64, 96 px |
| Inside group : between groups | 1 : 1.5 at least, 1 : 2–3 for clear separation |
| Margin, phone | 16–20 px; tablet 24–32; desktop 32–80 or auto |
| Card padding | 16–24 px; equal on all sides or deliberately 3 : 2 |
| Section gap, desktop | 64–128 px |
| Near-miss alignment | edges within 1–4 px of each other are errors |
| Left edges per section | 2–4 |

## Touch and screen

| Item | Value |
|---|---|
| Tap target | 44 x 44 pt (iOS), 48 x 48 dp (Android); WCAG 2.2 floor 24 x 24 CSS px |
| Gap between targets | 8 px minimum |
| Button height | 40–48 px; label 14–16 px |
| Form field label | visible always; placeholder is not a label |
| Retina screenshot | 2x or 3x: divide pixels |

## Formats

| Format | Starting values |
|---|---|
| Slide 1920x1080 | one idea; title 36–48 pt+; body 28 pt+ (never under 24); 3–5 lines; margin 96 px |
| Poster | title readable at 3 m, one focal mass, 3 levels, margin 5% |
| Email, 600 px | single column; body 14–16 px; button 44+ px high, full row on phone; images with alt text; text not baked into images |
| Social 1080x1350 or 1080x1920 | text 48 px+; stories keep top 250 and bottom 340 px clear; safe margin 64 px |
| Images on screens | at least 2x display width; keep aspect ratio; hero crop checked at phone and desktop |
