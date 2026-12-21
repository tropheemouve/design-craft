Use for: reading and writing the shared project folder `craft/`.

## Files

| File | Owner | Sections, in this order |
|---|---|---|
| `craft/brand.md` | brand-craft | Brief, Audit, Position, Platform, Story, Name, Architecture, Messages, Assets, Identity, Applications, Guidelines, Growth, Open questions |
| `craft/design.md` | design-craft | Brief, Research, Direction, Story, Composition, Grid, Type, Color, Review, Open questions |
| `craft/motion.md` | motion-craft | Brief, Concept, Visual structure, Boards, Shots, Type in motion, System, Timing, Edit, Sound, Review, Open questions |

The folder sits at the root of the person's project. Each section is a `## Heading` exactly as named above; a file holds only the sections that have content.

Each plugin creates and edits only its own file. The other two files exist only if their plugins made them: read them when they are there, never create them, and never treat their absence as a problem.

## Rules

1. **Read first.** Read your own file and, if they exist, the files upstream of you: design reads brand; motion reads brand and design. What is there is decided: use it, do not ask for it again.
2. **Write when it is a project.** Update your section when the file exists, when a project skill started the job, or when the person asks to save. For a one-off question do not create files: answer and offer to save.
3. **Decisions, not essays.** A section holds values, tables and short rules. Replace the section rather than appending; put the date on its first line: `Updated 2026-03-14 by build-grid`.
4. **Never overrule upstream silently.** If your work conflicts with an upstream decision or exposes a gap, say so in the answer and, when the upstream file exists, add a line to its `## Open questions`:
   `- [build-palette, 2026-03-14] Brand blue #2D5BFF on white gives 4.1:1, under 4.5:1 for text. Proposed: #2450E6 for text, keep the original for large shapes.`
   Change the upstream section only after the person agrees.
5. **Feed back.** When your work produces something upstream should own (a device that recurs, a colour pair that tests well, a movement that becomes a signature), propose it the same way.
6. **No file access.** End the answer with the section as a fenced block titled with its path, ready to paste.

## Skeleton of a section

```markdown
## Grid
Updated 2026-03-14 by build-grid
- Desktop 1440: 12 columns, gutter 24, margin 80, container 1200
- Tablet 768: 8 columns, gutter 24, margin 32
- Phone 390: 4 columns, gutter 16, margin 20
- Spacing unit 8; body text spans 7 of 12
- Breaks the grid: hero image, full bleed
Assumption: no existing design system
```

## Open questions format

```markdown
## Open questions
- [skill, date] what is unclear or in conflict; proposed: the change
- [x] [skill, date] resolved question; decision: what was decided
```
