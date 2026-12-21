Use for: print margins, module math, matching captions and headings to body text, spreads.

## Order

Format → body size and leading → margins and type area → columns → rows → line count → placement.

## Margins

- Unequal margins look deliberate, equal ones look default. Bottom larger than top, or the block seems to slide down.
- Bound documents: outer : top : inner : bottom = 1 : 1.5 : 2 : 3, unit 8–12 mm on A4. Thick binding eats 3–8 mm of the inner margin: add it.
- Classic book page: inner : top : outer : bottom = 3 : 5 : 5 : 8, so the two pages of a spread pull together.
- Trimming can take up to 3–5 mm: keep the outer margin at 10 mm or more. Images that run off the page need 3 mm bleed (ask the printer).
- Folios and running heads sit in the margin, aligned to a column edge.

## Module math (what grid.py does)

L lines fit the type area, R rows of modules, g empty lines between rows (usually 1), leading p, size s.

| Value | Formula |
|---|---|
| Lines per module | n = floor((L − (R−1)·g) / R) |
| Row step | (n + g)·p: a whole number of lines |
| Picture height in a module | n·p − (p − s): the picture ends on the last baseline |
| Gap between pictures of neighbouring rows | g·p + (p − s) |
| Lines used | R·n + (R−1)·g; the rest goes to the bottom margin |
| Column width | (type area width − (C−1)·gutter) / C |

State both numbers in an answer: "module of 9 lines, step 120 pt; picture height 105 pt". Giving only "9 lines, 105 pt" reads as an arithmetic error.

Software uses the DTP point (0.3528 mm). Older European specifications use the Didot point (0.376 mm): `--unit didot`.

## Matching sizes to the text step

Every leading must share a common multiple with the body leading, so lines meet again every few rows.

| Body | Captions | Headings | Subheads |
|---|---|---|---|
| 9/12 | 7/8 (3 lines = 2 body lines) | 20/24 (1 = 2) | 12/12 bold, one line space before |
| 10/12 | 8/12, or 6/6 (2 = 1) | 18/24 or 20/24 | 12/12 bold |
| 11/14 | 8/10.5 (4 lines = 3 body lines) | 24/28 (1 = 2) | 14/14 bold |

- Space before and after headings in whole lines, so the text returns to the grid.
- An image is a whole number of modules high. Its caption lives in the same module: shorten the image by the caption lines plus one line.
- The calculator measures the module from the top of the letters to the last baseline; layout software aligns baselines. Turn on the baseline grid with the leading as its step and check a test print for what the image tops align to.

## Spreads

- Design the spread, not the page. Margins mirror; column positions for left and right pages are in the script output.
- An image may cross the fold; faces and text may not.
- Give facing pages a shared hang line.

## Sanity numbers

- Reading text: 45–75 characters (7–10 words) per line, read at 30–35 cm.
- A4 with 12 pt leading holds about 55–60 lines.
- A narrow column wants a smaller size, not tighter spacing.
