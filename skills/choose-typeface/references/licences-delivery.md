Use for: checking licences for the medium, getting and testing the font, and keeping web fonts light.

## Licence types

| Type | Typical terms | Check before use |
|---|---|---|
| Open licence (SIL OFL, Apache 2.0, Ubuntu Font) | free for web, app, print, embedding; modification allowed; do not sell the font alone; OFL reserved names apply to modified copies | the licence file shipped with the download; the repository it came from |
| Free for personal use | no commercial use, no client work | treat as not allowed for any project with a client or income |
| Commercial desktop licence | install on N computers; print and static images | web and app embedding are usually a separate licence |
| Commercial web licence | by pageviews or per domain, per year, self-hosted or served by the foundry | pageview tier, domains, subsetting and format conversion allowed or not |
| App or ePub licence | per app or per title | a distinct licence again |
| Subscription or hosted service | fonts load from a service while the plan is active | what happens at cancellation; privacy and speed of the third-party host |
| System fonts | already on the device | licence does not allow redistributing the file; use by name only |

Rules:
- A font file on a drive or in a template is not a licence. Ask for the licence document before using it in client work.
- The embedding flags in `fontcheck.py` (fsType) are a hint, not a licence. Restricted or no-subsetting flags mean ask the foundry before putting the file on a website.
- If the licence is unknown, say so, mark the candidate `licence unconfirmed`, and name the page to read.
- Never present legal conclusions; give the checks and the likely class.

## Getting and testing

1. Download from the source named in the answer (the foundry or the open repository), not from a mirror site.
2. Run `fontcheck.py` on the exact files you will ship.
3. Build a test page with the person's real content: longest word, a price line, a table, the smallest size, italics, bold, and dark and light themes.
4. View on a low-density screen and a phone; check the rendering of small sizes on Windows too if users are there.
5. Throttle the network and watch the swap.

## Web delivery

| Topic | Rule |
|---|---|
| format | WOFF2 only (the compressed web format; all current browsers). Keep the source TTF/OTF for the licence and print |
| hosting | self-host unless the licence or the service requires otherwise: fewer third-party requests, no privacy transfer of visitor addresses |
| number of files | 1 variable file, or at most 2-4 static cuts (regular, italic, bold, bold italic). More than 4 requests usually means too many weights |
| weight | target under 100 KB total of font data for a first view; under 200 KB is acceptable for a rich site |
| subsetting | keep only the scripts and glyphs used: Latin plus Cyrillic as separate files with `unicode-range` so a visitor downloads only what the page needs |
| features | drop unused OpenType features when subsetting; keep `kern`, `tnum`, `lnum` if used |
| loading | `font-display: swap`; preload the main text file; fallback with matched metrics (`pairing-stacks.md`) |
| variable | set the weight range used; do not load a 1000-wide range for two weights |

Subsetting with fonttools, when the licence allows it:
```bash
pyftsubset Font.ttf --unicodes="U+0020-007E,U+00A0-00FF,U+0400-045F,U+2116,U+20BD,U+20BA,U+20AC" \
  --layout-features="kern,liga,tnum,lnum,case" --flavor=woff2 --output-file=font-subset.woff2
```
(`pip install fonttools brotli`; this is the one place outside the standard library. Rerun `fontcheck.py` on the original afterwards: the subset must still cover the text.)

## Print and apps

- Print: desktop licence; embed fonts in the PDF; check for subsetting limits; send outlines only if the licence allows converting to outlines.
- Apps: bundle the file only with an app licence; on iOS/Android prefer system fonts for UI and bundle brand fonts for headings only.
- Presentations: fonts are not embedded reliably; export to PDF, or use a font the audience machine has.
