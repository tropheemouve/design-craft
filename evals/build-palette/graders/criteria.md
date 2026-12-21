---
type: llm
---

PASS if the answer meets all three conditions:
1. It gives roles with hex values (background, surface, text, muted text, accent, text on accent, error) for a dark theme built deliberately (for example surfaces lighter than the background, no pure black background with pure white text), and says how the fixed #3B2F8F is used.
2. It reports contrast ratios as numbers for several pairs against 4.5:1 and 3:1, and notices that #3B2F8F itself is too dark to work as text or a control on a dark background (or handles it with a lighter step); no pair is called readable without a ratio.
3. It presents the palette as a roles table or CSS variables and names what was not checked or the next step.

FAIL if hex values are missing, if any pair is called readable or accessible without a ratio, or if the dark theme is a plain inversion.
