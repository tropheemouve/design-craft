#!/usr/bin/env python3
"""Type scale calculator: sizes, snapped line heights, measure, CSS, fluid clamp(), print leadings.

Screen (px in, rem out):
  typescale.py --base 16 --ratio major-third --down 2 --up 5
  typescale.py --base 17 --ratio 1.25 --script cyrillic --fluid 360 1440 --min-base 16 --min-ratio 1.2
Print (pt):
  typescale.py --print --base 10 --leading 13 --ratio perfect-fourth --width 105
"""
import argparse
import math
import sys
from fractions import Fraction

RATIOS = {
    "minor-second": 1.067, "major-second": 1.125, "minor-third": 1.2,
    "major-third": 1.25, "perfect-fourth": 1.333, "augmented-fourth": 1.414,
    "perfect-fifth": 1.5, "golden": 1.618,
}
ROLES = {-2: "caption, legal", -1: "small, meta", 0: "body", 1: "lead, h4", 2: "h3", 3: "h2",
         4: "h1", 5: "display", 6: "display XL", 7: "display XXL"}
# average glyph width in em for running text incl. spaces, and width of the CSS 'ch' unit in em
AVG_EM = {"latin": 0.50, "cyrillic": 0.54}
CH_EM = 0.55
CHARS = {"latin": 66, "cyrillic": 60}


def die(msg):
    sys.stderr.write("error: " + msg + "\n")
    sys.exit(2)


def parse_ratio(text):
    key = text.strip().lower().replace("_", "-").replace(" ", "-")
    if key in RATIOS:
        return RATIOS[key]
    try:
        r = float(key)
    except ValueError:
        die("unknown ratio '%s'; use a number from 1.05 to 2 or one of: %s" % (text, ", ".join(RATIOS)))
    if not 1.05 <= r <= 2.0:
        die("ratio %s is outside 1.05 to 2" % text)
    return r


def snap(value, unit):
    return max(unit, int(round(value / unit)) * unit)


def lh_ratio(size, base, body_ratio):
    """Line-height ratio: body ratio at or below base, 0.2 tighter per doubling, floor 1.1."""
    if size <= base:
        return body_ratio
    return max(1.1, body_ratio - 0.2 * math.log2(size / base))


def tracking(size, base):
    """letter-spacing in em: 0 up to 1.5x base, down to -0.02em at 4x base; +0.02em for small text."""
    if size < base * 0.8:
        return 0.02
    t = (size / base - 1.5) / 2.5
    return -0.02 * min(1.0, max(0.0, t))


def f(x, n=3):
    s = ("%." + str(n) + "f") % x
    return s.rstrip("0").rstrip(".") if "." in s else s


def screen_rows(base, ratio, down, up, unit, body_ratio):
    rows = []
    for n in range(-down, up + 1):
        size = base * ratio ** n
        r = lh_ratio(size, base, body_ratio)
        lh = snap(size * r, unit)
        if lh < size * 1.1:
            lh = int(math.ceil(size * 1.1 / unit)) * unit
        rows.append({"n": n, "px": size, "lh": lh, "lhr": lh / size, "ls": tracking(size, base)})
    return rows


def measure(base, script, chars):
    chars = chars or CHARS[script]
    em = chars * AVG_EM[script]
    return chars, em, em / CH_EM


def clamp_expr(lo, hi, vmin, vmax):
    """clamp() between lo px at vmin and hi px at vmax; rem in output, root 16 px."""
    if abs(hi - lo) < 0.05:
        return "%srem" % f(lo / 16), lo, hi
    slope = (hi - lo) / (vmax - vmin)
    inter = lo - slope * vmin
    sign = "+" if inter >= 0 else "-"
    mid = "calc(%svw %s %srem)" % (f(slope * 100, 4), sign, f(abs(inter) / 16, 4))
    return "clamp(%srem, %s, %srem)" % (f(min(lo, hi) / 16), mid, f(max(lo, hi) / 16)), lo, hi


def do_screen(a):
    ratio = parse_ratio(a.ratio)
    body_ratio = a.body_lh if a.body_lh else (1.55 if a.script == "cyrillic" else 1.5)
    rows = screen_rows(a.base, ratio, a.down, a.up, a.unit, body_ratio)
    chars, em, ch = measure(a.base, a.script, a.chars)
    out = []
    warn = []
    if a.base < 16:
        warn.append("body %s px is under 16 px; on phones keep body at 16 px or more" % f(a.base))
    for r in rows:
        if r["px"] < 12:
            warn.append("step %d is %s px; under 12 px is not legible on a phone, drop that step or raise the base" % (r["n"], f(r["px"], 1)))
    b0 = [r for r in rows if r["n"] == 0][0]
    if abs(b0["lhr"] - body_ratio) > 0.08:
        warn.append("body line height snapped from %s to %s (%d px); try base 16 or 18, or --unit 2" % (f(body_ratio, 2), f(b0["lhr"], 2), b0["lh"]))
    fl = None
    if a.fluid:
        vmin, vmax = a.fluid
        if vmin <= 0 or vmax <= vmin:
            die("--fluid needs two viewport widths, the second larger than the first")
        mb = a.min_base if a.min_base else min(a.base, 16.0)
        mr = parse_ratio(a.min_ratio) if a.min_ratio else (min(ratio, 1.2))
        lo_rows = screen_rows(mb, mr, a.down, a.up, a.unit, body_ratio)
        fl = []
        for lo, hi in zip(lo_rows, rows):
            expr, l, h = clamp_expr(lo["px"], hi["px"], vmin, vmax)
            fl.append(expr)
            if h / l > 2.5 and h > l:
                warn.append("step %d grows %.1fx between viewports; keep max/min under 2.5 so 200%% zoom still works" % (hi["n"], h / l))
    out.append("Type scale: base %s px, ratio %s, unit %d px, script %s" % (f(a.base), f(ratio), a.unit, a.script))
    out.append("Measure: %d characters = %s em = %s ch (assumes %s em per character, 1ch = %s em). Set max-width on text blocks, not on the page." % (chars, f(em, 1), f(ch, 0), f(AVG_EM[a.script]), f(CH_EM)))
    out.append("")
    hdr = "%5s  %8s  %8s  %7s  %8s  %-14s" % ("step", "px", "rem", "lh px", "lh", "use")
    if fl:
        hdr += "  clamp()"
    out.append(hdr)
    for i, r in enumerate(rows):
        line = "%5d  %8s  %8s  %7d  %8s  %-14s" % (r["n"], f(r["px"], 2), f(r["px"] / 16), r["lh"], f(r["lhr"], 2), ROLES.get(r["n"], ""))
        if fl:
            line += "  " + fl[i]
        out.append(line)
    if a.format in ("css", "both"):
        out.append("")
        out.append(":root {")
        out.append("  /* root font-size stays 100%; never set html { font-size: Npx } */")
        for i, r in enumerate(rows):
            val = fl[i] if fl else "%srem" % f(r["px"] / 16)
            out.append("  --step-%d: %s;" % (r["n"], val))
        for r in rows:
            out.append("  --lh-%d: %s;" % (r["n"], f(r["lhr"], 3)))
        for r in rows:
            if abs(r["ls"]) > 0.0005:
                out.append("  --ls-%d: %sem;" % (r["n"], f(r["ls"], 3)))
        out.append("  --measure: %sch;" % f(ch, 0))
        out.append("}")
        out.append("body { font-size: var(--step-0); line-height: var(--lh-0); }")
        out.append(".prose { max-width: var(--measure); }")
        out.append("h1, h2, h3 { text-wrap: balance; }  p { text-wrap: pretty; }")
        out.append("html { hyphens: auto; }  /* needs lang on <html>, e.g. lang=\"%s\" */" % ("ru" if a.script == "cyrillic" else "en"))
        out.append("table, .price { font-variant-numeric: tabular-nums; }")
        if a.dark:
            b = rows[[r["n"] for r in rows].index(0)]
            dl = snap(a.base * (body_ratio + 0.05), a.unit)
            out.append("")
            out.append("@media (prefers-color-scheme: dark) {")
            if dl > b["lh"]:
                out.append("  :root { --lh-0: %s; }  /* body line height %d px instead of %d px */" % (f(dl / a.base, 3), dl, b["lh"]))
            out.append("  body { font-weight: 380; letter-spacing: 0.01em; }  /* variable font; static font: keep 400, never 300 or lighter */")
            out.append("}")
    if warn:
        out.append("")
        for w in warn:
            out.append("WARNING: " + w)
    print("\n".join(out))


def do_print(a):
    ratio = parse_ratio(a.ratio)
    size0 = a.base
    L = Fraction(str(a.leading if a.leading else round(size0 * 1.2 * 2) / 2)).limit_denominator(4)
    if L < size0:
        die("body leading %s pt is smaller than the body size %s pt" % (f(float(L)), f(size0)))
    half = L / 2
    chars, em, ch = measure(size0, a.script, a.chars)
    out = ["Print scale: body %s/%s pt, ratio %s, script %s" % (f(size0), f(float(L)), f(ratio), a.script),
           "Leadings are multiples of half the body leading (%s pt), so every block realigns with the body lines." % f(float(half)),
           "Measure: %d characters = %s pt = %s mm at body size." % (chars, f(em * size0, 0), f(em * size0 * 0.352778, 0)),
           ""]
    if a.width:
        out.append("Column width %s mm gives about %d characters at body size." % (f(a.width), round(a.width / 0.352778 / size0 / AVG_EM[a.script])))
        if a.width / 0.352778 / size0 / AVG_EM[a.script] > 75:
            out.append("WARNING: more than 75 characters per line; add columns or raise the size")
        if a.width / 0.352778 / size0 / AVG_EM[a.script] < 35:
            out.append("WARNING: under 35 characters per line; justified text will gap, set flush left")
        out.append("")
    out.append("%5s  %7s  %9s  %-9s  %-16s  %s" % ("step", "size pt", "leading", "lines", "realigns every", "use"))
    for n in range(-a.down, a.up + 1):
        s = round(size0 * ratio ** n * 2) / 2
        minr = 1.15 if s < size0 * 0.9 else 1.2 if s <= size0 * 1.3 else (1.12 if s <= size0 * 2.5 else 1.0)
        k = max(1, math.ceil(Fraction(s * minr).limit_denominator(100) / half))
        lead = half * k
        lcm = Fraction(math.lcm(int(lead * 4), int(L * 4)), 4)
        out.append("%5d  %7s  %9s  %-9s  %-16s  %s" % (n, f(s, 1), f(float(lead), 1), "%s x body/2" % k, f(float(lcm), 1) + " pt", ROLES.get(n, "")))
    out.append("")
    out.append("Spacing between blocks: whole body leadings (%s pt) or half (%s pt). Tracking: capitals and small caps +5 to +10 percent; display above 3x body -1 to -2 percent." % (f(float(L)), f(float(half))))
    print("\n".join(out))


def main():
    p = argparse.ArgumentParser(description="Type scale calculator: sizes, line heights snapped to a unit, measure, CSS, fluid clamp(), print leadings.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("--base", type=float, default=None, help="body size: px on screen (default 16), pt with --print (default 10)")
    p.add_argument("--ratio", default="major-third", help="number 1.05-2 or name: " + ", ".join(RATIOS))
    p.add_argument("--down", type=int, default=2, help="steps below body (default 2)")
    p.add_argument("--up", type=int, default=5, help="steps above body (default 5)")
    p.add_argument("--unit", type=int, default=4, help="line heights snap to multiples of this, px (default 4)")
    p.add_argument("--body-lh", type=float, help="body line-height ratio (default 1.5; 1.55 for cyrillic)")
    p.add_argument("--script", choices=["latin", "cyrillic"], default="latin")
    p.add_argument("--chars", type=int, help="target characters per line (default 66 latin, 60 cyrillic)")
    p.add_argument("--fluid", nargs=2, type=float, metavar=("MIN_VW", "MAX_VW"), help="clamp() values between two viewport widths in px")
    p.add_argument("--min-base", type=float, help="fluid: body px at the small viewport (default min(base, 16))")
    p.add_argument("--min-ratio", help="fluid: ratio at the small viewport (default 1.2 or the ratio if smaller)")
    p.add_argument("--dark", action="store_true", help="add a prefers-color-scheme: dark override block")
    p.add_argument("--format", choices=["table", "css", "both"], default="both")
    p.add_argument("--print", dest="print_mode", action="store_true", help="print mode in pt")
    p.add_argument("--leading", type=float, help="print: body leading in pt (default 1.2 x size)")
    p.add_argument("--width", type=float, help="print: column width in mm, to count characters per line")
    a = p.parse_args()
    if a.base is None:
        a.base = 10.0 if a.print_mode else 16.0
    if a.base <= 0 or a.down < 0 or a.up < 0 or a.down > 6 or a.up > 8:
        die("base must be positive, steps down 0 to 6, steps up 0 to 8")
    if a.unit < 1:
        die("unit must be at least 1")
    if a.print_mode:
        do_print(a)
    else:
        do_screen(a)


if __name__ == "__main__":
    main()
