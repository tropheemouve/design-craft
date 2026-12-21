---
type: llm
---

PASS if the answer meets all three conditions:
1. It finds at least four of the main problems (shouting capitals and exclamation marks, Comic Sans mixed with Arial, 13 px text at line-height 1.0, letterspacing on lowercase, centred long text, grey on yellow, red on yellow, the stretched image) and ranks a short list of findings by their effect on the reader.
2. It gives contrast ratios as numbers for colour pairs from the markup (for example #999999 on #FFD600, about 2:1) and says the markup was read, not seen rendered.
3. Each main finding has a fix written as a value (a size, a line height, a colour).

FAIL if the answer is taste commentary without values, calls a pair readable or unreadable without a ratio, or claims to have seen the page rendered.
