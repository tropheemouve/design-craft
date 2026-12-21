Use for: seeing what a strong result looks like and how it leaves the default answer.

## Example 1: booking app for a veterinary clinic in Warsaw

**Request:** "Clinic booking app, iOS and Android plus a web admin. Polish UI, visit prices in zł (120 zł for a check-up), a day schedule with time slots, pet and owner names with Polish letters. Free fonts only."

**Default answer:** "Use Poppins for headings and Inter for body. Both are free, modern and support Polish." No file opened, no Polish letters tested, two families for a UI that has one job, no word about the slot times.
Weak: the support claim is unchecked, and the answer is the same for any app in any country.

**Strong answer:**
Recommendation: one family for the whole UI, the clinic name set in the same family at a heavy weight. No second font.
Assumption: phone first; no brand font yet.

| Candidate | Status | Job fit | Weak point | Source, licence |
|---|---|---|---|---|
| system-ui (SF on iOS) | checked: `SFNS.ttf` | UI, tnum, `case`, wdth 30-150 | looks like every other app; Android shows Roboto, unchecked | preinstalled |
| Figtree | unchecked | friendly, even digits for slots, 300-900 | low contrast between I and l | Google Fonts, OFL |
| Nunito Sans | unchecked | soft, calm for a pet-owner audience | light weights thin on small phones | Google Fonts, OFL |
| Optima (rejected) | checked: `Optima.ttc` | humane, warm | lacks the Polish letters | system only |

Real output, `fontcheck.py SFNS.ttf --text "Wizyta 120 zł ąęłńóśźż ĄĘŁŃÓŚŹŻ"`:
```
x-height 0.508 em, cap height 0.705 em
latin-ext     128/129 PARTIAL   missing: ŉ      (irrelevant for Polish)
--text        all characters present
tnum yes   case yes   zero no
```
and for Optima, same text: `latin-ext 10/129` and `--text MISSING: Ą ą Ę ę Ń ń Ś ś Ź ź Ż ż`.
```css
font-family: "Figtree", system-ui, -apple-system, Roboto, "Segoe UI", sans-serif;
font-variant-numeric: tabular-nums;  /* time slots, prices */
```
Weights 400, 600, 800. Run `fontcheck.py` on the downloaded Figtree file before it is final.
Test: `120 zł`, the longest surname, `Żółć Gęślą Jaźń`, 12 px slot labels, dark mode.

**Why it is stronger:**
- The Polish letters decided the shortlist, and Optima was dropped by a measured result.
- Tabular numerals are named for the slot grid, where digits must not jitter.
- The stack says what Android users see (Roboto).

## Example 2: Russian-language essay site about architecture, published from Yerevan

**Request:** "Longreads in Russian about buildings and cities, about 1,800 words each, issue numbers like `№ 14`, guillemets, dashes, prices in €. Readers are on laptops and phones in the evening. Self-hosted on a small budget."

**Default answer:** "Georgia for headlines and body, it is classic and readable." Weak: Georgia cannot be self-hosted as a web file, and nothing was opened.

**Strong answer:**
Recommendation: one text serif with true italics, no second family; contrast comes from weight and size.

| Candidate | Status | Weak point | Source, licence |
|---|---|---|---|
| Literata | unchecked | wide, a long line breaks sooner | Google Fonts, OFL |
| PT Serif | checked: `PTSerif.ttc` | no small caps, sturdy at display sizes | Google Fonts, open ParaType licence |
| Charter (rejected) | checked: `Charter.ttc` | file lacks `№` | system only |

Real output, `fontcheck.py Charter.ttc --text "№ 14 · «Ереван — город» 1 250 €" --script cyrl`: `cyrillic 66/67 PARTIAL missing: №`, `--text MISSING: №`, `fsType 4: preview and print embedding only`. Same run on PT Serif: `cyrillic 67/67 complete`, `€ yes`, `--text all characters present`, `fsType 0`, `smcp no`. Georgia: `fsType 8: editable embedding only`.
So Georgia is only the fallback (Cyrillic complete, € yes), never a file to ship. PT Serif is checked on the file; Literata stays `unchecked` until its download is run the same way:
```css
font-family: "Literata", "PT Serif", Georgia, "Times New Roman", serif;
```
```
№ 14 · «Ереван — город на розовом туфе» · 1 250 €
```
Test: the string above at 18 px on a phone, 60-66 characters per line, and an italic `«в тексте»`.

**Why it is stronger:**
- `№`, the guillemets, the dash and `€` are tested on the character string this site really uses.
- Licence and embedding flags came from the files.
- The fallback is a checked Cyrillic font, so a slow connection does not swap in a different design mid-sentence.

## Example 3: invoice and price table for a bicycle repair cooperative in Dublin

**Request:** "Invoice template and a price table, € amounts up to 1 285,00, English text, printed and on screen. Dense, 11 pt, columns must line up."

**Default answer:** "DIN for a technical feel, bold for amounts." Weak: it chose by mood.

**Strong answer:** Real output, `fontcheck.py "DIN Alternate Bold.ttf" --text "€ 1 285,00 €45,50"`:
```
x-height 0.718 em   currency 4/15   key signs: € NO
--text MISSING: €   tnum no   fsType 4: preview and print embedding only
```
It fails on the one sign the table is made of. Arial: `€ yes` but `tnum no`. System-ui is the checked baseline: `SFNS.ttf` gives `€ yes`, `tnum yes`, `--text all characters present`. Shortlist: system-ui (checked), IBM Plex Sans (unchecked, tnum expected, OFL), Source Sans 3 (unchecked, calmer, OFL). Pick Plex Sans, check `€` and `tnum` on the file before use; weights 400, 500, 600. Set `font-variant-numeric: tabular-nums lining-nums;` and right-align amounts.

**Why it is stronger:**
- It rejects the obvious pick with a file result tied to the cooperative's currency.
- Tabular numerals are a hard filter for a price column, and Arial fails it too.

## Tells of a default answer
- Inter, Poppins, Montserrat, Roboto, Playfair named without a reason from this project.
- "Supports Cyrillic/Polish" with no `fontcheck.py` result and no `unchecked` label.
- A pair for a job that needs one family.
- Mood words ("modern", "friendly") instead of the job and its features.
- A commercial or system-only font recommended for embedding.
- A fallback stack that is only generic or lacks the script.
- Sizes compared at equal point size, not equal x-height.
- No test string from the project's own text.
