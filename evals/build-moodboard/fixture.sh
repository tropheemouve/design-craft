#!/bin/bash
set -e
mkdir -p pins
python3 - <<'PY'
import struct, zlib
def png(path, w, h, rects, bg):
    rgb = bytearray(bytes(bg) * (w * h))
    for x0, y0, x1, y1, c in rects:
        for y in range(y0, y1):
            rgb[(y * w + x0) * 3:(y * w + x1) * 3] = bytes(c) * (x1 - x0)
    raw = b"".join(b"\x00" + bytes(rgb[y * w * 3:(y + 1) * w * 3]) for y in range(h))
    def ch(k, d): return struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d) & 0xFFFFFFFF)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b""))
cream, terra, olive, ink, sand = (244, 237, 228), (201, 111, 74), (107, 122, 75), (43, 38, 34), (222, 201, 176)
W, H = 300, 400
main = [
    [(40, 60, 260, 240, terra), (40, 280, 200, 300, ink)],
    [(0, 0, 300, 160, sand), (60, 200, 240, 360, terra)],
    [(30, 30, 150, 370, olive), (180, 60, 270, 90, ink)],
    [(90, 110, 210, 290, terra)],
    [(0, 250, 300, 400, olive), (40, 60, 180, 80, ink)],
    [(20, 20, 280, 120, terra), (20, 160, 280, 380, sand)],
    [(110, 40, 190, 360, ink), (30, 300, 90, 360, terra)],
    [(0, 0, 150, 400, sand), (190, 150, 260, 250, olive)],
    [(50, 50, 250, 350, terra), (100, 150, 200, 250, cream)],
    [(30, 300, 270, 370, olive), (30, 40, 120, 60, ink), (30, 80, 200, 90, ink)],
]
for i, r in enumerate(main, 1):
    png("pins/pin-%02d.png" % i, W, H, r, cream)
png("pins/pin-11.png", W, H, [(60, 80, 240, 320, terra)], (18, 20, 24))
png("pins/pin-12.png", W, H, [(0, 300, 300, 400, sand)], (18, 20, 24))
png("pins/pin-13.png", W, H, [(40, 40, 260, 360, (0, 229, 255))], (255, 0, 170))
png("pins/pin-14.png", W, H, [(0, 0, 300, 200, (255, 0, 170))], (0, 229, 255))
PY
