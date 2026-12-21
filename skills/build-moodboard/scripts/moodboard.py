#!/usr/bin/env python3
"""moodboard.py: measure a collection of images a person likes. Standard library only.

  moodboard.py FOLDER_OR_IMAGES... [-o sheet.png] [--cols 6] [--max 60] [--thumb 200]

Reads every image (PNG directly; JPEG, WebP, HEIC and others through `sips` on macOS, ImageMagick,
or Pillow if one of them is present), then prints:
  - per image: size, format, its three main colours, lightness, saturation, temperature
  - for the whole set: the colours that recur and in how many images, the share of light, dark,
    muted, vivid, warm and cool images, contrast level, formats
and writes one PNG: a numbered contact sheet of all images with the recurring colours as a strip
under it. Open that PNG to look at the whole collection at once.

The numbers describe colour and tone only. Composition, type, subject and texture are judged by
looking at the sheet.
"""
import argparse, colorsys, importlib.util, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LOOK = os.path.join(HERE, "..", "..", "review-layout", "scripts", "look.py")
spec = importlib.util.spec_from_file_location("look", LOOK)
look = importlib.util.module_from_spec(spec)
spec.loader.exec_module(look)

EXT = {".png", ".jpg", ".jpeg", ".webp", ".heic", ".gif", ".tif", ".tiff", ".bmp", ".avif"}
DIGITS = {"0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
          "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001001001001",
          "8": "111101111101111", "9": "111101111001111"}


def load_small(path, side=360):
    """Return (w, h, rgb, original_w, original_h) reduced to about `side` px, or raise ValueError."""
    with open(path, "rb") as f:
        head = f.read(32)
    is_png = head[:8] == b"\x89PNG\r\n\x1a\n"
    ow = oh = None
    if is_png:
        import struct
        ow, oh = struct.unpack(">II", head[16:24])
    tmp = None
    try:
        src = path
        if not is_png or max(ow, oh) > side * 2:
            tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False).name
            if shutil.which("sips"):
                r = subprocess.run(["sips", "-s", "format", "png", "-Z", str(side), path, "--out", tmp], capture_output=True, text=True)
                ok = r.returncode == 0 and os.path.getsize(tmp) > 0
                if ok and ow is None:
                    q = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout.split()
                    nums = [int(x) for x in q if x.isdigit()]
                    if len(nums) >= 2:
                        ow, oh = nums[-2], nums[-1]
            elif shutil.which("magick") or shutil.which("convert"):
                exe = shutil.which("magick") or shutil.which("convert")
                r = subprocess.run([exe, path + "[0]", "-resize", "%dx%d>" % (side, side), tmp], capture_output=True, text=True)
                ok = r.returncode == 0 and os.path.getsize(tmp) > 0
            else:
                ok = False
                try:
                    from PIL import Image  # optional
                    im = Image.open(path).convert("RGB")
                    ow, oh = im.size
                    im.thumbnail((side, side))
                    im.save(tmp, "PNG")
                    ok = True
                except Exception:
                    ok = False
            if not ok:
                if is_png:
                    src = path
                else:
                    raise ValueError("needs sips, ImageMagick or Pillow to read this format; or convert it to PNG")
            else:
                src = tmp
        w, h, rgb = look.read_png(src)
        if max(w, h) > side * 2:
            w, h, rgb, _ = look.shrink(w, h, rgb, side)
        return w, h, rgb, ow or w, oh or h
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)


def stats(w, h, rgb):
    """Colour and tone numbers of one small image."""
    sw, sh, small, _ = look.shrink(w, h, rgb, 120)
    n = sw * sh
    buckets = {}
    lum_sum = sat_sum = 0.0
    lums = []
    warm = cool = 0.0
    for r, g, b in zip(small[0::3], small[1::3], small[2::3]):
        key = (r >> 4, g >> 4, b >> 4)
        e = buckets.get(key)
        if e is None:
            buckets[key] = [1, r, g, b]
        else:
            e[0] += 1; e[1] += r; e[2] += g; e[3] += b
        hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
        lum_sum += lum; lums.append(lum)
        chroma = ss * vv
        sat_sum += chroma
        if chroma > 0.12:
            deg = hh * 360
            if deg < 70 or deg >= 300:
                warm += chroma
            elif 150 <= deg < 280:
                cool += chroma
    cols = []
    for cnt, r, g, b in sorted(buckets.values(), key=lambda e: -e[0]):
        c = (r // cnt, g // cnt, b // cnt)
        for m in cols:
            if sum(abs(c[i] - m[1][i]) for i in range(3)) < 40:
                m[0] += cnt
                break
        else:
            cols.append([cnt, c])
    cols.sort(key=lambda m: -m[0])
    lums.sort()
    p5, p95 = lums[int(n * 0.05)], lums[min(n - 1, int(n * 0.95))]
    temp = "neutral"
    if warm + cool > 0.02 * n:
        temp = "warm" if warm > cool * 1.4 else ("cool" if cool > warm * 1.4 else "mixed")
    return {"colors": [(c, cnt / n) for cnt, c in cols[:5]], "light": lum_sum / n, "sat": sat_sum / n,
            "contrast": p95 - p5, "temp": temp}


def cluster(items, thr=46):
    """items: (rgb, weight, image_index). Greedy merge into recurring colours."""
    groups = []
    for c, wgt, idx in sorted(items, key=lambda t: -t[1]):
        for g in groups:
            if sum(abs(c[i] - g["c"][i]) for i in range(3)) < thr:
                tot = g["w"] + wgt
                g["c"] = tuple(int((g["c"][i] * g["w"] + c[i] * wgt) / tot) for i in range(3))
                g["w"] = tot; g["imgs"].add(idx)
                break
        else:
            groups.append({"c": c, "w": wgt, "imgs": {idx}})
    return sorted(groups, key=lambda g: -g["w"])


def name_color(c):
    h, s, v = colorsys.rgb_to_hsv(c[0] / 255, c[1] / 255, c[2] / 255)
    if v < 0.25:
        return "black" if (v < 0.12 or s < 0.12) else "near-black"
    if s < 0.12:
        if v > 0.9:
            return "white" if s < 0.04 else "off-white"
        return "light neutral" if v > 0.65 else ("mid neutral" if v > 0.4 else "dark neutral")
    deg = h * 360
    hue = ("red" if deg < 15 or deg >= 345 else "orange" if deg < 40 else "yellow" if deg < 70 else "green" if deg < 160
           else "teal" if deg < 195 else "blue" if deg < 245 else "violet" if deg < 290 else "pink")
    pale = v > 0.8 and s < 0.35
    if pale and hue == "red":
        return "pale pink"
    if pale and hue == "orange":
        return "peach"
    tone = "pale " if pale else ("deep " if v < 0.45 else ("muted " if s < 0.4 else ""))
    return tone + hue


def paste(dst, dw, src, sw, sh, x, y):
    for j in range(sh):
        dst[((y + j) * dw + x) * 3:((y + j) * dw + x + sw) * 3] = src[j * sw * 3:(j + 1) * sw * 3]


def fill(dst, dw, x, y, w, h, c):
    line = bytes(c) * w
    for j in range(h):
        dst[((y + j) * dw + x) * 3:((y + j) * dw + x + w) * 3] = line


def number(dst, dw, x, y, n, px=3, c=(40, 40, 40)):
    for k, ch in enumerate(str(n)):
        bits = DIGITS[ch]
        for i, bit in enumerate(bits):
            if bit == "1":
                fill(dst, dw, x + k * 4 * px + (i % 3) * px, y + (i // 3) * px, px, px, c)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="folders or image files")
    ap.add_argument("-o", "--out", help="contact sheet PNG (default: moodboard-sheet.png in the temp folder)")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--max", type=int, default=60, help="use at most this many images (default 60)")
    ap.add_argument("--thumb", type=int, default=200, help="thumbnail box, px")
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, n) for n in sorted(names) if os.path.splitext(n)[1].lower() in EXT]
        elif os.path.isfile(p):
            files.append(p)
        else:
            sys.exit("No such file or folder: " + p)
    if not files:
        sys.exit("No images found. Give a folder of saved images or image files.")
    skipped_over = max(0, len(files) - a.max)
    files = files[:a.max]
    rows, thumbs, failed = [], [], []
    for f in files:
        try:
            w, h, rgb, ow, oh = load_small(f, max(a.thumb * 2, 360))
        except Exception as e:
            failed.append((f, str(e)))
            continue
        st = stats(w, h, rgb)
        st.update(file=f, ow=ow, oh=oh)
        rows.append(st)
        k = max(w / a.thumb, h / a.thumb, 1)
        tw, th = max(1, int(w / k)), max(1, int(h / k))
        t = bytearray(tw * th * 3)
        for j in range(th):
            sy = min(h - 1, int(j * k))
            line = rgb[sy * w * 3:(sy + 1) * w * 3]
            for c in range(3):
                t[j * tw * 3 + c:(j + 1) * tw * 3:3] = bytes(line[min(w - 1, int(i * k)) * 3 + c] for i in range(tw))
        thumbs.append((tw, th, t))
    if not rows:
        sys.exit("Could not read any image: " + failed[0][1])
    n = len(rows)
    print("Images read: %d%s%s" % (n, ("; not read: %d" % len(failed)) if failed else "", ("; over the --max limit and left out: %d" % skipped_over) if skipped_over else ""))
    print("\n #  size        format     main colours                       light  sat   temp     file")
    for i, r in enumerate(rows, 1):
        asp = r["ow"] / r["oh"]
        fmt = "portrait" if asp < 0.9 else ("landscape" if asp > 1.1 else "square")
        cols = " ".join(look.hexc(*c) for c, _ in r["colors"][:3])
        print("%2d  %-10s  %-9s  %-33s  %.2f   %.2f  %-7s  %s" % (i, "%dx%d" % (r["ow"], r["oh"]), fmt, cols, r["light"], r["sat"], r["temp"], os.path.basename(r["file"])))
    items = [(c, share / 1.0, i) for i, r in enumerate(rows) for c, share in r["colors"]]
    groups = cluster(items)
    tot = sum(g["w"] for g in groups) or 1
    print("\nRecurring colours (share of all colour area; in how many images):")
    strip = []
    for g in groups[:10]:
        if len(g["imgs"]) < max(2, n // 10) and g["w"] / tot < 0.04:
            continue
        print("  %s  %-14s %4.1f%%   in %d of %d images" % (look.hexc(*g["c"]), name_color(g["c"]), g["w"] * 100 / tot, len(g["imgs"]), n))
        strip.append((g["c"], g["w"] / tot))

    def share(test):
        return round(sum(1 for r in rows if test(r)) * 100 / n)
    print("\nThe set as a whole:")
    print("  lightness:   light %d%%, mid %d%%, dark %d%% of images" % (share(lambda r: r["light"] > 0.65), share(lambda r: 0.35 <= r["light"] <= 0.65), share(lambda r: r["light"] < 0.35)))
    print("  saturation:  muted %d%%, medium %d%%, vivid %d%%" % (share(lambda r: r["sat"] < 0.12), share(lambda r: 0.12 <= r["sat"] <= 0.3), share(lambda r: r["sat"] > 0.3)))
    print("  temperature: warm %d%%, cool %d%%, mixed %d%%, neutral %d%%" % tuple(share(lambda r, t=t: r["temp"] == t) for t in ("warm", "cool", "mixed", "neutral")))
    print("  contrast:    low %d%%, medium %d%%, high %d%% (spread between dark and light parts)" % (share(lambda r: r["contrast"] < 0.45), share(lambda r: 0.45 <= r["contrast"] <= 0.75), share(lambda r: r["contrast"] > 0.75)))
    pr = lambda r: r["ow"] / r["oh"]
    print("  formats:     portrait %d%%, square %d%%, landscape %d%%" % (share(lambda r: pr(r) < 0.9), share(lambda r: 0.9 <= pr(r) <= 1.1), share(lambda r: pr(r) > 1.1)))
    if n < 12:
        print("  Note: %d images is a thin sample; 20-60 gives a steadier picture." % n)
    for f, e in failed[:5]:
        print("  Not read: %s (%s)" % (os.path.basename(f), e))
    # contact sheet
    gap, lab = 12, 22
    cols = max(1, min(a.cols, n))
    nrows = -(-n // cols)
    cellw, cellh = a.thumb + gap, a.thumb + lab + gap
    sw = cols * cellw + gap
    strip_h = 70
    shh = nrows * cellh + gap + strip_h + gap
    sheet = bytearray(bytes((236, 236, 236)) * (sw * shh))
    for i, (tw, th, t) in enumerate(thumbs):
        cx, cy = gap + (i % cols) * cellw, gap + (i // cols) * cellh
        paste(sheet, sw, t, tw, th, cx + (a.thumb - tw) // 2, cy + (a.thumb - th) // 2)
        number(sheet, sw, cx, cy + a.thumb + 5, i + 1)
    x = gap
    full = sw - 2 * gap
    sm = sum(s for _, s in strip) or 1
    for c, s in strip:
        wpx = max(6, int(full * s / sm))
        fill(sheet, sw, x, shh - strip_h - gap, min(wpx, sw - gap - x), strip_h, c)
        x += wpx
    out = a.out or os.path.join(tempfile.gettempdir(), "moodboard-sheet.png")
    look.write_png(out, sw, shh, sheet)
    print("\nContact sheet with the colour strip written: " + out)


if __name__ == "__main__":
    main()
