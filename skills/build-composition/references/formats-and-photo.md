Use for: frame sizes and safe zones for social posts, stories, covers, slides, hero screens and print; thumbnail legibility; composing with a photo.

## Formats and safe zones

Sizes as of late 2026; platforms change UI often, so ask for or check the current overlay when the margin is tight. Percent values go straight into `outline` lines of a sketch spec.

| Format | Frame | Keep text and logo inside | Note |
|---|---|---|---|
| Feed post, portrait | 1080 × 1350 (4:5) | 6 % sides; centre 3:4 band | profile grid crops 4:5 to 3:4: nothing vital in the top and bottom 6 % |
| Feed post, square | 1080 × 1080 | 6 % all sides | carousel: same margins on every slide |
| Story, reel, short video | 1080 × 1920 (9:16) | top 14 %, bottom 20 %, right 12 % clear | bottom and right carry captions and buttons |
| Video thumbnail | 1280 × 720 | bottom-right 20 × 15 % clear | duration label sits there |
| Link preview, OG image | 1200 × 630 | centre 1:1 square for crops | some apps crop to square |
| Podcast or album cover | 3000 × 3000 | 5 % | shown at 60–120 px |
| Ebook cover | 1600 × 2560 (1 : 1.6) | 5 % | shown at about 100 px wide in stores |
| Slide | 1920 × 1080 | 6–8 % margins | one idea per slide; title zone fixed across deck |
| Hero section | 1440 × 800 desktop; 390 × 660 phone visible | text inside the container; image focal point survives both crops | set focal point with object-position; design both crops |
| Print poster | A-series 1 : 1.414 | 3 mm bleed beyond the trim; text ≥ 5–10 mm inside | US: 18 × 24, 24 × 36 in |

Viewing distance sets the size of level 2 on print: cap height about 8 mm per metre of distance for an instant read, 3 mm per metre as the minimum. A street poster read from 5 m: main line ≥ 40 mm caps.

## Thumbnail legibility

Most compositions are first met small: feed, store grid, search results, slide sorter.
1. Render with `--thumb 10` (or the real display size: 10 % of a 1080 post is about a phone grid cell).
2. At that size, level 1 must still be first and recognisable; level 2 may blur, level 3 will vanish.
3. Headline that must read in a thumbnail: ≤ 5 words, bar height ≥ 8 % of the frame height, tone gap of 60+ L to its ground.
4. If the thumbnail shows a uniform grey or two equal masses, strengthen the leading contrast, not the details.

## Composing with a photo

- **Focal point.** Name it (a face, eyes, the product, a hand). Place it on a thirds intersection or a golden point, or dead centre for symmetric, confrontational images.
- **Lead room.** Leave space in front of a gaze or motion direction, at least 1.5 × the space behind. Text goes into that space.
- **Crop.** Tight crop for emotion and scale, wide for context. Do not crop at joints (wrist, knee, neck); crop between them. Cropping the subject at the frame edge makes it bigger than the frame.
- **Horizon** on a third line, never across the middle unless the image is about symmetry.
- **Text over image.** Put text on the calmest, most even zone. Measure: sample 4–6 points under the text with `look.py pick`, then `color.py contrast` the text colour against the darkest and lightest sample. Below 4.5 : 1 for small text or 3 : 1 for large: move the text, darken with a scrim (gradient from 0 to 50–70 % black over the text third), blur the zone, or put text on a solid band.
- **Photo as a mass.** In the sketch draw the photo as its tonal masses (a dark rect for the shadow side, a light ellipse for the face), not as one grey block; the composition is the photo's tones plus the type.
- **Cutouts.** A subject cut out of its background reads as a shape: compose it like one, and let one part overlap the headline to create depth.
- Mobile hero: the phone crop of a landscape photo keeps about the central 30 %; check that the focal point is inside it.
