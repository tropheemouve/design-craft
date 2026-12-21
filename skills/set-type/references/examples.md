Use for: seeing what a strong result looks like and how it leaves the default answer.

## 1. Russian blog of a small law firm in Almaty (Cyrillic, screen)

**Request**: Articles of 1,000–1,600 words on contracts, tenancy and inheritance, readers 30–60 who come from search on phones and laptops. Typeface is a Cyrillic-complete text serif. Headings include `Ответственность за неисполнение обязательств`. Set the type.

**Default answer**: `body { font-size: 16px; line-height: 1.5; }`, `h1 { font-size: 2.5rem }`, h2 2rem, h3 1.5rem, container 1100px, `text-align: justify`, straight quotes.
Weak: Latin starting values, a 1100 px line of about 120 Cyrillic characters, justified text with no hyphenation, nothing about long words, tenge amounts or non-breaking spaces.

**Strong answer** (`typescale.py --base 18 --script cyrillic --ratio major-third --down 1 --up 4 --fluid 360 1440 --min-base 17`)

Body: 18 px / 28 px (1.56), measure 59ch, flush left, `lang="ru"`, hyphens on.

| Step | px | Line height | Use |
|---|---|---|---|
| -1 | 14.4 | 24 | meta, date |
| 0 | 18 (17 at 360 px) | 28 | body |
| 1 | 22.5 | 32 | lead paragraph |
| 2 | 28.1 | 40 | h3 |
| 3 | 35.2 | 48 | h2 |
| 4 | 44.0 | 56 | h1 |

```css
body { font-size: clamp(1.062rem, calc(0.0926vw + 1.0417rem), 1.125rem); line-height: 1.56; }
.prose { max-width: 59ch; }
h1 { font-size: clamp(2.203rem, calc(0.805vw + 2.0221rem), 2.747rem); line-height: 1.27; text-wrap: balance; overflow-wrap: break-word; }
```
Details: quotes `«…»`, dash ` — ` with a non-breaking space before it, `20&nbsp;000&nbsp;₸`, `статья&nbsp;188`, `5&nbsp;%`; template regex glues `в, к, с, на, по, и, не` to the next word. On a 360 px phone the measure cap does not bind; at 1280 px it is 59ch.
Not tested: Safari hyphenation of `ответственность`; check by opening the longest heading at 360 px and at 200 percent zoom.

**Why it is stronger**
- Phone readers: 17–18 px body, never below 17, 14.4 px as the smallest size.
- Long legal words: the h1 line `Ответственность за неисполнение обязательств` is tested for overflow and given `overflow-wrap`, not shrunk.
- Amounts and article numbers carry non-breaking spaces, so a fee never splits from its currency sign.

## 2. Print: A5 season programme of a chamber orchestra in Bergen (Latin, print)

**Request**: A5 programme for a season of eight concerts, 95 mm text column, 10/13 pt body, programme notes in Norwegian, a table of dates, venues and ticket prices in NOK.

**Default answer**: body 10 pt, h1 24 pt, h2 18 pt, h3 14 pt, "line spacing 1.15", justified, numbers in the default proportional figures, straight quotes.
Weak: leadings are not tied to the body grid, so a heading pushes the next page's lines out of register; table figures do not align.

**Strong answer** (`typescale.py --print --base 10 --leading 13 --ratio minor-third --width 95`)

| Step | pt | Leading | Use |
|---|---|---|---|
| -2 | 7 | 13 | legal, credits |
| -1 | 8.5 | 13 | captions, table notes |
| 0 | 10 | 13 | body, programme notes |
| 1 | 12 | 19.5 | composer line |
| 2 | 14.5 | 19.5 | work title |
| 3 | 17.5 | 26 | concert heading |
| 4 | 20.5 | 26 | season title |

- Column 95 mm gives about 54 characters, inside 45–75. Spacing between blocks: 13 pt or 6.5 pt only.
- Justified only because hyphenation is on (set to `nb`) and 54 is above the 50 minimum; word spacing 80–120 percent; a 1 em indent as the one paragraph signal.
- Quotes `«…»`; ranges with an en dash, `19.00–21.30`; dates as `tors. 14. mars`. Table: tabular lining figures, `kr 450` right-aligned, concert numbers in capitals tracked +8 percent.
Not tested: printed proof; check rivers on three pages and that the body lines on a spread overlay.

**Why it is stronger**
- A5 with a 95 mm column forces 10 pt, so the numbers come from the page, not from habit.
- Every leading is a multiple of 6.5 pt, so the date table and the notes share lines.
- Ticket prices sit in columns, so tabular figures are the one detail that matters here.

## 3. Interface of a language-learning app made in Lisbon (Latin, interface)

**Request**: Mobile app, lesson screen with a target word, its translation, a streak counter and a progress count, English UI, Portuguese and Spanish words with accents, light and dark.

**Default answer**: system font, 14 px body, headings 20 / 24 / 32 px, `letter-spacing: 0.5px` everywhere, grey `#999` captions at 11 px, dark mode with the same weight.
Weak: 14 px body and 11 px captions fail the floors; no ratio; tracking on lowercase; thin white text on black glows.

**Strong answer** (`typescale.py --base 16 --ratio minor-third --down 1 --up 4 --dark`)

| Step | px | Line height | Use |
|---|---|---|---|
| -1 | 13.3 | 20 | meta (lesson number, hint) |
| 0 | 16 | 24 | body, answer options |
| 1 | 19.2 | 28 | translation, prompt |
| 2 | 23.0 | 32 | dropped |
| 3 | 27.7 | 36 | dropped |
| 4 | 33.2 | 44 | target word |

Steps 2 and 3 are under 1.2x apart and a lesson screen needs four levels, so they are dropped: 13.3 / 16 / 19.2 / 33.2. The target word at 33.2 px keeps its 44 px line, enough for `Ç` and `Ã` capitals above and `ç` below without clipping. The streak `12` and the count `7/20` use `font-variant-numeric: tabular-nums` so the counter does not jitter as digits change. Dark mode: weight 380 on a variable font, 400 on a static one, never 300.
Not tested: 200 percent zoom and 320 px width; check that `desenvolvimento` and a long Spanish prompt wrap in the answer buttons and that accented capitals are not clipped by `overflow: hidden`.

**Why it is stronger**
- A lesson screen is glanced at: one large word and three small levels serve it, not a long measure.
- The script output was edited with a stated reason (drop steps under 1.2x apart).

## Tells of a default answer
- Body 14–15 px on a phone interface, or 16 px with line-height 1.2.
- Sizes from the head (12, 14, 16, 20, 24, 32) with no ratio and no shown arithmetic.
- A 1000 px or wider text column, or no `max-width` at all.
- Justified text without hyphenation; `letter-spacing` applied to all text.
- Russian copy set with Latin numbers: 66 characters, 1.5, straight quotes, hyphen as dash.
- Prices and times in proportional figures.
- Heading, subheading and caption levels less than 1.2x apart.
- No line saying what was not tested.
