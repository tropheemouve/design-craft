#!/usr/bin/env python3
"""fontcheck.py FONT [options]: what a font file really contains. Standard library only.

Reads .ttf, .otf, .ttc and .woff (.woff2 needs Brotli, which the standard library lacks:
convert it to .ttf first, or check the original .ttf/.otf). It parses the font tables and reports:
names, style, variable axes, glyph coverage for named character sets and for --text,
OpenType features, embedding permission, x-height. Presence of a feature or glyph is read
from the file; how the font looks in use must still be tested on real text.
"""
import argparse, bisect, json, os, struct, sys, zlib

def _chars(a, b, skip=()):
    return "".join(chr(c) for c in range(a, b + 1) if c not in skip)


SETS = {
    "latin": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
             "ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿ",
    "latin-ext": "ĀāĂăĄąĆćĈĉĊċČčĎďĐđĒēĔĕĖėĘęĚěĜĝĞğĠġĢģĤĥĦħĨĩĪīĬĭĮįİıĴĵĶķĸĹĺĻļĽľĿŀŁłŃńŅņŇňŉŊŋ"
                 "ŌōŎŏŐőŒœŔŕŖŗŘřŚśŜŝŞşŠšŢţŤťŦŧŨũŪūŬŭŮůŰűŲųŴŵŶŷŸŹźŻżŽžȘșȚț",
    "cyrillic": _chars(0x410, 0x44F) + "\u0401\u0451\u2116",
    "cyrillic-ext": _chars(0x402, 0x40F, skip=(0x401,)) + _chars(0x452, 0x45F)
                    + "\u0490\u0491\u0492\u0493\u049a\u049b\u04a2\u04a3\u04ae\u04af\u04b0\u04b1\u04ba\u04bb\u04d8\u04d9\u04e8\u04e9",
    "digits": "0123456789+−×÷=%‰.,:/",
    "punctuation": "!?.,:;'\"‘’‚“”„«»‹›()[]{}-–—…•·/\\&@#§¶†‡©®™ ",
    "currency": "$¢£¥€₽₺₴₸₹₩₪₫₿₾",
}
KEY = {"currency": "€₽₺"}
CHECK_FEATURES = ["tnum", "lnum", "onum", "pnum", "smcp", "c2sc", "case", "liga", "kern", "frac", "zero", "ss01", "cv01", "locl"]
FEATURE_HELP = {"tnum": "tabular numerals", "lnum": "lining numerals", "onum": "oldstyle numerals",
    "pnum": "proportional numerals", "smcp": "small caps", "c2sc": "caps to small caps", "case": "case-sensitive forms",
    "liga": "standard ligatures", "kern": "kerning", "frac": "fractions", "zero": "slashed zero",
    "ss01": "stylistic set 1", "cv01": "character variant 1", "locl": "localised forms (e.g. Cyrillic bg/sr italics)"}


class Fail(Exception):
    pass


def u16(b, o): return struct.unpack_from(">H", b, o)[0]
def i16(b, o): return struct.unpack_from(">h", b, o)[0]
def u32(b, o): return struct.unpack_from(">I", b, o)[0]


def read_tables(data, face):
    sig = data[:4]
    if sig == b"wOF2":
        raise Fail("this is a .woff2 file: the standard library cannot decompress it (Brotli). Use the original .ttf/.otf, or convert it to .ttf and rerun.")
    if sig == b"wOFF":
        n = u16(data, 12)
        tabs = {}
        for i in range(n):
            tag, off, clen, olen = struct.unpack_from(">4sIII", data, 44 + 20 * i)
            raw = data[off:off + clen]
            tabs[tag.decode("latin1")] = zlib.decompress(raw) if clen < olen else raw
        return tabs, 1
    if sig == b"ttcf":
        count = u32(data, 8)
        if not 0 <= face < count:
            raise Fail(f"this collection has {count} faces; --face must be 0 to {count - 1}")
        base = u32(data, 12 + 4 * face)
    elif sig in (b"\x00\x01\x00\x00", b"OTTO", b"true", b"typ1"):
        base, count = 0, 1
    else:
        raise Fail("not a font file I can read (expected .ttf, .otf, .ttc or .woff)")
    n = u16(data, base + 4)
    tabs = {}
    for i in range(n):
        tag, _, off, length = struct.unpack_from(">4sIII", data, base + 12 + 16 * i)
        tabs[tag.decode("latin1")] = data[off:off + length]
    return tabs, count


def names(t):
    out = {}
    b = t.get("name")
    if not b or len(b) < 6:
        return out
    count, so = u16(b, 2), u16(b, 4)
    for i in range(count):
        pid, eid, lid, nid, ln, off = struct.unpack_from(">6H", b, 6 + 12 * i)
        raw = b[so + off:so + off + ln]
        try:
            s = raw.decode("utf-16-be" if pid in (0, 3) else "mac_roman")
        except Exception:
            continue
        rank = 0 if (pid == 3 and lid == 0x409) else 1 if pid == 3 else 2
        if nid not in out or rank < out[nid][0]:
            out[nid] = (rank, s.strip())
    return {k: v[1] for k, v in out.items()}


class Cmap:
    def __init__(self, t):
        self.cps = set()
        self.ranges = []
        b = t.get("cmap")
        if not b:
            return
        n = u16(b, 2)
        for i in range(n):
            pid, eid, off = struct.unpack_from(">HHI", b, 4 + 8 * i)
            if pid == 0 or (pid == 3 and eid in (1, 10)):
                try:
                    self._sub(b, off)
                except struct.error:
                    pass
        self.ranges.sort()
        self.starts = [r[0] for r in self.ranges]

    def _sub(self, b, o):
        fmt = u16(b, o)
        if fmt == 4:
            segx2 = u16(b, o + 6)
            n = segx2 // 2
            ends = o + 14
            starts = ends + segx2 + 2
            deltas = starts + segx2
            offs = deltas + segx2
            for s in range(n):
                e, st = u16(b, ends + 2 * s), u16(b, starts + 2 * s)
                d, ro = i16(b, deltas + 2 * s), u16(b, offs + 2 * s)
                if st == 0xFFFF:
                    continue
                for c in range(st, e + 1):
                    if ro == 0:
                        g = (c + d) & 0xFFFF
                    else:
                        p = offs + 2 * s + ro + 2 * (c - st)
                        g = u16(b, p) if p + 2 <= len(b) else 0
                        if g:
                            g = (g + d) & 0xFFFF
                    if g:
                        self.cps.add(c)
        elif fmt in (12, 13):
            n = u32(b, o + 12)
            for i in range(n):
                s, e, g = struct.unpack_from(">III", b, o + 16 + 12 * i)
                if fmt == 12 and g == 0 and s == 0:
                    s = 1
                self.ranges.append((s, e))
        elif fmt == 6:
            first, cnt = u16(b, o + 6), u16(b, o + 8)
            for i in range(cnt):
                if u16(b, o + 10 + 2 * i):
                    self.cps.add(first + i)
        elif fmt == 0:
            for c in range(256):
                if b[o + 6 + c]:
                    self.cps.add(c)

    def has(self, cp):
        if cp in self.cps:
            return True
        i = bisect.bisect_right(self.starts, cp) - 1
        for r in self.ranges[max(0, i - 8):i + 1]:
            if r[0] <= cp <= r[1]:
                return True
        return False


def layout_features(t):
    """Return {'scripts': {tag: set(features)}, 'all': set(features)} from GSUB and GPOS."""
    allf, per = set(), {}
    for table in ("GSUB", "GPOS"):
        b = t.get(table)
        if not b or len(b) < 10:
            continue
        sl, fl = u16(b, 4), u16(b, 6)
        nf = u16(b, fl)
        ftags = []
        for i in range(nf):
            tag = b[fl + 2 + 6 * i:fl + 6 + 6 * i].decode("latin1")
            ftags.append(tag)
            allf.add(tag)
        ns = u16(b, sl)
        for i in range(ns):
            stag = b[sl + 2 + 6 * i:sl + 6 + 6 * i].decode("latin1")
            so = sl + u16(b, sl + 6 + 6 * i)
            idxs = set()
            langs = [u16(b, so)] if u16(b, so) else []
            for j in range(u16(b, so + 2)):
                langs.append(u16(b, so + 4 + 6 * j + 4))
            for lo in langs:
                lo += so
                cnt = u16(b, lo + 4)
                if u16(b, lo + 2) != 0xFFFF:
                    idxs.add(u16(b, lo + 2))
                for k in range(cnt):
                    idxs.add(u16(b, lo + 6 + 2 * k))
            per.setdefault(stag, set()).update(ftags[x] for x in idxs if x < len(ftags))
    if "kern" in t:
        allf.add("kern")
        for k in per:
            per[k].add("kern")
        per.setdefault("DFLT", set()).add("kern")
    return {"scripts": per, "all": allf, "aat": [x for x in ("morx", "kerx", "feat") if x in t]}


def variable(t, nm):
    b = t.get("fvar")
    if not b:
        return None
    ao, ac, asz, ic = u16(b, 4), u16(b, 8), u16(b, 10), u16(b, 12)
    axes = []
    for i in range(ac):
        o = ao + asz * i
        tag = b[o:o + 4].decode("latin1")
        mn, df, mx = (struct.unpack_from(">i", b, o + 4 + 4 * k)[0] / 65536 for k in range(3))
        axes.append({"tag": tag, "min": mn, "default": df, "max": mx})
    return {"axes": axes, "instances": ic}


def inspect(path, face):
    with open(path, "rb") as f:
        data = f.read()
    t, nfaces = read_tables(data, face)
    nm = names(t)
    cm = Cmap(t)
    head, os2 = t.get("head"), t.get("OS/2")
    upm = u16(head, 18) if head and len(head) > 20 else None
    info = {"file": os.path.basename(path), "bytes": len(data), "faces_in_file": nfaces, "face": face,
            "family": nm.get(16) or nm.get(1), "style": nm.get(17) or nm.get(2), "full_name": nm.get(4),
            "version": nm.get(5), "outlines": "CFF2" if "CFF2" in t else "CFF" if "CFF " in t else "TrueType" if "glyf" in t else "unknown",
            "glyphs": u16(t["maxp"], 4) if "maxp" in t else None, "units_per_em": upm}
    if os2 and len(os2) >= 78:
        info["weight_class"] = u16(os2, 4)
        info["width_class"] = u16(os2, 6)
        fs = u16(os2, 8)
        info["fs_type"] = fs
        notes = []
        if fs & 0x2: notes.append("restricted licence embedding: do not embed")
        if fs & 0x4: notes.append("preview and print embedding only")
        if fs & 0x8: notes.append("editable embedding only")
        if fs & 0x100: notes.append("no subsetting allowed")
        if fs & 0x200: notes.append("bitmap embedding only")
        info["embedding"] = "; ".join(notes) or "installable embedding (no restriction flag set; the licence text still governs)"
        if u16(os2, 0) >= 2 and len(os2) >= 90 and upm:
            xh, ch = i16(os2, 86), i16(os2, 88)
            info["x_height_ratio"] = round(xh / upm, 3) if xh else None
            info["cap_height_ratio"] = round(ch / upm, 3) if ch else None
    info["variable"] = variable(t, nm)
    info["license_text"] = nm.get(13)
    info["license_url"] = nm.get(14)
    info["designer"] = nm.get(9)
    info["copyright"] = nm.get(0)
    return info, cm, layout_features(t)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("font", help="font file: .ttf .otf .ttc .woff")
    p.add_argument("--sets", default="latin,latin-ext,cyrillic,digits,punctuation,currency",
                   help="comma list of: " + ", ".join(SETS) + " (default: the first six; cyrillic-ext is optional)")
    p.add_argument("--text", help="also check every character of this text and list the missing ones")
    p.add_argument("--features", help="comma list of extra OpenType feature tags to look for, e.g. ss02,salt")
    p.add_argument("--script", help="count only features reachable from this OpenType script tag, e.g. cyrl, latn")
    p.add_argument("--face", type=int, default=0, help="face number inside a .ttc (default 0)")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    o = p.parse_args()
    try:
        if not os.path.isfile(o.font):
            raise Fail(f"no such file: {o.font}")
        sets = [s.strip() for s in o.sets.split(",") if s.strip()]
        bad = [s for s in sets if s not in SETS]
        if bad:
            raise Fail(f"unknown set {bad[0]}; choose from {', '.join(SETS)}")
        info, cm, lf = inspect(o.font, o.face)
    except Fail as e:
        sys.exit(f"fontcheck: {e}")
    except (struct.error, zlib.error, IndexError, KeyError):
        sys.exit("fontcheck: the file is damaged or uses a layout this tool does not read.")

    cov = {}
    for s in sets:
        chars = SETS[s]
        miss = [c for c in chars if not cm.has(ord(c))]
        cov[s] = {"have": len(chars) - len(miss), "total": len(chars), "missing": miss}
    text_miss = None
    if o.text:
        seen = sorted({c for c in o.text if not c.isspace()})
        text_miss = [c for c in seen if not cm.has(ord(c))]
    if o.script:
        key = o.script.ljust(4)
        feats = lf["scripts"].get(key) or lf["scripts"].get(o.script) or set()
        if not feats:
            feats = lf["scripts"].get("DFLT", set())
        scope = f"script {o.script}"
    else:
        feats, scope = lf["all"], "any script"
    wanted = CHECK_FEATURES + [x.strip() for x in (o.features or "").split(",") if x.strip()]
    wanted = list(dict.fromkeys(wanted))
    ss = sorted(f for f in feats if f.startswith("ss") and f[2:].isdigit())
    out = {"info": info, "coverage": cov, "text_missing": text_miss, "features_scope": scope,
           "features": {f: (f in feats) for f in wanted}, "stylistic_sets": ss,
           "all_feature_tags": sorted(feats), "layout_scripts": sorted(lf["scripts"])}
    if o.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return
    i = info
    print(f"{i['file']}  ({i['bytes'] // 1024} KB, {i['outlines']} outlines, {i['glyphs']} glyphs)")
    if i["faces_in_file"] > 1:
        print(f"Collection: {i['faces_in_file']} faces, showing face {i['face']} (use --face N)")
    print(f"Family: {i['family']}   Style: {i['style']}   Full name: {i['full_name']}")
    print(f"Version: {i['version']}   Weight class: {i.get('weight_class')}   Width class: {i.get('width_class')}")
    if i.get("x_height_ratio"):
        print(f"x-height {i['x_height_ratio']} em, cap height {i['cap_height_ratio']} em (compare candidates at equal x-height)")
    v = i["variable"]
    if v:
        print(f"Variable: yes, {len(v['axes'])} axes, {v['instances']} named instances")
        for a in v["axes"]:
            print(f"  {a['tag']}: {a['min']:g} .. {a['max']:g} (default {a['default']:g})")
    else:
        print("Variable: no (static file; each weight and style is a separate file)")
    print("\nCoverage")
    for s in sets:
        c = cov[s]
        flag = "complete" if not c["missing"] else "none" if c["have"] == 0 else "PARTIAL"
        line = f"  {s:13} {c['have']:3}/{c['total']:<3} {flag}"
        if c["missing"]:
            line += "   missing: " + " ".join(c["missing"][:40]) + (" …" if len(c["missing"]) > 40 else "")
        print(line)
        if s in KEY:
            st = ", ".join(f"{ch} {'yes' if cm.has(ord(ch)) else 'NO'}" for ch in KEY[s])
            print(f"                key signs: {st}")
    if text_miss is not None:
        print(f"  --text        {'all characters present' if not text_miss else 'MISSING: ' + ' '.join(text_miss)}")
    print(f"\nOpenType features ({scope})")
    for f in wanted:
        print(f"  {f:5} {'yes' if f in feats else 'no ':3}  {FEATURE_HELP.get(f, '')}")
    if ss:
        print("  stylistic sets present: " + ", ".join(ss))
    if lf["aat"]:
        print("  Apple AAT tables present (" + ", ".join(lf["aat"]) + "): these are not OpenType, so browsers and apps on other platforms ignore them. Do not rely on them.")
    if not lf["all"]:
        print("  (no GSUB/GPOS tables: no ligatures, alternates or script-specific kerning)")
    if lf["scripts"]:
        print("  layout scripts: " + ", ".join(s.strip() for s in sorted(lf["scripts"])))
    print("\nEmbedding and licence")
    print(f"  fsType {i.get('fs_type')}: {i.get('embedding')}")
    for k, label in (("license_text", "licence text"), ("license_url", "licence URL"), ("designer", "designer")):
        if i.get(k):
            print(f"  {label}: {i[k][:200]}")
    print("  The file shows what is embedded, not what you may do: read the licence for web, app and print use.")
    print("\nThis checks the file's tables. Render real text at working sizes to confirm spacing, hinting and feature behaviour.")


if __name__ == "__main__":
    main()
