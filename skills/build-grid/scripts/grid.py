#!/usr/bin/env python3
"""Grid calculator. Standard library only.

  grid.py --columns C --rows R --size S --leading L [...]   print: modular grid in mm; module
                                                            height = a whole number of text lines
  grid.py screen --width W --columns C [--gutter G] [--margin M] [--container MAX]
                 [--base 8] [--font PX --text-span N]      screen: column widths in px and CSS
"""
import argparse, sys

MM_PER_PT = {"dtp": 25.4 / 72, "didot": 0.376}


def solve(page, margins, columns, rows, size, leading, gutter, empty, unit):
    k = MM_PER_PT[unit]
    pw, ph = page
    top, bottom, inner, outer = margins
    width = (pw - inner - outer) / k
    avail = (ph - top - bottom) / k
    d = leading - size
    fit = int((avail + d + 0.5) / leading)            # 0.5 pt tolerance for margins rounded to mm
    per = (fit - (rows - 1) * empty) // rows          # whole lines in one module
    if per < 1:
        raise ValueError(f"{rows} rows do not fit: only {fit} lines in total")
    lines = rows * per + (rows - 1) * empty
    height = lines * leading - d
    col = (width - (columns - 1) * gutter) / columns
    if col <= 0:
        raise ValueError("columns do not fit: reduce their number or the gutter")
    return dict(k=k, width=width, height=height, fit=fit, lines=lines, per=per,
                module_h=per * leading - d, gap_v=empty * leading + d, col=col,
                spare=avail - height)


def screen(argv):
    a = argparse.ArgumentParser(prog="grid.py screen", description="Screen column grid: widths in px and a CSS rule.")
    a.add_argument("--width", type=float, required=True, help="viewport width, px")
    a.add_argument("--columns", type=int, required=True)
    a.add_argument("--gutter", type=float, default=24)
    a.add_argument("--margin", type=float, default=24, help="side padding, px")
    a.add_argument("--container", type=float, help="max content width, px (centred)")
    a.add_argument("--base", type=float, default=8, help="spacing unit, px (default 8): gutter and margin should be multiples of half of it")
    a.add_argument("--font", type=float, help="body font size, px (with --text-span: line length estimate)")
    a.add_argument("--text-span", type=int, help="columns the body text occupies")
    o = a.parse_args(argv)
    content = o.width - 2 * o.margin
    if o.container:
        content = min(content, o.container)
    col = (content - o.gutter * (o.columns - 1)) / o.columns
    if col <= 0:
        sys.exit("Error: columns do not fit; reduce gutter, margin or column count.")
    side = (o.width - content) / 2
    print(f"Viewport {o.width:g} px; content {content:g} px; side space {side:g} px")
    print(f"{o.columns} columns of {col:.1f} px; gutter {o.gutter:g} px")
    print("Span widths, px: " + "; ".join(f"{n} → {n * col + (n - 1) * o.gutter:.0f}" for n in range(1, o.columns + 1)))
    print("Column x-ranges, px: " + "; ".join(f"{side + i * (col + o.gutter):.0f}–{side + i * (col + o.gutter) + col:.0f}" for i in range(o.columns)))
    half = o.base / 2
    for name, v in (("gutter", o.gutter), ("margin", o.margin)):
        if abs(v / half - round(v / half)) > 1e-6:
            print(f"Warning: {name} {v:g} px is off the {o.base:g} px spacing scale (not a multiple of {half:g}).")
    if o.font and o.text_span:
        wtext = o.text_span * col + (o.text_span - 1) * o.gutter
        chars = wtext / (o.font * 0.5)
        note = "ok" if 45 <= chars <= 75 else ("too long: narrow the span or raise the size" if chars > 75 else "short: fine for captions and cards, tight for long reading")
        print(f"Text in {o.text_span} col.: {wtext:.0f} px ≈ {chars:.0f} characters per line at {o.font:g} px ({note}; estimate for Latin, Cyrillic runs about 10% fewer)")
    pad = f"{o.margin:g}px"
    mx = f" max-width: {o.container + 2 * o.margin:g}px; margin-inline: auto;" if o.container else ""
    print("CSS:")
    print(f"  .grid {{ display: grid; grid-template-columns: repeat({o.columns}, minmax(0, 1fr)); column-gap: {o.gutter:g}px; padding-inline: {pad};{mx} }}")



def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "screen":
        return screen(argv[1:])
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--page", nargs=2, type=float, default=[210, 297], metavar=("W", "H"), help="page size, mm")
    a.add_argument("--margins", nargs=4, type=float, metavar=("TOP", "BOTTOM", "INNER", "OUTER"), help="margins, mm")
    a.add_argument("--margin-unit", type=float, default=8.0, help="mm; margins 1.5:3:2:1 if --margins is not given")
    a.add_argument("--columns", type=int, required=True)
    a.add_argument("--rows", type=int, required=True)
    a.add_argument("--size", type=float, required=True, help="type size, pt")
    a.add_argument("--leading", type=float, required=True, help="leading, pt")
    a.add_argument("--gutter", type=float, help="gutter, pt (defaults to the leading)")
    a.add_argument("--empty-lines", type=int, default=1, help="empty lines between rows of modules")
    a.add_argument("--unit", choices=MM_PER_PT, default="dtp")
    a.add_argument("--text-span", type=int, default=1, help="how many grid columns the body text column occupies")
    o = a.parse_args(argv)
    if min(o.columns, o.rows, o.size) <= 0 or o.leading < o.size or o.empty_lines < 0:
        a.error("columns, rows, type size must be > 0; leading not less than type size; empty lines not less than 0")
    if not 1 <= o.text_span <= o.columns:
        a.error("--text-span must be from 1 to the number of columns")
    u = o.margin_unit
    margins = o.margins or [1.5 * u, 3 * u, 2 * u, u]
    gutter = o.leading if o.gutter is None else o.gutter
    try:
        r = solve(o.page, margins, o.columns, o.rows, o.size, o.leading, gutter, o.empty_lines, o.unit)
    except ValueError as e:
        sys.exit(f"Error: {e}")
    k = r["k"]
    mm = lambda pt: f"{pt:.1f} pt ({pt * k:.1f} mm)"
    top, bottom, inner, outer = margins
    print(f"Page {o.page[0]:g}×{o.page[1]:g} mm; point: {o.unit} ({k:.3f} mm)")
    print(f"Type {o.size:g}/{o.leading:g} pt; grid {o.columns}×{o.rows} = {o.columns * o.rows} modules")
    bottom_real = bottom + r["spare"] * k
    print(f"Margins, mm: top {top:.1f}, bottom {bottom_real:.1f}, inner {inner:.1f}, outer {outer:.1f}"
          f" (the bottom one already includes the remainder of {r['spare'] * k:.1f} mm)")
    print(f"Text area: width {mm(r['width'])}, height {mm(r['height'])}")
    print(f"Column: {mm(r['col'])}; gutter {mm(gutter)}")
    step = (r['per'] + o.empty_lines) * o.leading
    print(f"Lines: {r['fit']} fit between the margins, the grid uses {r['lines']}")
    print(f"Module: {r['per']} text lines + {o.empty_lines} empty = a row step of {step:g} pt ({step * k:.1f} mm, {r['per'] + o.empty_lines} lines)")
    print(f"Picture height in one module: {mm(r['module_h'])}: the {r['per']} lines less the {o.leading - o.size:g} pt of space under the last line, so a picture ends on a baseline")
    print(f"Gap between pictures of neighbouring rows: {mm(r['gap_v'])}")

    col, mod, gap = r["col"], r["module_h"], r["gap_v"]
    print("Width of merged columns, mm: " + "; ".join(
        f"{n} → {(n * col + (n - 1) * gutter) * k:.1f}" for n in range(1, o.columns + 1)))
    print("Picture height by rows merged, mm: " + "; ".join(
        f"{n} → {(n * mod + (n - 1) * gap) * k:.1f}" for n in range(1, o.rows + 1)))
    for name, left in (("right page", inner), ("left page", outer)):
        print(f"Columns from the left edge, mm, {name}: " + "; ".join(
            f"{left + i * (col + gutter) * k:.1f}–{left + (i * (col + gutter) + col) * k:.1f}" for i in range(o.columns)))
    print("Rows from the top edge, mm: " + "; ".join(
        f"{top + i * (mod + gap) * k:.1f}–{top + (i * (mod + gap) + mod) * k:.1f}" for i in range(o.rows)))

    span = o.text_span * col + (o.text_span - 1) * gutter
    chars = span / (o.size * 0.5)
    print(f"Text in {o.text_span} grid col.: width {mm(span)}, about {chars:.0f} characters per line"
          " (rough estimate for Latin script, check by setting text)")
    if chars < 45:
        print("! Body text line is short: increase --text-span or reduce the number of columns")
    if chars > 75:
        print("! Body text line is long: reduce --text-span, add a column or increase the type size")
    if r["per"] < 3:
        print("! Fewer than 3 lines in a module: reduce the number of rows")
    if min(top, bottom_real, outer) < 10:
        print("! A margin is under 10 mm: allow for the trim tolerance (up to 5 mm)")
    if r["spare"] * k < -0.3:
        print("! Height exceeds the available space")


if __name__ == "__main__":
    main()
