Use for: classifying a typeface by the job it must do, deciding which features are required, using variable fonts, and handling scripts other than Latin.

## Job first

| Job | Needs | Look for | Avoid |
|---|---|---|---|
| UI (buttons, forms, nav, dense screens) | legibility at 12-16 px, distinct I/l/1 and O/0, several weights, tabular figures | large x-height (about 0.50-0.55 em), open apertures, generous spacing, 4+ weights, a screen-tuned or variable file | tight display faces, hairlines, ultra-condensed |
| Long reading (articles, books, reports) | italics and bold in the same family, calm texture, 45-75 characters per line | moderate contrast, sturdy serifs or a humanist sans, text weight not too light, small caps and oldstyle figures if wanted | display cuts, light weights, tight tracking |
| Display (headlines, posters, covers, logos) | character at 32 px and up | a display or optical-size cut, strong shapes, tight but even spacing | using it below about 24 px, long text |
| Data (tables, dashboards, prices, code) | tabular lining figures, clear punctuation, zero distinct from O | `tnum` and `lnum` present, a monospaced or tabular-figure sans, narrow enough for dense columns | proportional-only figures, old-style figures in columns |

A text face used for display looks timid; a display face used for text tires the eye. If one job is dominant, choose for it and let the family stretch to the other.

## Required features (check each, do not assume)

| Feature | Needed when | Tag |
|---|---|---|
| tabular figures | prices, tables, timers, counters that must not jitter | `tnum` |
| lining figures | all-caps, UI, tables | `lnum` |
| oldstyle figures | running text in a book-like voice | `onum` |
| small caps | acronyms in text, labels | `smcp`, `c2sc` |
| case-sensitive forms | punctuation next to capitals | `case` |
| kerning | always | `kern` |
| localised Cyrillic forms | Bulgarian or Serbian italics | `locl` |
| italic and bold in the family | any long text; faux italics and faux bold are a fail | check file list |

Web: enable with `font-variant-numeric: tabular-nums lining-nums;` or `font-feature-settings: "tnum", "lnum";`. A feature tag existing in the file is not proof it covers the script you need: use `--script cyrl` and test.

## Variable fonts

- One file holds a range of weights (`wght`), sometimes width (`wdth`), optical size (`opsz`), slant (`slnt`) or custom axes. Use one when you need 3 or more weights or intermediate weights (450, 550); a static file is lighter when you need one or two cuts.
- Read the axes from `fontcheck.py` and set exactly the range you use: `font-weight: 300 700;` in `@font-face`.
- `opsz` auto-adjusts detail for size: enable `font-optical-sizing: auto`; at display sizes it sharpens contrast, at small sizes it opens spacing.
- A variable file is often 1.5-3x one static file but replaces four or more of them. Compare total bytes of what you load.
- Variable Latin files do not guarantee Cyrillic axes behave the same: test Cyrillic at the extreme weights.

## Other scripts

- Cyrillic: coverage is the first filter. Many Latin-first families lack it entirely or have it only in some weights or italics. Check `cyrillic` plus `cyrillic-ext` for Ukrainian, Belarusian, Serbian, Kazakh; check `№`. Cyrillic italics should be real italics, not slanted romans.
- Latin-ext: Turkish needs ğ Ğ ı İ ş Ş; Polish ł Ł ą ę; Romanian ș ț (comma-below, not cedilla). Use `latin-ext`.
- Arabic, Hebrew, Indic, CJK: a Latin face does not extend to them. Pick the script's own family, then match x-height and weight to the Latin face rather than the style names. Test shaping on real text; coverage counts do not prove joining and marks work.
- Mixed scripts: set the Latin and the other script from fonts of equal apparent size; adjust with `font-size-adjust` or `size-adjust` in `@font-face`, and test line height with the taller script.
