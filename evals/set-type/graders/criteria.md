---
type: llm
---

PASS if the answer meets all three conditions:
1. It gives ready CSS with concrete values: body about 16–20 px (or rem), line height about 1.4–1.6, a column capped at roughly 45–75 characters, text flush left (or justified only with hyphenation), and a heading scale with clearly distinct steps.
2. The scale comes from a calculation (a script result or shown arithmetic) with a stated ratio, and assumptions such as the typeface are named.
3. It covers Russian text specifics (for example quotes, dashes, non-breaking spaces or hyphenation with the language set) and says what was not tested.

FAIL if it gives generic advice without concrete values, keeps justified text with no hyphenation, or presents sizes with no calculation.
