#!/usr/bin/env python3
"""shapes.py: SVG fragments that a hand would make and typed coordinates never do. Standard library only.
Each command prints one <path> or <g>; paste it into the poster or add  -o file.svg  to look at it alone.

  shapes.py blob   CX CY RX RY [--rough 0.05] [--lobes 7]      living closed contour: loaf, stone, head, pool
  shapes.py cut    "x,y x,y x,y ..." [--rough 0.02]            scissor-cut polygon: snipped sides, off corners
  shapes.py brush  "x,y x,y x,y ..." --width 60 [--dry 0.5]    brush stroke along the points: swells, tapers,
                                                               dry streaks at the end
  shapes.py crack  X Y ANGLE LENGTH [--width 14] [--forks 5]   branching crack that starts at X Y, wedge-shaped
  shapes.py grains X1 Y1 X2 Y2 CX BASE [--n 1800] [--r 2.2]    grains leave the line X1Y1-X2Y2, stream towards CX
                                                               and lie in a heap on the level BASE
  shapes.py tone   X Y W H ANGLE [--step 12] [--from 0.1] [--to 0.95]   halftone field, dots grow along ANGLE
Common: --fill COLOR (default currentColor), --seed N (another try of the same shape).
Angles are in degrees, 0 = right, -90 = up. Try three seeds and keep the best one.
"""
import argparse, math, random, sys


def smooth(pts, closed=True):
    """Points to one cubic path (Catmull-Rom)."""
    n = len(pts)
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = "M%.1f %.1f" % pts[0]
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        d += "C%.1f %.1f %.1f %.1f %.1f %.1f" % (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                                                p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    return d + ("Z" if closed else "")


def poly(pts):
    return "M" + "L".join("%.1f %.1f" % p for p in pts) + "Z"


def points(text):
    try:
        out = [tuple(float(v) for v in p.split(",")) for p in text.split()]
        if len(out) < 2 or any(len(p) != 2 for p in out):
            raise ValueError
        return out
    except ValueError:
        sys.exit('shapes.py: points look like "100,200 340,180 500,420"')


def along(pts, step):
    """Even samples on a smooth line through the points: x, y, normal x, normal y, share of length."""
    fine = []
    n = len(pts)
    at = lambda i: pts[max(0, min(n - 1, i))]
    for i in range(n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        for k in range(40):
            t = k / 40.0
            fine.append(tuple(.5 * (2 * p1[c] + (p2[c] - p0[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t
                                    + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    fine.append(pts[-1])
    acc = [0]
    for a, b in zip(fine, fine[1:]):
        acc.append(acc[-1] + math.dist(a, b))
    total, out, j = acc[-1], [], 0
    m = max(8, int(total / step))
    for k in range(m + 1):
        want = total * k / m
        while j < len(acc) - 2 and acc[j + 1] < want:
            j += 1
        f = (want - acc[j]) / ((acc[j + 1] - acc[j]) or 1)
        a, b = fine[j], fine[j + 1]
        ln = math.dist(a, b) or 1
        out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, -(b[1] - a[1]) / ln, (b[0] - a[0]) / ln, k / m))
    return out


def wave(rng, n):
    """Slow random curve in about -1..1, a few sines with random phase."""
    parts = [(rng.uniform(.6, 1) / (i + 1), i + 1 + rng.random() * .6, rng.uniform(0, 6.28)) for i in range(n)]
    s = sum(p[0] for p in parts)
    return lambda t: sum(a * math.sin(6.28 * f * t + ph) for a, f, ph in parts) / s


def blob(a, rng):
    parts = [(rng.gauss(0, 1) / k ** .9, k, rng.uniform(0, 6.28)) for k in range(2, 2 + a.lobes)]
    s = math.sqrt(sum(p[0] ** 2 for p in parts)) or 1
    pts = []
    for i in range(48):
        t = 6.2832 * i / 48
        r = 1 + a.rough * 1.4 * sum(q * math.sin(k * t + ph) for q, k, ph in parts) / s
        pts.append((a.cx + a.rx * r * math.cos(t), a.cy + a.ry * r * math.sin(t)))
    return '<path d="%s" fill="%s"/>' % (smooth(pts), a.fill)


def cut(a, rng):
    src = points(a.points)
    size = max(max(p[c] for p in src) - min(p[c] for p in src) for c in (0, 1))
    j = [(x + rng.uniform(-1, 1) * a.rough * size, y + rng.uniform(-1, 1) * a.rough * size) for x, y in src]
    out = []
    for p, q in zip(j, j[1:] + j[:1]):
        out.append(p)
        ln = math.dist(p, q)
        for k in range(1, int(ln / (size * .33)) + 1):  # the scissors are re-opened every third of the sheet
            t = k * size * .33 / ln + rng.uniform(-.05, .05)
            if .12 < t < .88:
                o = rng.uniform(-1, 1) * a.rough * size * .35
                out.append((p[0] + (q[0] - p[0]) * t - (q[1] - p[1]) / ln * o, p[1] + (q[1] - p[1]) * t + (q[0] - p[0]) / ln * o))
    return '<path d="%s" fill="%s"/>' % (poly(out), a.fill)


def brush(a, rng):
    s = along(points(a.points), max(2.5, a.width / 14))
    press, w1, w2 = wave(rng, 3), wave(rng, 9), wave(rng, 9)
    half = lambda t: a.width / 2 * min(1, .35 + 5 * t) * (1 - .55 * max(0, t - .7) / .3) * (1 + .13 * press(t))
    left = [(x + nx * half(t) * (1 + .06 * w1(t) + rng.uniform(-.025, .025)), y + ny * half(t) * (1 + .06 * w1(t) + rng.uniform(-.025, .025))) for x, y, nx, ny, t in s]
    right = [(x - nx * half(t) * (1 + .06 * w2(t) + rng.uniform(-.025, .025)), y - ny * half(t) * (1 + .06 * w2(t) + rng.uniform(-.025, .025))) for x, y, nx, ny, t in s]
    end = []  # split hairs of the last touch
    x, y, nx, ny, t = s[-1]
    h, hairs = half(1), max(5, int(a.width / 7))
    for i in range(hairs * 2 + 1):
        u = 1 - i / hairs
        reach = (rng.uniform(.1, .9) * a.width * (.3 + a.dry) if i % 2 else 0) * (1 - .5 * u * u)
        end.append((x + nx * h * u + ny * reach, y + ny * h * u - nx * reach))
    d = poly(left + end + right[::-1])
    for _ in range(int(a.dry * a.width / 3)):  # dry streaks: holes of opposite direction, evenodd
        u, t0 = rng.uniform(-.85, .85), 1 - rng.random() ** 1.7 * .75
        ln, th = rng.uniform(.08, .35), rng.uniform(.6, 1) * a.width * .022
        part = [q for q in s if t0 - ln < q[4] < t0 + .02]
        if len(part) > 3:
            m = len(part) - 1
            up = [(q[0] + q[2] * (half(q[4]) * u + th * math.sin(3.14 * i / m)), q[1] + q[3] * (half(q[4]) * u + th * math.sin(3.14 * i / m))) for i, q in enumerate(part)]
            dn = [(q[0] + q[2] * (half(q[4]) * u - th * math.sin(3.14 * i / m)), q[1] + q[3] * (half(q[4]) * u - th * math.sin(3.14 * i / m))) for i, q in enumerate(part)]
            d += poly(up + dn[::-1])
    return '<path fill-rule="evenodd" d="%s" fill="%s"/>' % (d, a.fill)


def crack(a, rng):
    out = []

    def go(x, y, ang, ln, w, forks):
        n = max(3, int(ln / 28))
        mid, side = [(x, y)], []
        turn = rng.choice((-1, 1))
        for i in range(n):
            turn = -turn if rng.random() < .8 else turn
            ang2 = ang + turn * rng.uniform(8, 20 + 22 * i / n)
            st = ln / n * rng.uniform(.6, 1.4)
            x, y = x + st * math.cos(math.radians(ang2)), y + st * math.sin(math.radians(ang2))
            mid.append((x, y))
            if forks and i < n - 1 and rng.random() < forks / (n + .5):
                side.append((x, y, ang + rng.choice((-1, 1)) * rng.uniform(35, 70), ln * rng.uniform(.25, .5) * (1 - i / n), w * (1 - i / n) * .7))
        up, dn = [], []
        for i, (px, py) in enumerate(mid):
            a0, b0 = mid[max(0, i - 1)], mid[min(n, i + 1)]
            l2 = math.dist(a0, b0) or 1
            h = w / 2 * (1 - i / n) * rng.uniform(.7, 1.25)
            up.append((px - (b0[1] - a0[1]) / l2 * h, py + (b0[0] - a0[0]) / l2 * h)); dn.append((px + (b0[1] - a0[1]) / l2 * h, py - (b0[0] - a0[0]) / l2 * h))
        out.append(poly(up + dn[::-1]))
        for q in side:
            go(*q, 1 if q[3] > 90 else 0)
    go(a.x, a.y, a.angle, a.length, a.width, a.forks)
    return '<path d="%s" fill="%s"/>' % ("".join(out), a.fill)


def grains(a, rng):
    """40 % of the grains are in the air, denser near the source and the stream's axis; the rest lie in a heap."""
    dots, r = [], a.r
    width = math.dist((a.x1, a.y1), (a.x2, a.y2))
    lying = int(a.n * .6)
    side = math.sqrt(lying * 3.6 * r * r / .55 / .62)      # heap: half-width, slope 32 degrees
    top = a.base - side * .6
    for _ in range(a.n - lying):
        u, fall = rng.random(), rng.random() ** 1.6
        x0, y0 = a.x1 + (a.x2 - a.x1) * u, a.y1 + (a.y2 - a.y1) * u
        y = y0 + (top - y0) * fall
        spread = (1 - fall) ** 1.7
        x = a.cx + (x0 - a.cx) * spread + rng.gauss(0, r * 2 + width * .018 * (1 + 2 * fall))
        dots.append((x, y, r * rng.uniform(.6, 1.25)))
    for _ in range(lying):
        x = a.cx + side * (rng.random() + rng.random() - 1) * 1.04
        roof = a.base - side * .6 * max(0, 1 - abs(x - a.cx) / side) ** 1.12
        dots.append((x, a.base - (a.base - roof) * rng.random() ** .9 + rng.uniform(-r, 0), r * rng.uniform(.7, 1.25)))
    d = "".join("M%.1f %.1fa%.1f %.1f 0 1 0 %.1f 0a%.1f %.1f 0 1 0 %.1f 0" % (x - q, y, q, q, 2 * q, q, q, -2 * q) for x, y, q in dots)
    return '<path d="%s" fill="%s"/>' % (d, a.fill)


def tone(a, rng):
    c, s = math.cos(math.radians(a.angle)), math.sin(math.radians(a.angle))
    cs = [(x * c + y * s) for x in (0, a.w) for y in (0, a.h)]
    lo, hi, d, st = min(cs), max(cs), "", a.step
    k = int((a.w + a.h) / st) + 2
    for i in range(-k, k):
        for j in range(-k, k):
            x, y = a.w / 2 + (i - j) * st * .7071, a.h / 2 + (i + j) * st * .7071
            if -st < x < a.w + st and -st < y < a.h + st:
                t = getattr(a, "from") + (a.to - getattr(a, "from")) * (x * c + y * s - lo) / (hi - lo)
                q = st * math.sqrt(max(0, min(1, t)) / math.pi)
                if q > .4:
                    d += "M%.1f %.1fa%.1f %.1f 0 1 0 %.1f 0a%.1f %.1f 0 1 0 %.1f 0" % (a.x + x - q, a.y + y, q, q, 2 * q, q, q, -2 * q)
    return '<path d="%s" fill="%s"/>' % (d, a.fill)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    spec = {"blob": (blob, ["cx", "cy", "rx", "ry"], {"rough": .05, "lobes": 7}), "cut": (cut, ["points"], {"rough": .02}),
            "brush": (brush, ["points"], {"width": 60.0, "dry": .5}), "crack": (crack, ["x", "y", "angle", "length"], {"width": 14.0, "forks": 5}),
            "grains": (grains, ["x1", "y1", "x2", "y2", "cx", "base"], {"n": 1800, "r": 2.2}),
            "tone": (tone, ["x", "y", "w", "h", "angle"], {"step": 12.0, "from": .1, "to": .95})}
    for name, (fn, pos, opt) in spec.items():
        c = s.add_parser(name)
        for q in pos:
            c.add_argument(q, type=str if q == "points" else float)
        for q, v in opt.items():
            c.add_argument("--" + q, type=type(v), default=v)
        c.add_argument("--fill", default="currentColor"); c.add_argument("--seed", type=int, default=1); c.add_argument("-o", "--output")
        c.set_defaults(fn=fn)
    argv = sys.argv[1:]
    # negative numbers are coordinates here, not options
    p._negative_number_matcher = __import__("re").compile(r"^-\d+(\.\d+)?$")
    a = p.parse_args(argv)
    out = a.fn(a, random.Random(a.seed))
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1200" viewBox="0 0 900 1200">%s</svg>' % out)
        print(a.output)
    else:
        print(out)


if __name__ == "__main__":
    main()
