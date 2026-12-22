# design-craft

![A red kite with one white panel lies on white paper. Headline: How it looks.](assets/readme/hero.webp)

A design studio's working habits for Claude: decide, calculate, look at the result, fix it. 14 skills and 9 small scripts for composition, grids, type, colour and review.

```bash
claude plugin marketplace add tropheemouve/design-craft
claude plugin install design-craft@design-craft
```

Then ask in your own words:

- *Make a poster for a kite workshop, 500 × 700 mm.*
- *This page feels messy. What exactly is wrong?* (attach a screenshot)
- *Build a palette around #E72B2C and check every pair.*
- *Calculate a 12-column grid for 1440 px and place these blocks on it.*

## One poster, start to finish

Second Wind is a workshop we invented: it makes kites you can mend, so one panel is always newer than the rest. Here is its poster, one skill at a time.

![Five sheets in a row: composition sketch, grid, type on the grid, colour, and the finished poster that says Flies again.](assets/readme/layers.webp)

**Colour is measured before it is used.** Black on the brand red looks fine. The script says 4.42, and small text needs 4.50, so on this poster small text never sits on red.

![Bar chart of contrast for eight colour pairs, from 17.80 for ink on paper down to 4.02 for red on paper. Ink on red, 4.42, is the only one that fails its limit.](assets/readme/contrast.webp)

**Then the layout is reviewed.** Our first version had three mistakes. The review gives each one a number and a fix.

![Before and after. Before: the s cuts 2.5 mm into the sail, the g runs 6 mm into the caption, the caption stops 1.5 mm from the sail. After: 41, 21 and 67 mm clear.](assets/readme/review.webp)

The decisions are in [design.md](examples/second-wind/design.md), with the input files, so you can run the same checks. The kite itself was modelled in Blender and the poster was set in HTML: the plugin decides and measures, it does not render 3D.

## Does it help?

![13 of 15 tasks pass with the plugin, 4 of 15 without it. Each task is a kite: filled if it passed, outlined if it failed.](assets/readme/tests.webp)

Each task was run once with Claude Sonnet, with and without the plugin, and graded by a second model. The two kites with a white panel failed in that run; we mended the skills, and both passed when run again. The full set has not been repeated on the current version.

## Skills

| Stage | Skill | Use it to |
|---|---|---|
| Whole job | `design-project` | run a multi-stage job from brief to reviewed layout |
| Research | `pick-method` | choose research, ideation and testing methods and a timed plan |
| Direction | `build-moodboard` | read a person's taste from the images they saved: measured colours, patterns, rules |
| Direction | `find-reference` | get three distinct style directions from design history |
| Story | `design-story` | map a journey, storyboard screens, structure a talk, edit copy |
| Poster | `make-poster` | get a finished poster from one line: ten ideas, four drawings, a hard look, a redraw, two or three finalists |
| Composition | `build-composition` | sketch and compare three compositions |
| Grid | `build-grid` | calculate a print or screen grid and test a layout against it |
| Type | `choose-typeface` | shortlist typefaces and check what a font file really supports |
| Type | `set-type` | compute a type scale and set text so it reads |
| Colour | `build-palette` | build a palette with roles, themes and measured contrast |
| Review | `review-layout` | review a layout with numbers and ranked fixes |
| Review | `check-usability` | walk a task and find why people err |
| Sign-off | `argue-design` | explain and defend a decision, handle feedback |

Ask for one thing and you get that skill. Ask for a whole job and `design-project` plans the stages, makes the choices, records why, and shows you what it rejected. Say you want to take part and it stops at the forks.

## Scripts

| Script | In skill | Does |
|---|---|---|
| `look.py` | review-layout | overlays a grid on an image; shows tonal structure, dominant colours, alignment lines and near-misses |
| `grid.py` | build-grid | print grid from type size and leading; screen columns and CSS |
| `color.py` | build-palette | contrast ratios, batch checks, tonal scales, colour chords |
| `typescale.py` | set-type | type scale, line heights, fluid `clamp()` values |
| `fontcheck.py` | choose-typeface | glyph coverage, OpenType features and axes of a font file |
| `sketch.py` | build-composition | draws composition options from a text spec so they can be compared |
| `poster.py` | make-poster | renders drafts in an installed Chrome, puts them on one sheet, finds collisions, swapped fonts and weak contrast, lists fonts that hold your text |
| `shapes.py` | make-poster | draws brush strokes, cut paper, cracks, falling grains and halftone as SVG |
| `moodboard.py` | build-moodboard | recurring colours, tone and temperature of an image collection; numbered contact sheet |

## Three plugins, one project folder

![Three panels: brand-craft, who it is, writes craft/brand.md. design-craft, how it looks, reads it and writes craft/design.md. motion-craft, how it moves, reads both and writes craft/motion.md.](assets/readme/trio.webp)

design-craft works alone. Install [brand-craft](https://github.com/tropheemouve/brand-craft) (who it is for, what it stands for, name, messages) or [motion-craft](https://github.com/tropheemouve/motion-craft) (idea, boards, timing, edit, sound) next to it and they share a `craft/` folder in your project: each reads what the others decided, and writes a question instead of overruling them.

## What it does on your machine

No hooks, no servers, no network calls, no data collection. The scripts read the image and font files you point them at and write PNG files or print numbers. Images that are not PNG are converted with `sips` or ImageMagick if you have one of them. `poster.py` opens your own HTML files in the Chrome, Chromium, Edge or Brave you already have. Everything is plain text and readable Python that uses the standard library only.

It adds about 2,200 tokens to each session, and 1,500 to 2,300 more when a skill is used (measured with `claude plugin details`). `make-poster` works in rounds and reads its own reference files, so it takes longer than the rest: three to six minutes per poster in our runs.

**If something goes wrong.** A skill does not start: name it, for example `/design-craft:design-project`. A script does not run: check that `python3 --version` prints 3.9 or later. Anything else: [open an issue](https://github.com/tropheemouve/design-craft/issues).

## Credits

The procedures here are our own, written for this plugin. They stand on methods the field has refined over a century, and we are glad to name the people whose work shaped them: Johannes Itten (colour contrasts and chords), Josef Müller-Brockmann (grid systems), Jan Tschichold (asymmetric typography), Ellen Lupton (typography and design as storytelling), Don Norman (signifiers, feedback, error-proofing), Martin Tomitsch and colleagues (design methods), John Clifford (design history), Michael Bierut (design practice). Their books are worth reading in full.

## License

MIT. See [LICENSE](LICENSE).
