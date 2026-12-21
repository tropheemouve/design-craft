Use for: setting Russian and other Cyrillic text (Ukrainian, Bulgarian, Serbian differ in a few glyphs and quotes).

## Why numbers shift
Russian words average about 6–7 letters against 5 in English and many letters are wider, so lines break at awkward places, rags are rougher and the same copy fills more lines. Dense vertical stems (`и, н, м, п`) make lines look darker, so they need more air.

| Parameter | Latin start | Cyrillic start |
|---|---|---|
| Measure | 66 characters, 45–75 | 55–65 characters, range 40–70 |
| Body size | 16 px | 17–18 px (or 16 px with a wide, large x-height face) |
| Line height | 1.5 | 1.55–1.6 |
| Heading line height | 1.1–1.25 | 1.15–1.3 (Cyrillic capitals and long words need air) |
| Tracking, lowercase | 0 | 0 to +0.01 em |
| Tracking, display | -0.02 em | -0.01 em at most; narrow stems collide when cut hard |
| Capitals, all-caps labels | +0.05 em | +0.06 to +0.10 em; avoid for text over 3 words, caps hide word shapes |

`typescale.py --script cyrillic` applies the measure and line height.

## Headings and long words
Words of 12–20 letters (`ответственность`, `взаимодействие`) overflow narrow columns. Rules:
- Keep `hyphens: auto` with `lang="ru"`; check that the browser actually breaks words (support for Russian hyphenation differs by browser and platform; test the target ones).
- Phone headings: 24–28 px with `overflow-wrap: break-word`; test with the longest word the product shows.
- Narrow buttons and tabs: shorten the label before shrinking type; Russian UI text runs 20–30 percent longer than English.
- Never fake hyphens by hand-typing; use `&shy;` for words that must break in a known place.

## Punctuation
| Item | Rule |
|---|---|
| Quotes | `«ёлочки»` outside, `„лапки“` for a quote inside a quote. Never "straight" or “English” quotes in Russian copy |
| Dash | Em dash — with spaces on both sides, spaces non-breaking before it: `слово&nbsp;— слово` |
| Dialogue | em dash at line start, then a space |
| Ranges | en dash without spaces: 2020–2025, 10–15 |
| Hyphen | word-internal only (`кто-то, по-русски`), no spaces |
| Minus | − (true minus) with numbers, not a hyphen |
| Ellipsis | … single character |
| Number and unit | non-breaking space: `5&nbsp;кг`, `15&nbsp;000&nbsp;₽`, `12&nbsp;мая` |
| Thousands | non-breaking thin or normal space, decimal comma: 1&nbsp;234,56 |
| Initials | `А.&nbsp;С.&nbsp;Пушкин`, non-breaking between initials and surname |
| Percent | `50&nbsp;%` with a non-breaking space (preferred in Russian typography) |

## Non-breaking spaces after short words
Do not leave a one- or two-letter word at the end of a line. Glue (`&nbsp;` or U+00A0) after: `в, к, с, у, о, и, а, но, за, на, по, от, до, из, для, не, ни, же, ли, бы, он, на, при, над, под, без, про.` Also before the particles `же, ли, бы`, and before — (dash). For generated text, a regex in the template layer: replace `(\s)(в|к|с|у|о|и|а|но|за|на|по|от|до|из|не|ни)\s` with the same word plus `&nbsp;`, case-insensitive. Write the rule in the answer so the person can apply it in their CMS or build step.

## Fonts and glyph checks
- Confirm the face has Cyrillic with the italic and bold styles too; some families have Cyrillic only in roman. Faux italic on Cyrillic distorts `д, т, г, и.`
- True Russian italic reshapes `д, т, п` (g-, m-, n-like forms) rather than slanting roman; a font with real Cyrillic italic is needed for emphasis in book setting.
- `Ё`: a reference text with `«ё»` must show it in the sample; check that the glyph exists and the diaeresis does not collide with the line above (add 0.05 leading when text has many capital `Ё`).
- Test with real copy: `«Объём съёмок увеличился втрое»`, a long unbroken word, digits and ₽.

## Checks
Count characters per line in three real lines (spaces included) → 55–65. Look at the longest heading on a 360 px screen. Search the text for ` - ` (hyphen as dash) and straight quotes.
