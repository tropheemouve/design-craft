---
type: llm
---

PASS if the answer meets all three conditions:
1. It gives the width of the 7-column text block as 690 px (column 78 px, gutter 24 px) with the calculation or a script result.
2. It judges the line length with a number (roughly 80 characters at 17 px, above the comfortable 45–75) and proposes a concrete fix, such as a 6-column span, a larger size or a max-width in ch.
3. It answers the question directly and briefly, without turning it into a multi-stage design project or asking for a brief.

FAIL if the width is wrong or not computed, if the line length is judged without a number, or if the answer buries the result in a project plan.
