Use for: how brand-craft, design-craft and motion-craft pass work to each other, and which skills a cross-domain request needs.

This file applies only when more than one of the three plugins is installed, that is, when skills named `brand-craft:…` or `motion-craft:…` or `design-craft:…` beyond your own plugin appear in your available skills. With one plugin installed, ignore it: do your own plugin's work, assume the few facts you need in your own Brief, and do not mention the others.

## Who decides what

| Plugin | Decides | File | Entry skill |
|---|---|---|---|
| brand-craft | who it is for, what it stands for, the name, the messages, the assets people recognise it by | `craft/brand.md` | `brand-craft:brand-project` |
| design-craft | how it looks and reads: direction, composition, grid, type, colour | `craft/design.md` | `design-craft:design-project` |
| motion-craft | how it moves and sounds: idea, boards, shots, timing, edit, sound, motion system | `craft/motion.md` | `motion-craft:motion-project` |

Work flows brand → design → motion. Downstream reads upstream. Upstream changes only through `## Open questions` and the person's yes.

## Typical routes

| Request | brand-craft | design-craft | motion-craft |
|---|---|---|---|
| Personal brand for a social blog | `personal-brand` → `position-brand` → `sticky-message` | `build-moodboard` (the person's saved images) → `find-reference` → `build-palette` → `choose-typeface` → `build-composition` (post, story and cover templates) | `motion-systems` (how the brand moves in short video) → `kinetic-type` (title templates) |
| Identity for a new company | `brand-project`: position, platform, name → `identity-project` → `distinctive-assets` | `find-reference` → `choose-typeface` → `build-palette` → `build-grid` (applications) | `motion-systems` (logo animation, transitions) |
| Landing page | `position-brand`, `sticky-message` if `brand.md` is missing | `design-story` → `build-composition` → `build-grid` → `set-type` → `build-palette` → `review-layout`, `check-usability` | optional: `motion-systems` for interface motion rules |
| Launch or promo video | `sticky-message` for the one thing to say | palette and type from `design.md`, or `build-palette`, `choose-typeface` | `motion-concept` → `design-boards` → `shot-composition` → `animation-timing` → `edit-cut` → `sound-design` → `motion-critique` |
| Pitch deck or talk | `sticky-message`, `brand-story` | `design-story` → `build-grid` → `set-type` → `build-palette` | optional: `kinetic-type` for an opener |
| Social campaign or series | `sticky-message` | `build-composition` (series grid) → `build-palette` | `motion-systems` → `kinetic-type` |
| Rebrand | `audit-brand` → `position-brand` → `brand-guidelines` | `review-layout` of current materials → `find-reference` → the rest | `motion-critique` of current video → `motion-systems` |

Start where the first missing decision is. If `craft/brand.md` already holds the position and assets, start in design; if `craft/design.md` holds type and colour, start in motion.

## What flows back upstream

| Found downstream | Goes to | Typical proposal |
|---|---|---|
| Brand colour fails contrast, or has no dark-theme partner | `brand.md` → Open questions | an accessible variant for text, the original kept for large shapes |
| A visual device that keeps working (a crop, a shape, a pattern) | `brand.md` → Assets | adopt it as a recognisable asset |
| A signature movement or sound | `brand.md` → Assets | the way the logo resolves, a three-note sound |
| A message too long for a title or a button | `brand.md` → Messages | a short form of the line |
| A typeface or colour that breaks on video (thin strokes flicker, gradients band) | `design.md` → Open questions | a heavier weight or a flat colour for screen |
| A story that cannot be told because the promise is vague | `brand.md` → Open questions | sharpen the position before producing more |

## When a neighbour plugin is not installed

Do not stand in for it and do not advertise it. Keep to your own plugin's job; where that job needs a decision the missing plugin would own, write it as an assumed line in your own Brief:
- **No brand-craft:** audience, promise, personality in three words, assets that must stay, what to avoid.
- **No design-craft:** typeface, colours and layout rules as given or assumed.
- **No motion-craft:** nothing; motion is simply out of scope unless the person asks.
