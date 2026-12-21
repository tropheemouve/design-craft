Use for: seeing what a strong result looks like and how it leaves the default answer.

## Example 1: screenshot of a hero, evening ceramics school in Porto

**Request**: "Landing page of Barro Noite, evening ceramics classes in Porto, 1280 x 800 screenshot. Visitors are locals who work days and look on phones and desktop; the one job is to sign up for a trial class at 35 EUR. It looks dull and nobody signs up, why?"

**Default answer**
- "The design is elegant but lacks hierarchy. Consider a bolder headline, more contrast, and more whitespace."
- "Use a consistent colour palette and make the button stand out more."
- "Add a stronger call to action."

Weak: no number, no fix as a value, and it would fit any page.

**Strong answer** (after `look.py info / gray / squint / edges / palette / pick` and `color.py contrast` on the test image)
```
What it is, for whom: hero, navy left, photo block right; locals after work; job =
sign up for the 35 EUR trial class.
First read: 1 beige photo block (36.8% of area)  2 nothing  3 the small orange button.
Findings, ranked:
1. Seen: headline, subline and price line are #6E7B96 on #2B3A55 = 2.68:1 (pick at
   90,270). Hurts: the promise and the price are the faintest things on the page; gray
   shows two tone bands, 61% dark and 37% light, no text band between them.
   Fix: #F2EBDD on #2B3A55 = 9.62:1 for headline and subline, #C4CBD8 = 7.00:1 for price.
2. Seen: button #D9733B is 180 x 48 px (0.8% of area) with a white 16 px label at
   3.24:1, label `Sign up`. Hurts: the one job has no weight in s.png and the label
   says nothing about the class. Fix: 240 x 56 px, fill #B4540A with #FFFFFF label
   (4.98:1), label "Book a trial class, 35 EUR".
3. Seen: left edges at x 64 (headline), 66 (subline), 72 (button, price line); near-miss
   8 px. Fix: all at x 64.
4. Seen: nav links #7D88A0 on #2B3A55 = 3.20:1 at 15 px, the address line #5F6C88 =
   2.16:1 at 13 px. Fix: #C4CBD8 (7.00:1) for both.
5. Seen: the photo block is a flat #C9A98A rectangle with no content. Hurts: it takes
   the first read and carries no mood. Fix: a photo of a wheel in evening light, or
   shrink it to 40% width.
Small things: logo 100 x 14 px reads as a caption; gap headline to subline 28 px.
Not checked: real fonts, mobile width, hover states. Assumptions: 1x screenshot.
Avoided: "make it bolder / add whitespace"; the cause is mid-grey text on navy and a
button too small for the job, so the fixes are two text colours and a size.
```

**Why it is stronger**
- It names the blue-grey on navy pair of this school and the 2.68:1 behind "dull", instead of a generic palette remark.
- The fix for the sign-up job (240 x 56 px, the price in the label) comes from the stated audience of busy locals.
- Findings 1 and 4 share one cause (grey text values), and are given as hex values that can be pasted.

## Example 2: CSS as text, family bakery in Novi Sad

**Request**: "Review this for `Тёплый хлеб`, a family bakery in Novi Sad, Russian-language site, orders go through Viber, customers are Russian-speaking newcomers on phones: `body{background:#FBF3E4;color:#B8A58C;font:14px/1.25 Arial} h1{font-size:16px;color:#C98B4A} .order{background:#6FA86B;color:#fff;padding:5px 9px;font-size:12px} .price{color:#D8C6A8} p{max-width:none}`"

**Default answer**
- "Increase font size for readability, use a stronger button colour, add padding."
- "Consider line-height around 1.5."

Weak: "increase" without a size, no check of the colours, nothing about the shop.

**Strong answer** (markup only, not seen rendered; screenshot needed to confirm)
```
What it is: ordering page for a bakery, job = tap `Заказать в Viber`.
Findings, ranked:
1. Seen: body #B8A58C on #FBF3E4 = 2.16:1 at 14 px; .price #D8C6A8 = 1.51:1, so
   prices in dinars are nearly invisible. Fix: body #3B2A1E (12.39:1), 16 px;
   price #6B5A44 (6.00:1).
2. Seen: button #FFFFFF on #6FA86B = 2.80:1, 12 px label, padding 5 x 9 px gives a
   ~26 px high target. Fix: #FFFFFF on #2F6B3A (6.39:1) or #1F1F1F on #6FA86B
   (5.87:1); padding 14 x 20 px, min-height 48 px, font 16 px; label `Заказать в Viber`.
3. Seen: h1 16 px over 14 px body = 1.14 ratio, one level, and #C98B4A on #FBF3E4 =
   2.61:1. Fix: h1 32 px (2.0 to 16 px) in #7A4A14 (6.75:1).
4. Seen: leading 1.25 on Cyrillic body. Fix: 1.55 (norm 1.4-1.6, Cyrillic +0.05).
5. Seen: p max-width none, an estimated ~170 characters per line at 1280 px (14 px
   Arial, ~7 px per character). Fix: max-width 65ch.
Not checked: Arial vs the real font, mobile breakpoints, photos of the bread.
Avoided: a new palette. The cream and the green stay; only the text and label
colours move.
```

**Why it is stronger**
- Contrast ratios come from `color.py` for the bakery's own cream, green and sand tones, so the family keeps their brand colours.
- Fixes follow the Russian-speaking phone customer: 16 px, leading 1.55 for Cyrillic, a 48 px Viber target, prices readable.
- It says what markup alone cannot show, rather than pretending to have seen the page.

## Tells of a default answer
- "Increase / improve / consider" with no size, ratio or hex.
- "Lacks contrast" without a pair and a ratio.
- A redesign suggested when the cause is two text colours.
- More than seven findings, all of equal weight, no ranking by the reader's job.
- Praise sandwich ("clean and modern, but...") with no measured fact in it.
- "Add whitespace" with no gap value in px.
- No line saying what was not checked, or markup treated as if it were seen.
- Findings that could be pasted onto any other page.
