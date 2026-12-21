Use for: screen viewports, spacing scale, CSS grid patterns.

## Defaults by viewport

Use the product's design system if it has one. Otherwise:

| Viewport, px | Columns | Gutter | Side margin | Content width |
|---|---|---|---|---|
| 360–430 phone | 4 | 16 | 16–20 | fluid |
| 600–900 tablet | 8 | 24 | 24–32 | fluid |
| 1024–1280 laptop | 12 | 24 | 32–64 | fluid or 1200 |
| 1440 and up | 12 | 24–32 | auto | max 1200–1320 |
| Slide 1920×1080 | 12 | 24–32 | 96–120 | fixed title and content zones |
| Social 1080×1350, 1080×1920 | 4–6 | 24 | 64–96 | keep text out of the top 250 and bottom 340 px of stories |

## Spacing and rhythm

- One spacing unit, 8 px, with 4 for fine steps: 4, 8, 12, 16, 24, 32, 48, 64, 96. Gutters, paddings and gaps all come from it.
- Body line height a multiple of 4 (16/24, 18/28). Space between blocks in multiples of the line height.
- CSS has no true baseline grid. Approximate with line-height multiples; do not chase baselines across columns.

## Text width

Limit reading text with `max-width: 65ch` whatever the column span. On a 12-column desktop grid, text usually spans 6–8 columns.

## Narrowing

State for every block what happens at a smaller width: stack, shrink, reflow to fewer per row, or move into a menu. Stacking follows markup order, so markup order must equal reading order.

## CSS patterns

```css
.grid   { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; }
.span-7 { grid-column: span 7; }

/* cards that reflow without breakpoints */
.cards  { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 24px; }

/* contained content with full-bleed exceptions */
.page   { display: grid; grid-template-columns:
            [full-start] minmax(24px, 1fr) [content-start] minmax(0, 1200px) [content-end] minmax(24px, 1fr) [full-end]; }
.page > *      { grid-column: content; }
.page > .bleed { grid-column: full; }

@media (max-width: 900px) { .grid { grid-template-columns: repeat(8, minmax(0, 1fr)); } }
@media (max-width: 600px) { .grid { grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 16px; } }
```

- Components that live in different spans: size them with container queries (`@container`), not viewport queries.
- Rows of cards whose inner parts must line up (title, price, button): `grid-template-rows: subgrid`.
- Dashboards: 12 columns, widgets 3, 4, 6 or 12 wide, row height a multiple of the unit, gap 16–24.
