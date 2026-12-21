#!/usr/bin/env python3
"""Screen-colour helper: contrast, tonal scales and colour chords. Standard library only.
Chords use the painters' 12-part red-yellow-blue circle; its mapping to RGB is an approximation.

  color.py contrast FG BG [FG BG ...]     WCAG 2.x contrast of text/background pairs
  color.py check FILE                     batch: lines "FG BG [text|large|ui] [label]"; exit 1 on failure
  color.py gray HEX [HEX ...]             perceived lightness and grey equivalent of each colour
  color.py scale HEX [BG ...]             tonal scale (OKLCH lightness steps), contrast on given backgrounds
  color.py chord HEX TYPE                 chord on the 12-part red-yellow-blue circle
"""
import colorsys, math, sys

# RGB hue (degrees) for each of the 12 positions of the painters' circle, starting at yellow
# and going yellow -> orange -> red -> violet -> blue -> green.
CIRCLE = [("yellow", 55), ("yellow-orange", 42), ("orange", 30), ("red-orange", 15),
          ("red", 0), ("red-violet", 325), ("violet", 275), ("blue-violet", 255),
          ("blue", 225), ("blue-green", 180), ("green", 125), ("yellow-green", 85)]
CHORDS = {"complement": [0, 6], "triad": [0, 4, 8], "split": [0, 5, 7], "tetrad": [0, 3, 6, 9],
          "rectangle": [0, 2, 6, 8], "hexad": [0, 2, 4, 6, 8, 10], "analogous": [-1, 0, 1]}


def parse(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"not a HEX colour: {h}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02X}" for c in rgb)


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def gam(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def luminance(rgb):
    r, g, b = map(lin, rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def to_oklch(rgb):
    r, g, b = map(lin, rgb)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def from_oklch(L, C, H):
    """Return sRGB, reducing chroma until the colour fits the gamut."""
    while True:
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
        m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
        s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
               -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
               -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
        if all(-1e-4 <= c <= 1 + 1e-4 for c in rgb) or C <= 0:
            return tuple(gam(max(0, min(1, c))) for c in rgb)
        C = max(0, C - 0.002)


def fmt_oklch(rgb):
    L, C, H = to_oklch(rgb)
    return f"oklch({L:.2f} {C:.3f} {H:.0f})"


def cmd_contrast(args):
    if len(args) < 2 or len(args) % 2:
        sys.exit("pairs needed: text_colour background_colour")
    for fg, bg in zip(args[::2], args[1::2]):
        r = contrast(parse(fg), parse(bg))
        shown = math.floor(r * 100) / 100          # never round up across a threshold
        verdict = ("AAA for any text" if r >= 7 else "AA for normal text" if r >= 4.5 else
                   "large text and meaningful interface elements only (AA 3:1)" if r >= 3 else
                   "fails")
        print(f"{to_hex(parse(fg))} on {to_hex(parse(bg))}: {shown:.2f}:1 — {verdict}")


def cmd_check(args):
    if len(args) != 1:
        sys.exit("check FILE")
    need = {"text": 4.5, "large": 3.0, "ui": 3.0}
    failed = total = 0
    try:
        lines = open(args[0], encoding="utf-8").read().splitlines()
    except OSError as e:
        sys.exit(f"Error: {e}")
    for n, line in enumerate(lines, 1):
        parts = line.split(maxsplit=3)
        if not parts or parts[0].startswith("//"):
            continue
        kind = parts[2] if len(parts) > 2 else "text"
        if len(parts) < 2 or kind not in need:
            sys.exit(f"line {n}: expected 'FG BG [text|large|ui] [label]'")
        r = contrast(parse(parts[0]), parse(parts[1]))
        ok = r >= need[kind]
        total += 1
        failed += not ok
        print(f"{'ok ' if ok else 'NO '} {math.floor(r * 100) / 100:6.2f}:1  (need {need[kind]}, {kind})  "
              f"{parts[0]} on {parts[1]}  {parts[3] if len(parts) > 3 else ''}")
    print(f"pairs: {total}, failing: {failed}")
    if failed or not total:
        sys.exit(1)


def cmd_gray(args):
    if not args:
        sys.exit("gray HEX [HEX ...]")
    for h in args:
        c = parse(h)
        L = to_oklch(c)[0]
        print(f"{to_hex(c)}  lightness {L:.2f}  as gray {to_hex(from_oklch(L, 0, 0))}")


def cmd_scale(args):
    base = parse(args[0])
    _, C, H = to_oklch(base)
    print(f"base {to_hex(base)} {fmt_oklch(base)}")
    backs = [parse(a) for a in args[1:]] or [(1, 1, 1), (0, 0, 0)]
    print("step  hex      oklch                   contrast on: " + "  ".join(to_hex(b) for b in backs))
    for step, L in zip((50, 100, 200, 300, 400, 500, 600, 700, 800, 900),
                       (0.97, 0.93, 0.87, 0.79, 0.70, 0.62, 0.53, 0.45, 0.36, 0.27)):
        c = from_oklch(L, C * (0.35 if L > 0.9 else 0.7 if L > 0.8 else 1), H)
        c = parse(to_hex(c))
        values = "  ".join(f"{contrast(c, b):>7.2f}" for b in backs)
        print(f"{step:<5} {to_hex(c)}  {fmt_oklch(c):<23} {values}")


def circle_position(rgb):
    h = colorsys.rgb_to_hsv(*rgb)[0] * 360
    return min(range(12), key=lambda i: min(abs(h - CIRCLE[i][1]), 360 - abs(h - CIRCLE[i][1])))


def cmd_chord(args):
    if len(args) != 2 or args[1] not in CHORDS:
        sys.exit("chord HEX " + "|".join(CHORDS))
    base = parse(args[0])
    L, C, H = to_oklch(base)
    if C < 0.03:
        sys.exit("colour is almost neutral: it has no position on the circle")
    pos = circle_position(base)
    print(f"nearest position on the circle: {CIRCLE[pos][0]} (approximate)")
    for off in CHORDS[args[1]]:
        i = (pos + off) % 12
        if off == 0:
            c = base
        else:
            hue = CIRCLE[i][1]
            pure = colorsys.hsv_to_rgb(hue / 360, 0.85, 0.85)
            c = from_oklch(L, C, to_oklch(pure)[2])
        print(f"  {CIRCLE[i][0]:<18} {to_hex(c)}  {fmt_oklch(parse(to_hex(c)))}")
    print("Lightness is kept from the base, so check contrast for text separately.")


def main(argv):
    cmds = {"contrast": cmd_contrast, "check": cmd_check, "gray": cmd_gray, "scale": cmd_scale, "chord": cmd_chord}
    if len(argv) < 2 or argv[0] not in cmds:
        sys.exit(__doc__)
    try:
        cmds[argv[0]](argv[1:])
    except ValueError as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main(sys.argv[1:])
