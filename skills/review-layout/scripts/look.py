#!/usr/bin/env python3
"""look.py: look at a layout image with numbers, not by eye. Standard library only.

  look.py info    IMG
  look.py grid    IMG --columns N [--gutter G] [--margin M] [--margin-right M] [--container W]
                      [--top T] [--bottom B] [--rows R --row-gap G] [--baseline S [--every K]]
                      [--page W H] [-o OUT.png]      overlay a column / module / baseline grid
  look.py gray    IMG [-o OUT.png]                   tonal structure: greyscale copy
  look.py squint  IMG [--block 24] [-o OUT.png]      big masses only: mosaic copy
  look.py palette IMG [--n 8]                        dominant colours with area share
  look.py pick    IMG X Y [X Y ...]                  exact colour at pixels
  look.py edges   IMG [--n 12]                       where things line up: x and y alignment lines

Lengths are image pixels. With --page W H (page size in mm) lengths are millimetres.
PNG is read directly; other formats are converted with `sips` (macOS) or ImageMagick if present.
Each command that writes a file prints its path: open that file to see the result.
"""
import argparse, os, shutil, struct, subprocess, sys, tempfile, zlib

MAX_SIDE = 2000  # larger images are reduced first (speed)


# ---------- PNG codec ----------
def _unfilter(raw, w, h, bpp):
    stride = w * bpp
    out = bytearray(h * stride)
    prev = bytearray(stride)
    pos = 0
    for y in range(h):
        ft = raw[pos]
        line = bytearray(raw[pos + 1:pos + 1 + stride])
        pos += 1 + stride
        if ft == 1:
            for i in range(bpp, stride):
                line[i] = (line[i] + line[i - bpp]) & 255
        elif ft == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif ft == 3:
            for i in range(stride):
                a = line[i - bpp] if i >= bpp else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 255
        elif ft == 4:
            for i in range(stride):
                a = line[i - bpp] if i >= bpp else 0
                b = prev[i]
                c = prev[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        elif ft != 0:
            raise ValueError("unknown PNG filter %d" % ft)
        out[y * stride:(y + 1) * stride] = line
        prev = line
    return out


def read_png(path):
    """Return (width, height, rgb bytearray). Transparency is flattened onto white."""
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    pos, idat, plte, trns = 8, [], None, None
    w = h = depth = ctype = interlace = None
    while pos < len(data):
        n, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + n]
        pos += 12 + n
        if kind == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
        elif kind == b"PLTE":
            plte = body
        elif kind == b"tRNS":
            trns = body
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            break
    if interlace:
        raise ValueError("interlaced PNG: re-save without interlacing")
    if depth not in (8, 16):
        raise ValueError("PNG bit depth %s: re-save as 8-bit" % depth)
    chans = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    step = depth // 8
    px = _unfilter(zlib.decompress(b"".join(idat)), w, h, chans * step)
    if step == 2:
        px = px[0::2]  # keep the high byte
    n = w * h
    rgb = bytearray(n * 3)
    if ctype == 2:
        rgb[:] = px
    elif ctype == 0:
        rgb[0::3] = px; rgb[1::3] = px; rgb[2::3] = px
    elif ctype == 3:
        pal = [plte[i:i + 3] for i in range(0, len(plte), 3)]
        tr = [bytes(p[c] for p in pal) + bytes(256 - len(pal)) for c in range(3)]
        for c in range(3):
            rgb[c::3] = bytes(px).translate(tr[c])
    else:  # with alpha: flatten onto white
        if ctype == 4:
            r = g = b = px[0::2]; a = px[1::2]
        else:
            r, g, b, a = px[0::4], px[1::4], px[2::4], px[3::4]
        if a.count(255) == n:
            rgb[0::3] = r; rgb[1::3] = g; rgb[2::3] = b
        else:
            for c, ch in enumerate((r, g, b)):
                rgb[c::3] = bytes((v * al + 255 * (255 - al)) // 255 for v, al in zip(ch, a))
    return w, h, rgb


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


def load(path):
    """Read any image as (w, h, rgb, scale). scale = original pixels per loaded pixel."""
    if not os.path.exists(path):
        sys.exit("No such file: " + path)
    src, tmp = path, None
    is_png = open(path, "rb").read(8) == b"\x89PNG\r\n\x1a\n"
    ow = oh = None
    if is_png:
        ow, oh = struct.unpack(">II", open(path, "rb").read(24)[16:24])
    need_resize = is_png and max(ow, oh) > MAX_SIDE
    if not is_png or need_resize:
        tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False).name
        if shutil.which("sips"):
            cmd = ["sips", "-s", "format", "png"] + (["-Z", str(MAX_SIDE)] if (need_resize or not is_png) else []) + [path, "--out", tmp]
        elif shutil.which("magick") or shutil.which("convert"):
            cmd = [shutil.which("magick") or shutil.which("convert"), path, "-resize", "%dx%d>" % (MAX_SIDE, MAX_SIDE), tmp]
        elif is_png:
            cmd, tmp = None, None  # big PNG, no resizer: read as is (slower)
        else:
            sys.exit("Only PNG can be read directly here. Convert the image to PNG and run again.")
        if cmd:
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0 or not os.path.getsize(tmp):
                sys.exit("Could not convert the image: " + (r.stderr.strip() or r.stdout.strip()))
            if not is_png:
                q = subprocess.run(["sips", "-g", "pixelWidth", path], capture_output=True, text=True).stdout if shutil.which("sips") else ""
                ow = int(q.split()[-1]) if q.split() and q.split()[-1].isdigit() else None
            src = tmp
    try:
        w, h, rgb = read_png(src)
    except Exception as e:
        sys.exit("Cannot read image: %s" % e)
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)
    return w, h, rgb, (ow / w if ow else 1.0)


def shrink(w, h, rgb, max_w):
    """Nearest-neighbour reduction to at most max_w wide. Returns (w, h, rgb, k)."""
    k = max(1, -(-w // max_w))
    if k == 1:
        return w, h, rgb, 1
    nw, nh = (w + k - 1) // k, (h + k - 1) // k
    out = bytearray(nw * nh * 3)
    for j in range(nh):
        row = rgb[j * k * w * 3:(j * k + 1) * w * 3]
        for c in range(3):
            out[j * nw * 3 + c:(j + 1) * nw * 3:3] = row[c::3 * k]
    return nw, nh, out, k


def out_path(args, img, tag):
    if args.out:
        return args.out
    base = os.path.splitext(os.path.basename(img))[0]
    return os.path.join(tempfile.gettempdir(), "%s-%s.png" % (base, tag))


def hexc(r, g, b):
    return "#%02X%02X%02X" % (r, g, b)


# ---------- drawing ----------
def _table(color_v, alpha):
    return bytes(int(v * (1 - alpha) + color_v * alpha + 0.5) for v in range(256))


def tint(rgb, w, h, x0, y0, x1, y1, color, alpha):
    x0, x1 = max(0, int(round(x0))), min(w, int(round(x1)))
    y0, y1 = max(0, int(round(y0))), min(h, int(round(y1)))
    if x1 <= x0 or y1 <= y0:
        return
    tabs = [_table(color[c], alpha) for c in range(3)]
    for y in range(y0, y1):
        a, b = (y * w + x0) * 3, (y * w + x1) * 3
        seg = rgb[a:b]
        for c in range(3):
            seg[c::3] = seg[c::3].translate(tabs[c])
        rgb[a:b] = seg


# ---------- commands ----------
def cmd_info(args):
    w, h, rgb, s = load(args.image)
    print("%s: %d×%d px%s" % (args.image, round(w * s), round(h * s), "" if s == 1 else " (read at %d×%d)" % (w, h)))


def cmd_grid(args):
    w, h, rgb, s = load(args.image)
    if args.page:
        u = w / args.page[0]          # image px per mm
        unit = "mm"
    else:
        u = 1 / s                     # image px per original px
        unit = "px"
    L = lambda v: v * u
    margin_l = L(args.margin)
    margin_r = L(args.margin if args.margin_right is None else args.margin_right)
    left, right = margin_l, w - margin_r
    if args.container:
        cw = L(args.container)
        left = max(margin_l, (w - cw) / 2); right = min(w - margin_r, left + cw)
    top, bottom = L(args.top), h - L(args.bottom)
    n, g = args.columns, L(args.gutter)
    col = (right - left - g * (n - 1)) / n
    if col <= 0:
        sys.exit("Columns do not fit: reduce the gutter, margins or column count.")
    red, blue = (255, 0, 80), (0, 120, 255)
    print("Grid on %d×%d %s image; lengths in %s" % (round(w / u), round(h / u), "page" if args.page else "px", unit))
    print("Content area: x %.1f–%.1f, y %.1f–%.1f; column %.1f, gutter %.1f" % (left / u, right / u, top / u, bottom / u, col / u, g / u))
    xs = []
    for i in range(n):
        x0 = left + i * (col + g)
        xs.append((x0, x0 + col))
        tint(rgb, w, h, x0, top, x0 + col, bottom, red, 0.16)
        tint(rgb, w, h, x0, top, x0 + 1, bottom, red, 0.8)
        tint(rgb, w, h, x0 + col - 1, top, x0 + col, bottom, red, 0.8)
    print("Columns (x from left): " + "; ".join("%.1f–%.1f" % (a / u, b / u) for a, b in xs))
    if args.rows:
        rg = L(args.row_gap)
        rh = (bottom - top - rg * (args.rows - 1)) / args.rows
        ys = []
        for j in range(args.rows):
            y0 = top + j * (rh + rg)
            ys.append((y0, y0 + rh))
            tint(rgb, w, h, left, y0, right, y0 + 1, blue, 0.8)
            tint(rgb, w, h, left, y0 + rh - 1, right, y0 + rh, blue, 0.8)
            if j < args.rows - 1:
                tint(rgb, w, h, left, y0 + rh, right, y0 + rh + rg, (255, 255, 255), 0.35)
        print("Rows (y from top): " + "; ".join("%.1f–%.1f" % (a / u, b / u) for a, b in ys) + "; row height %.1f" % (rh / u))
    if args.baseline:
        stepb = L(args.baseline)
        if stepb < 2:
            print("Baseline step under 2 image px: lines not drawn (use a larger image).")
        else:
            k, y = 0, top
            while y < bottom:
                strong = args.every and k % args.every == 0
                tint(rgb, w, h, left, y, right, y + 1, blue, 0.7 if strong else 0.2)
                y += stepb; k += 1
            print("Baseline lines every %.2f %s from y %.1f (%d lines)" % (args.baseline, unit, top / u, k))
    p = out_path(args, args.image, "grid")
    write_png(p, w, h, rgb)
    print("Overlay written: " + p)


def cmd_gray(args):
    w, h, rgb, s = load(args.image)
    w, h, rgb, _ = shrink(w, h, rgb, 1200)
    out = bytearray(len(rgb))
    ys = bytes((2126 * r + 7152 * g + 722 * b) // 10000 for r, g, b in zip(rgb[0::3], rgb[1::3], rgb[2::3]))
    out[0::3] = ys; out[1::3] = ys; out[2::3] = ys
    hist = [0] * 5
    for v in ys:
        hist[min(4, v * 5 // 256)] += 1
    tot = len(ys) or 1
    print("Tone shares, dark → light (5 bands): " + ", ".join("%d%%" % round(c * 100 / tot) for c in hist))
    print("Bands above 5%%: %d (2–4 clear tone groups read best)" % sum(1 for c in hist if c * 100 / tot > 5))
    p = out_path(args, args.image, "gray")
    write_png(p, w, h, out)
    print("Greyscale written: " + p)


def cmd_squint(args):
    w, h, rgb, s = load(args.image)
    w, h, rgb, _ = shrink(w, h, rgb, 1200)
    bs = max(2, args.block)
    out = bytearray(len(rgb))
    for by in range(0, h, bs):
        for bx in range(0, w, bs):
            x1, y1 = min(w, bx + bs), min(h, by + bs)
            acc = [0, 0, 0]; cnt = 0
            for y in range(by, y1):
                seg = rgb[(y * w + bx) * 3:(y * w + x1) * 3]
                for c in range(3):
                    acc[c] += sum(seg[c::3])
                cnt += x1 - bx
            avg = bytes(a // cnt for a in acc)
            line = avg * (x1 - bx)
            for y in range(by, y1):
                out[(y * w + bx) * 3:(y * w + x1) * 3] = line
    p = out_path(args, args.image, "squint")
    write_png(p, w, h, out)
    print("Mosaic (block %d px) written: %s" % (bs, p))


def cmd_palette(args):
    w, h, rgb, s = load(args.image)
    w, h, rgb, _ = shrink(w, h, rgb, 300)
    buckets = {}
    for r, g, b in zip(rgb[0::3], rgb[1::3], rgb[2::3]):
        key = (r >> 4, g >> 4, b >> 4)
        e = buckets.get(key)
        if e is None:
            buckets[key] = [1, r, g, b]
        else:
            e[0] += 1; e[1] += r; e[2] += g; e[3] += b
    tot = w * h
    items = sorted(buckets.values(), key=lambda e: -e[0])
    merged = []
    for cnt, r, g, b in items:
        c = (r // cnt, g // cnt, b // cnt)
        for m in merged:
            if sum(abs(c[i] - m[1][i]) for i in range(3)) < 36:
                m[0] += cnt
                break
        else:
            merged.append([cnt, c])
    merged.sort(key=lambda m: -m[0])
    print("Dominant colours by area (%d shown, %d distinct):" % (min(args.n, len(merged)), len(merged)))
    for cnt, c in merged[:args.n]:
        lum = (2126 * c[0] + 7152 * c[1] + 722 * c[2]) // 10000
        print("  %s  %5.1f%%  lightness %3d/255" % (hexc(*c), cnt * 100 / tot, lum))


def cmd_pick(args):
    w, h, rgb, s = load(args.image)
    pts = args.points
    if len(pts) % 2:
        sys.exit("Give pixel coordinates as pairs: X Y X Y ...")
    for i in range(0, len(pts), 2):
        x, y = int(pts[i] / s), int(pts[i + 1] / s)
        if not (0 <= x < w and 0 <= y < h):
            print("(%d, %d): outside the image" % (pts[i], pts[i + 1])); continue
        o = (y * w + x) * 3
        print("(%d, %d): %s" % (pts[i], pts[i + 1], hexc(rgb[o], rgb[o + 1], rgb[o + 2])))


def _lines(counts, length, n, k, scale):
    thr = max(6, length * 0.04)
    peaks, i = [], 0
    while i < len(counts):
        if counts[i] >= thr:
            j, best = i, i
            while j < len(counts) and counts[j] >= thr * 0.5:
                if counts[j] > counts[best]:
                    best = j
                j += 1
            peaks.append((counts[best], best))
            i = j
        else:
            i += 1
    peaks.sort(reverse=True)
    return sorted((round(p * k * scale), c * 100 // length) for c, p in peaks[:n])


def cmd_edges(args):
    w, h, rgb, s = load(args.image)
    w, h, rgb, k = shrink(w, h, rgb, 700)
    g = [(2126 * r + 7152 * gg + 722 * b) // 10000 for r, gg, b in zip(rgb[0::3], rgb[1::3], rgb[2::3])]
    T = 28
    colc = [0] * w; rowc = [0] * h
    for y in range(h):
        base = y * w
        for x in range(1, w):
            if abs(g[base + x] - g[base + x - 1]) > T:
                colc[x] += 1
    for y in range(1, h):
        base, prev = y * w, (y - 1) * w
        c = 0
        for x in range(w):
            if abs(g[base + x] - g[prev + x]) > T:
                c += 1
        rowc[y] = c
    xs = _lines(colc, h, args.n, k, s); ys = _lines(rowc, w, args.n, k, s)
    print("Vertical alignment lines, x px (share of height with an edge there):")
    print("  " + (", ".join("%d (%d%%)" % t for t in xs) or "none found"))
    print("Horizontal lines, y px (share of width):")
    print("  " + (", ".join("%d (%d%%)" % t for t in ys) or "none found"))
    near = [(a[0], b[0]) for a, b in zip(xs, xs[1:]) if 0 < b[0] - a[0] <= max(8, round(6 * k * s))]
    if near:
        print("Near-misses (lines a few px apart, likely misalignment): " + ", ".join("%d/%d" % p for p in near))
    gaps = sorted(set(b[0] - a[0] for a, b in zip(ys, ys[1:])))
    if gaps:
        print("Vertical gaps between horizontal lines, px: " + ", ".join(str(v) for v in gaps[:14]))
    print("Positions are approximate (±%d px). Photos add noise: trust lines that match block edges." % max(1, round(k * s)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("info"); p.add_argument("image"); p.set_defaults(fn=cmd_info)
    p = sub.add_parser("grid"); p.add_argument("image")
    p.add_argument("--columns", type=int, required=True)
    p.add_argument("--gutter", type=float, default=0)
    p.add_argument("--margin", type=float, default=0, help="left margin (and right, unless --margin-right)")
    p.add_argument("--margin-right", type=float)
    p.add_argument("--container", type=float, help="max content width, centred")
    p.add_argument("--top", type=float, default=0); p.add_argument("--bottom", type=float, default=0)
    p.add_argument("--rows", type=int); p.add_argument("--row-gap", type=float, default=0)
    p.add_argument("--baseline", type=float, help="baseline step"); p.add_argument("--every", type=int, default=4, help="every K-th baseline line is drawn strong")
    p.add_argument("--page", type=float, nargs=2, metavar=("W", "H"), help="page size in mm: lengths are then mm")
    p.add_argument("-o", "--out"); p.set_defaults(fn=cmd_grid)
    p = sub.add_parser("gray"); p.add_argument("image"); p.add_argument("-o", "--out"); p.set_defaults(fn=cmd_gray)
    p = sub.add_parser("squint"); p.add_argument("image"); p.add_argument("--block", type=int, default=24); p.add_argument("-o", "--out"); p.set_defaults(fn=cmd_squint)
    p = sub.add_parser("palette"); p.add_argument("image"); p.add_argument("--n", type=int, default=8); p.set_defaults(fn=cmd_palette)
    p = sub.add_parser("pick"); p.add_argument("image"); p.add_argument("points", type=float, nargs="+"); p.set_defaults(fn=cmd_pick)
    p = sub.add_parser("edges"); p.add_argument("image"); p.add_argument("--n", type=int, default=12); p.set_defaults(fn=cmd_edges)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
