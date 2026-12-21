Use for: seeing what a strong result looks like and how it leaves the default answer.

## Example 1. Print: annual report of a natural history museum, Tartu

**Request**: "A4 annual report (210×297 mm) for a regional natural history museum in Tartu: specimen and exhibition photos, visitor and budget tables, English body text with Russian captions, 9/12 pt. Make the grid; pictures must end on a text line."

**Default answer**: "Use a 12-column grid with 15 mm margins and a 5 mm gutter. Photos span 4 or 6 columns. Body text 9 pt." Round numbers, no leading, no row height, no bottom margin.
Weak: twelve columns for three picture widths, equal margins, nothing a layout can be snapped to.

**Strong answer** (`grid.py --page 210 297 --margins 18 28 24 14 --columns 4 --rows 4 --size 9 --leading 12 --gutter 12 --text-span 2`)

| Item | Value |
|---|---|
| Type | 4 columns × 4 rows; 9/12 pt baseline grid |
| Margins, mm | top 18, bottom 30.3 (includes 2.3 remainder), inner 24, outer 14 |
| Text area | 172.0 × 248.7 mm; 59 lines, all used |
| Column / gutter | 39.8 mm / 4.2 mm |
| Module | 14 lines + 1 empty = row step 63.5 mm |
| Picture height | 1 row 58.2 mm; 2 rows 121.7; 3 rows 185.2; 4 rows 248.7 |
| Picture width | 1 col 39.8; 2 cols 83.9; 3 cols 127.9; 4 cols 172.0 |
| Columns, right page, mm | 24.0–63.8; 68.1–107.9; 112.1–151.9; 156.2–196.0 |
| Columns, left page, mm | 14.0–53.8; 58.1–97.9; 102.1–141.9; 146.2–186.0 |
| Rows from top, mm | 18.0–76.2; 81.5–139.7; 145.0–203.2; 208.5–266.7 |

Placement: report text in 2 columns (83.9 mm, about 53 characters in Latin). Specimen photos take 1 col × 1 row (39.8 × 58.2), exhibition views 2 cols × 2 rows (83.9 × 121.7), a gallery opener 4 cols × 2 rows. Visitor and budget tables run 4 cols and break at row lines. Captions sit in a single 39.8 mm column; a Cyrillic caption such as `Лисица обыкновенная, коллекция музея, 1962` runs about 10% fewer characters per line than Latin, so set it and count lines before fixing the caption depth at 3 lines (36 pt).
Breaks the grid: one full-bleed field photograph per section opener. Avoided: the 12-column default, since only 1-, 2- and 4-column widths occur.
Not tested: no layout image yet; run `look.py grid` on the first spread (`--page 210 297`, mm).
Assumption: 4 rows chosen; a 6 × 5 alternative gave a 25.1 mm column too narrow for a Cyrillic caption.

**Why it is stronger**
- Four columns because the layouts use three widths (1, 2, 4); six would add a 3-column width nobody needs.
- 4 rows × 14 lines + 3 empty lines = 59, so no dead strip under the last picture.
- Picture heights (58.2, 121.7, 185.2, 248.7 mm) end on a baseline, so the caption beside a photo lines up with its lower edge.
- Inner margin 24 mm against outer 14 mm leaves room for the binding of a stapled or glued annual report.

## Example 2. Screen: operations dashboard for a cold-chain trucking company, Rotterdam

**Request**: "Grid for the operations dashboard of a cold-chain trucking company in Rotterdam: live fleet table, a temperature-alert strip, a route map, per-truck cards. Dispatchers use a 1440 px wall monitor; drivers' supervisors check it on phones and tablets. Check 390, 768 and 1440 px."

**Default answer**: "Use a 12-column grid, 1200 px container, 24 px gutter, stack everything on mobile." One breakpoint, container copied from a template, no line length, no statement of what collapses.
Weak: a stacked fleet table loses the temperature column, and a 1200 px container wastes 240 px on a wall monitor.

**Strong answer** (`grid.py screen` at three widths)

| Viewport | Columns | Gutter | Margin | Content | Column |
|---|---|---|---|---|---|
| 390 | 4 | 16 | 16 | 358 px | 77.5 px |
| 768 | 8 | 24 | 24 | 720 px | 69.0 px |
| 1440 | 12 | 24 | 48 | 1344 px | 90.0 px |

Spans at 1440: 3 → 318 px, 4 → 432, 5 → 546, 8 → 888, 12 → 1344.
Line length at 16 px: 390, 4 cols = 358 px, about 45 characters (alerts and cards only). 768, 6 cols = 534 px, about 67 (ok). 1440, 5 cols = 546 px, about 68 (ok).

CSS at 1440: `.grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; padding-inline: 48px; max-width: 1440px; margin-inline: auto; }`

Placement at 1440: alert strip 12 cols (1344 px) at the top, one line; fleet table 8 cols (888 px, fits 8 columns: truck, driver, route, set point, actual temperature, door, ETA, status); route map 4 cols (432 px). At 768: alert strip 8 cols, table 8 cols, map below as 8 cols, truck cards 2 × 4 cols (348 px). At 390: alerts become a stacked list of 4-col rows; the table keeps truck, actual temperature and status and opens a 4-col detail card; the map is a 4-col block with a fixed height.
Breaks the grid: an out-of-range temperature row bleeds to the viewport edge as the one coloured band.
Spacing: gutters and margins are multiples of 8 px.
Not tested: no screenshot; run `look.py grid layout.png --columns 12 --gutter 24 --margin 48 --container 1344 --baseline 8`.

**Why it is stronger**
- Three viewports because a wall monitor and a phone are both real; the fleet table is the block that decides each collapse.
- Table at 8 columns, map at 4: dispatchers read the numbers first, the geography second.
- Margin 48 rather than 120 gives the table 888 px instead of 800.

## Tells of a default answer
- 12 columns chosen before the content was counted.
- Equal margins on all four sides of a print page, no inner/outer difference.
- No row height: modules measured in "rows" with no text-line count or remainder.
- Gutter and margin values that are not tied to the type size or spacing unit.
- One breakpoint, or three breakpoints with the same column count.
- "Container 1200 px" with no check of line length in characters.
- Placement written as "image left, text right" without spans.
- No element allowed to break the grid, and no statement of what was not tested.
