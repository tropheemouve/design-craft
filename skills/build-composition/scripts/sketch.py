#!/usr/bin/env python3
"""sketch.py: draw composition options from a tiny text spec into one PNG. Standard library only.

  sketch.py SPEC.txt [-o sheet.png] [--px 480] [--thumb 10]
  sketch.py SPEC.txt --only B -o b.png         one option alone, no sheet
  sketch.py - < SPEC.txt                       read the spec from stdin

Spec, one command per line; X Y W H are percent of the frame (0-100), so one spec fits any size:
  size W H                     frame proportion, e.g. 1080 1350 (default 1000 1000)
  bg #HEX                      background of the current option (default #FFFFFF)
  option NAME                  start a new option (A, B, C ...); commands before the first
                               option are copied into every option (shared size, bg, logo)
  rect    X Y W H #HEX         solid block: photo, colour field, panel
  bar     X Y W H #HEX         a headline as one heavy bar (same as rect, reads clearer)
  ellipse X Y W H #HEX         ellipse inside the box
  circle  CX CY D #HEX         circle by centre and diameter (D in percent of frame width)
  tri     X Y W H #HEX [up|down|left|right]   triangle inside the box, apex direction
  lines   X Y W COUNT HEIGHT GAP #HEX         text block as bars; HEIGHT, GAP in percent of
                               frame height; the last line is 60 percent long
  outline X Y W H #HEX         thin frame: safe zone, crop, margin (not part of the design)
  # ...                        comment (a line whose first word starts with #)

Options are drawn side by side on a grey sheet, in spec order. Under each frame its label is
shown as dots: 1 dot = first option (A), 2 dots = second (B), 3 = third (C).
--only NAME writes that option's frame alone, without the grey sheet, so tone numbers are clean.
--thumb P adds a copy of each frame at P percent size under it: does it still read small?
Later commands paint over earlier ones. Open the PNG it writes to see the result.
"""
import argparse, struct, sys, zlib

SHEET = (200, 200, 200)
GAP = 24


def write_png(path, w, h, rgb):
    stride = w * 3
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += rgb[y * stride:(y + 1) * stride]

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)

    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b""))


def fail(msg):
    sys.exit(msg)


def colour(tok, where):
    t = tok.lstrip("#")
    if len(t) == 3:
        t = "".join(c * 2 for c in t)
    try:
        if len(t) != 6:
            raise ValueError
        return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        fail("%s: %r is not a colour; write it like #1A1A1A." % (where, tok))


ARGS = {"rect": 4, "bar": 4, "ellipse": 4, "outline": 4, "circle": 3, "tri": 4, "lines": 6}


def parse(text):
    size = (1000, 1000)
    shared, options, cur = [], [], None
    for n, line in enumerate(text.splitlines(), 1):
        parts = line.split()
        if not parts or parts[0].startswith("#"):
            continue
        where = "line %d" % n
        cmd, args = parts[0].lower(), parts[1:]
        if cmd == "size":
            try:
                size = (float(args[0]), float(args[1]))
                assert size[0] > 0 and size[1] > 0
            except (IndexError, ValueError, AssertionError):
                fail("%s: size needs two positive numbers, e.g. size 1080 1350." % where)
            continue
        if cmd == "option":
            cur = {"name": " ".join(args) or str(len(options) + 1), "items": list(shared)}
            options.append(cur)
            continue
        if cmd == "bg":
            if not args:
                fail("%s: bg needs a colour, e.g. bg #F4F1EA." % where)
            item = ("bg", colour(args[0], where))
        elif cmd in ARGS:
            k = ARGS[cmd]
            if len(args) < k + 1:
                fail("%s: %s needs %d numbers and a colour." % (where, cmd, k))
            try:
                nums = [float(a) for a in args[:k]]
            except ValueError:
                fail("%s: %s expects numbers before the colour." % (where, cmd))
            extra = args[k + 1:]
            if cmd == "tri" and extra and extra[0] not in ("up", "down", "left", "right"):
                fail("%s: tri direction must be up, down, left or right." % where)
            item = (cmd, nums, colour(args[k], where), extra)
        else:
            fail("%s: unknown command %r; see --help for the list." % (where, cmd))
        (cur["items"] if cur else shared).append(item)
    if not options:
        options = [{"name": "1", "items": shared}]
    return size, options


class Canvas:
    def __init__(self, w, h, fill):
        self.w, self.h = w, h
        self.px = bytearray(bytes(fill) * (w * h))

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def box(self, x0, y0, x1, y1, c):
        x0, x1 = max(0, int(round(x0))), min(self.w, int(round(x1)))
        y0, y1 = max(0, int(round(y0))), min(self.h, int(round(y1)))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for y in range(y0, y1):
            i = (y * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def blit(self, other, ox, oy):
        for y in range(other.h):
            if 0 <= oy + y < self.h:
                s = y * other.w * 3
                d = ((oy + y) * self.w + ox) * 3
                self.px[d:d + other.w * 3] = other.px[s:s + other.w * 3]


def render(items, fw, fh):
    cv = Canvas(fw, fh, (255, 255, 255))
    X = lambda v: v * fw / 100.0
    Y = lambda v: v * fh / 100.0
    for it in items:
        kind = it[0]
        if kind == "bg":
            cv.box(0, 0, fw, fh, it[1])
            continue
        _, n, c, extra = it
        if kind in ("rect", "bar"):
            cv.box(X(n[0]), Y(n[1]), X(n[0] + n[2]), Y(n[1] + n[3]), c)
        elif kind == "outline":
            t = max(2, round(min(fw, fh) / 250))
            x0, y0, x1, y1 = X(n[0]), Y(n[1]), X(n[0] + n[2]), Y(n[1] + n[3])
            cv.box(x0, y0, x1, y0 + t, c); cv.box(x0, y1 - t, x1, y1, c)
            cv.box(x0, y0, x0 + t, y1, c); cv.box(x1 - t, y0, x1, y1, c)
        elif kind in ("ellipse", "circle"):
            if kind == "circle":
                cx, cy, rx = X(n[0]), Y(n[1]), X(n[2]) / 2
                ry = rx
            else:
                rx, ry = X(n[2]) / 2, Y(n[3]) / 2
                cx, cy = X(n[0]) + rx, Y(n[1]) + ry
            if rx <= 0 or ry <= 0:
                continue
            for y in range(max(0, int(cy - ry)), min(fh, int(cy + ry) + 1)):
                dy = (y + 0.5 - cy) / ry
                if abs(dy) > 1:
                    continue
                half = rx * (1 - dy * dy) ** 0.5
                cv.box(cx - half, y, cx + half, y + 1, c)
        elif kind == "tri":
            x0, y0, x1, y1 = X(n[0]), Y(n[1]), X(n[0] + n[2]), Y(n[1] + n[3])
            d = extra[0] if extra else "up"
            if d in ("up", "down"):
                for y in range(max(0, int(y0)), min(fh, int(y1) + 1)):
                    f = (y + 0.5 - y0) / max(1e-9, y1 - y0)
                    if not 0 <= f <= 1:
                        continue
                    f = f if d == "up" else 1 - f
                    m, half = (x0 + x1) / 2, (x1 - x0) / 2 * f
                    cv.box(m - half, y, m + half, y + 1, c)
            else:
                for y in range(max(0, int(y0)), min(fh, int(y1) + 1)):
                    f = (y + 0.5 - y0) / max(1e-9, y1 - y0)
                    if not 0 <= f <= 1:
                        continue
                    span = (x1 - x0) * (1 - abs(2 * f - 1))
                    if d == "left":
                        cv.box(x1 - span, y, x1, y + 1, c)
                    else:
                        cv.box(x0, y, x0 + span, y + 1, c)
        elif kind == "lines":
            x, y, w, count, hgt, gap = n
            for i in range(int(count)):
                ww = w * (0.6 if i == int(count) - 1 and count > 1 else 1)
                top = y + i * (hgt + gap)
                cv.box(X(x), Y(top), X(x + ww), Y(top + hgt), c)
    return cv


def shrink(cv, pct):
    w, h = max(1, round(cv.w * pct / 100)), max(1, round(cv.h * pct / 100))
    out = Canvas(w, h, (0, 0, 0))
    for ty in range(h):
        y0, y1 = ty * cv.h // h, max(ty * cv.h // h + 1, (ty + 1) * cv.h // h)
        for tx in range(w):
            x0, x1 = tx * cv.w // w, max(tx * cv.w // w + 1, (tx + 1) * cv.w // w)
            s = [0, 0, 0]
            for y in range(y0, y1):
                i = (y * cv.w + x0) * 3
                seg = cv.px[i:i + (x1 - x0) * 3]
                s[0] += sum(seg[0::3]); s[1] += sum(seg[1::3]); s[2] += sum(seg[2::3])
            k = (y1 - y0) * (x1 - x0)
            out.put(tx, ty, (s[0] // k, s[1] // k, s[2] // k))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", help="spec file, or - for stdin")
    ap.add_argument("-o", "--out", default="sketch.png")
    ap.add_argument("--px", type=int, default=480, help="longer side of each frame in pixels (default 480)")
    ap.add_argument("--thumb", type=float, default=0, help="also show each frame at this percent size, e.g. 10")
    ap.add_argument("--only", help="write just this option's frame, no sheet (for look.py tone numbers)")
    a = ap.parse_args()
    if a.px < 40 or a.px > 4000:
        fail("--px must be between 40 and 4000.")
    if a.thumb and not 1 <= a.thumb <= 50:
        fail("--thumb must be between 1 and 50 percent.")
    try:
        text = sys.stdin.read() if a.spec == "-" else open(a.spec, encoding="utf-8").read()
    except OSError:
        fail("Cannot read the spec file %s." % a.spec)
    (sw, sh), options = parse(text)
    if a.only:
        options = [o for o in options if o["name"] == a.only]
        if not options:
            fail("No option named %s in the spec." % a.only)
    k = a.px / max(sw, sh)
    fw, fh = max(1, round(sw * k)), max(1, round(sh * k))
    frames = [render(o["items"], fw, fh) for o in options]
    if a.only:
        write_png(a.out, fw, fh, frames[0].px)
        print("wrote %s: option %s alone, %dx%d px" % (a.out, a.only, fw, fh))
        return
    thumbs = [shrink(f, a.thumb) for f in frames] if a.thumb else []
    dot = max(6, fw // 40)
    th = (thumbs[0].h + GAP) if thumbs else 0
    W = GAP + len(frames) * (fw + GAP)
    H = GAP + fh + GAP + dot + th + GAP
    sheet = Canvas(W, H, SHEET)
    for i, f in enumerate(frames):
        ox = GAP + i * (fw + GAP)
        sheet.blit(f, ox, GAP)
        for d in range(i + 1):
            sheet.box(ox + d * dot * 2, GAP + fh + GAP // 2, ox + d * dot * 2 + dot, GAP + fh + GAP // 2 + dot, (40, 40, 40))
        if thumbs:
            sheet.blit(thumbs[i], ox, GAP + fh + GAP + dot + GAP // 2)
    write_png(a.out, W, H, sheet.px)
    names = ", ".join("%s (%d dot%s)" % (o["name"], i + 1, "" if i == 0 else "s") for i, o in enumerate(options))
    print("wrote %s: %d option(s) %s, frame %dx%d px%s" % (
        a.out, len(frames), names, fw, fh, (", thumbnails %dx%d px" % (thumbs[0].w, thumbs[0].h)) if thumbs else ""))


if __name__ == "__main__":
    main()
