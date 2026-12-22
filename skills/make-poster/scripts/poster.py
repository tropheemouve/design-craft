#!/usr/bin/env python3
"""poster.py: render poster drafts, lay them side by side, find mechanical faults. Standard library
plus an installed Chrome, Chromium, Edge or Brave (or set POSTER_BROWSER to its path).

  poster.py shot  A.html [B.html ...] [--size 900x1200] [--scale 1]      A.png next to each file
  poster.py sheet A.png B.png ... -o sheet.png [--thumb 14]              drafts in a row, labelled
                                                                         by file name, small copies below
  poster.py zoom  A.html X Y W H [--size 900x1200]                       that part of the sheet, enlarged,
                                                                         as A-zoom.png: how is it drawn?
  poster.py check A.html [B.html ...] [--size 900x1200]                  faults with numbers
  poster.py fonts "TEXT" [--also "Font One,Font Two"]                    installed display fonts that
                                                                         really contain every letter

check reports: text off the sheet or almost touching its edge, texts that touch each other, letters
the font does not have (the browser silently swaps the font), too small text, weak contrast measured
under the text, too many sizes and families, interface leftovers. It does not judge the idea and it
does not see text running into a drawing: open the PNG for that.
Exit code of check: 1 if there is a FAULT, 0 otherwise.
"""
import argparse, concurrent.futures, html, json, os, re, shutil, subprocess, sys, tempfile, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [os.path.join(SKILLS, "review-layout", "scripts"), os.path.join(SKILLS, "build-palette", "scripts")]
sys.dont_write_bytecode = True
import color, look  # noqa: E402  the plugin's own colour and image readers

BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser", "chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

FONTS = ["Helvetica Neue", "Helvetica", "Arial", "Arial Black", "Arial Narrow", "Inter", "Roboto", "Roboto Condensed",
         "Open Sans", "Montserrat", "Oswald", "Bebas Neue", "Anton", "Manrope", "Rubik", "Unbounded", "Golos Text",
         "Futura", "Avenir", "Avenir Next", "Avenir Next Condensed", "Gill Sans", "Optima", "Univers", "Akzidenz-Grotesk",
         "Franklin Gothic Medium", "Impact", "Haettenschweiler", "DIN Alternate", "DIN Condensed", "Bahnschrift",
         "PT Sans", "PT Sans Narrow", "PT Sans Caption", "PT Serif", "PT Mono", "Trebuchet MS", "Verdana", "Tahoma",
         "Segoe UI", "Segoe UI Black", "Phosphate", "Bodoni 72", "Bodoni MT", "Didot", "Playfair Display", "Georgia",
         "Times New Roman", "Baskerville", "Charter", "Hoefler Text", "Palatino", "Cambria", "Constantia", "Rockwell",
         "American Typewriter", "Courier New", "Menlo", "Consolas", "Copperplate", "Cooper Black", "Marker Felt",
         "Chalkduster", "Brush Script MT", "Snell Roundhand", "Papyrus", "Comic Sans MS"]


def browser():
    for b in [os.environ.get("POSTER_BROWSER", "")] + BROWSERS:
        if b and (os.path.isfile(b) or shutil.which(b)):
            return b if os.path.isfile(b) else shutil.which(b)
    sys.exit("poster.py: no Chrome, Chromium, Edge or Brave found. Install one or set POSTER_BROWSER to its path. "
             "Without it: open the HTML yourself or ask the person for a screenshot, and say the poster was not checked.")


def run(url, size, extra, scale=1):
    prof = tempfile.mkdtemp(prefix="poster-")
    cmd = [browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--mute-audio",
           "--allow-file-access-from-files", "--user-data-dir=" + prof, "--virtual-time-budget=3000",
           "--force-device-scale-factor=%s" % scale, "--window-size=%d,%d" % size] + extra + [url]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout
    except subprocess.TimeoutExpired:
        sys.exit("poster.py: the browser did not finish in 60 s: " + url)
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def url_of(path):
    if not os.path.isfile(path):
        sys.exit("poster.py: no such file: " + path)
    return "file://" + os.path.abspath(path).replace(" ", "%20").replace("#", "%23").replace("?", "%3F")


def size_of(text):
    m = re.fullmatch(r"(\d+)[xX×](\d+)", text)
    if not m:
        sys.exit("poster.py: --size is WIDTHxHEIGHT in pixels, for example 900x1200")
    return int(m.group(1)), int(m.group(2))


def shoot(src, out, size, scale=1):
    if os.path.exists(out):
        os.remove(out)
    run(url_of(src), size, ["--screenshot=" + os.path.abspath(out)], scale)
    if not os.path.isfile(out):
        sys.exit("poster.py: the browser wrote no picture for " + src)


def each(fn, items):
    """Three browsers at a time: quick, and light enough for a laptop."""
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        return list(pool.map(fn, items))


def cmd_shot(a):
    outs = [os.path.splitext(f)[0] + ".png" for f in a.files]
    each(lambda fo: shoot(fo[0], fo[1], size_of(a.size), a.scale), zip(a.files, outs))
    print("\n".join(outs))


def cmd_zoom(a):
    W, H = size_of(a.size)
    if a.w <= 0 or a.h <= 0 or a.x < 0 or a.y < 0 or a.x + a.w > W or a.y + a.h > H:
        sys.exit("poster.py: zoom needs X Y W H in pixels inside the %d x %d sheet" % (W, H))
    k = max(1, min(4, round(1100 / max(a.w, a.h))))
    big = os.path.join(tempfile.mkdtemp(prefix="poster-"), "big.png")
    shoot(a.file, big, (W, H), k)
    w, h, px = look.read_png(big)
    shutil.rmtree(os.path.dirname(big), ignore_errors=True)
    x, y, cw, ch = a.x * k, a.y * k, min(a.w * k, w - a.x * k), min(a.h * k, h - a.y * k)
    part = b"".join(bytes(px[((y + r) * w + x) * 3:((y + r) * w + x + cw) * 3]) for r in range(ch))
    out = os.path.splitext(a.file)[0] + "-zoom.png"
    look.write_png(out, cw, ch, part)
    print(out)


def label(path):
    stem = os.path.splitext(os.path.basename(path))[0]
    return stem.upper() if len(stem) < 3 else stem


def cmd_sheet(a):
    n = len(a.files)
    w0, h0 = 0, 0
    for f in a.files:
        w, h = look.read_png(f)[:2] if f.lower().endswith(".png") else (900, 1200)
        w0, h0 = max(w0, w), max(h0, h * 1.0 * max(w0, w) / w)
    cw = max(300, min(560, 2000 // n))
    ch = round(cw * h0 / w0)
    tw = max(40, round(w0 * a.thumb / 100.0 * cw / 480))
    cells = "".join('<figure><b>%s</b><img src="%s" style="width:%dpx"><img src="%s" style="width:%dpx;margin-top:18px"></figure>'
                    % (html.escape(label(f)), html.escape(url_of(f)), cw, html.escape(url_of(f)), tw) for f in a.files)
    page = ('<!doctype html><meta charset=utf-8><style>*{margin:0}body{background:#c9ccd0;padding:24px;display:flex;gap:24px;'
            'align-items:flex-start}figure{display:flex;flex-direction:column}b{font:700 22px sans-serif;margin-bottom:10px}</style>' + cells)
    tmp = os.path.join(tempfile.mkdtemp(prefix="poster-"), "sheet.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(page)
    shoot(tmp, a.output, (n * cw + (n + 1) * 24, ch + round(tw * h0 / w0) + 110))
    shutil.rmtree(os.path.dirname(tmp), ignore_errors=True)
    print("%s: %s" % (a.output, ", ".join(label(f) for f in a.files)))


PROBE = r"""
<script>addEventListener('load',()=>setTimeout(async()=>{
 try{await document.fonts.ready}catch(e){}
 const cv=document.createElement('canvas').getContext('2d'), out=[];
 const W=(font,t)=>{cv.font=font;return cv.measureText(t).width};
 const shown=e=>{for(let x=e;x&&x.nodeType==1;x=x.parentElement){const s=getComputedStyle(x);if(s.display=='none'||s.visibility=='hidden'||+s.opacity<.05)return false}return true};
 const walk=document.createTreeWalker(document.documentElement,NodeFilter.SHOW_TEXT);
 const group=new Map();
 while(walk.nextNode()){const n=walk.currentNode,e=n.parentElement;const t=n.textContent.replace(/\s+/g,' ').trim();
  if(!t||!e||/^(SCRIPT|STYLE|TITLE|DEFS|DESC|METADATA|NOSCRIPT)$/i.test(e.tagName)||e.closest('defs,symbol,mask,clipPath,pattern,head')||!shown(e))continue;
  const s=getComputedStyle(e),svg=!!e.closest('svg'),r=document.createRange();r.selectNodeContents(n);
  let k=1;if(svg){const m=e.getScreenCTM&&e.getScreenCTM();if(m)k=Math.hypot(m.b,m.d)||1}else{let q=e;while(q){const m=getComputedStyle(q).transform;if(m&&m!='none'){const d=new DOMMatrix(m);k*=Math.hypot(d.c,d.d)}q=q.parentElement}}
  const fs=parseFloat(s.fontSize)*k,T=s.textTransform=='uppercase'?t.toUpperCase():s.textTransform=='lowercase'?t.toLowerCase():t;
  const pre=s.fontStyle+' '+s.fontWeight+' 100px ',fam=s.fontFamily,first=fam.split(',')[0].trim();
  const generic=/^(serif|sans-serif|monospace|cursive|fantasy|system-ui|ui-[a-z-]+|-apple-system|BlinkMacSystemFont)$/i.test(first.replace(/["']/g,''));
  const miss=[];if(!generic)for(const c of new Set(T.replace(/\s/g,'')))if(Math.abs(W(pre+first+',monospace',c)-W(pre+first+',serif',c))>.01)miss.push(c);
  let rects;if(svg&&e.getBoundingClientRect)rects=[e.getBoundingClientRect()];else rects=[...r.getClientRects()];
  rects=rects.filter(q=>q.width>1&&q.height>1).map(q=>({x:q.left,y:q.top,w:q.width,h:q.height}));
  if(!rects.length)continue;
  let op=1;for(let x=e;x&&x.nodeType==1;x=x.parentElement)op*=+getComputedStyle(x).opacity;op*=svg?+s.fillOpacity:1;
  out.push({op,t:T,fs,fam:first.replace(/["']/g,''),miss,color:svg?(s.fill=='none'?s.stroke:s.fill):s.color,rects,big:fs*1,w:s.fontWeight,rot:/rotate|matrix/.test((e.getAttribute('transform')||'')+(e.closest('[transform]')?e.closest('[transform]').getAttribute('transform'):'')+(s.transform!='none'?s.transform:''))});
 }
 const ui=[...document.querySelectorAll('button,input,a[class*=btn],[class*=button],[class*=badge],[class*=pill],[class*=chip]')].filter(shown).map(e=>e.textContent.trim().slice(0,40)||e.className);
 const css=[...document.styleSheets].map(s=>{try{return [...s.cssRules].map(r=>r.cssText).join('\n')}catch(e){return ''}}).join('\n')+[...document.querySelectorAll('[style],svg')].map(e=>e.outerHTML).join('\n');
 const p=document.createElement('pre');p.id='__poster';p.textContent=btoa(unescape(encodeURIComponent(JSON.stringify({texts:out,ui,sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight,
  grad:(css.match(/(linear|radial|conic)-gradient\(|<(linear|radial)Gradient/g)||[]).length,glow:/text-shadow\s*:\s*(?!none)|drop-shadow\(|<feDropShadow/.test(css)}))));
 document.body.appendChild(p)},60))</script>"""

HIDE = "<style>text,tspan,textPath{fill:transparent!important;stroke:transparent!important}*{color:transparent!important;text-shadow:none!important}</style>"


def with_injection(src, snippet, fn):
    """Write a sibling copy of the page with a snippet in it (so relative files still load), use it, remove it."""
    text = open(src, encoding="utf-8").read()
    i = text.lower().rfind("</body>")
    i = len(text) if i < 0 else i
    if src.lower().endswith(".svg"):
        text, i = "<!doctype html><meta charset=utf-8><style>*{margin:0}svg{display:block}</style>" + text, None
    tmp = os.path.join(os.path.dirname(os.path.abspath(src)), ".poster-%s.html" % uuid.uuid4().hex[:8])
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(text + snippet if i is None else text[:i] + snippet + text[i:])
        return fn(tmp)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def rgb_of(css):
    m = re.match(r"rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[,/ ]+([\d.]+))?", css or "")
    return None if not m or (m.group(4) and float(m.group(4)) < .2) else tuple(int(float(m.group(i))) for i in (1, 2, 3))


def tight(q, fs):
    """Line box to the ink of capitals and x-height, roughly."""
    top = q["y"] + max(0, (q["h"] - fs) / 2) + fs * .16
    return q["x"], top, q["x"] + q["w"], top + fs * .74


def check_one(src, size):
    url_of(src)  # stops with a plain message if the file is missing
    d = {}

    def probe(tmp):
        dom = run(url_of(tmp), size, ["--dump-dom"])
        m = re.search(r'<pre id="__poster">([^<]+)</pre>', dom)
        if not m:
            sys.exit("poster.py: could not read the page " + src)
        import base64
        d.update(json.loads(base64.b64decode(m.group(1)).decode("utf-8")))
    with_injection(src, PROBE, probe)
    bare = os.path.join(tempfile.mkdtemp(prefix="poster-"), "bare.png")
    with_injection(src, HIDE, lambda tmp: shoot(tmp, bare, size))
    w, h, px = look.read_png(bare)
    shutil.rmtree(os.path.dirname(bare), ignore_errors=True)
    W, H = size
    short, faults, notes = min(W, H), [], []
    T = [t for t in d["texts"]]
    q = lambda t: "«%s»" % (t["t"][:34] + ("…" if len(t["t"]) > 34 else ""))
    boxes = []
    for i, t in enumerate(T):
        for r in t["rects"]:
            x0, y0, x1, y1 = tight(r, t["fs"])
            boxes.append((i, x0, y0, x1, y1))
            off = max(-x0, -y0, x1 - W, y1 - H)
            huge = t["fs"] > .28 * short
            if off > 2:
                (notes if huge else faults).append("%s runs %d px off the sheet%s" % (q(t), off, ": fine only as a deliberate crop that still reads" if huge else ""))
            else:
                near = min(x0, y0, W - x1, H - y1)
                if near < .025 * short:
                    faults.append("%s stops %d px from the edge: crop it on purpose or clear at least %d px" % (q(t), max(0, near), round(.05 * short)))
        if t["miss"]:
            faults.append("%s: %s has no %s, the browser swaps the font. Pick another: poster.py fonts \"%s\"" % (q(t), t["fam"], " ".join(t["miss"][:8]), t["t"][:40]))
        c = rgb_of(t["color"])
        layered = sum(o["t"] == t["t"] for o in T) > 1  # the same words drawn twice: an outline, a cut or a shadow
        if c and not layered:
            on = lambda g: tuple(round(x * t["op"] + y * (1 - t["op"])) for x, y in zip(c, g))
            worst, need = None, 3.0 if t["fs"] >= .032 * H or (t["fs"] >= .025 * H and int(float(t["w"])) >= 700) else 4.5
            seen = {}
            for r in t["rects"]:
                x0, y0, x1, y1 = tight(r, t["fs"])
                for a in range(13):
                    for b in range(5):
                        X, Y = int(x0 + (x1 - x0) * (a + .5) / 13), int(y0 + (y1 - y0) * (b + .5) / 5)
                        if 0 <= X < w and 0 <= Y < h:
                            k = (Y * w + X) * 3
                            g = tuple(px[k:k + 3]); seen[g] = seen.get(g, 0) + 1
            total = sum(seen.values())
            low = sum(n for g, n in seen.items() if color.contrast(on(g), g) < need)
            if total and low > .12 * total:
                g = min(seen, key=lambda g: color.contrast(on(g), g))
                faults.append("%s: contrast %.1f:1 on %d %% of its ground, needs %.1f:1" % (q(t), color.contrast(on(g), g), round(100 * low / total), need))
        if layered:
            notes.append("%s is drawn in layers: judge its contrast by eye" % q(t))
        if t["fs"] < .0145 * H:
            notes.append("%s is %.0f px, %.1f %% of the height: small for a poster, aim for 1.6 %% or more" % (q(t), t["fs"], 100 * t["fs"] / H))
    for a in range(len(boxes)):
        for b in range(a + 1, len(boxes)):
            i, ax0, ay0, ax1, ay1 = boxes[a]; j, bx0, by0, bx1, by1 = boxes[b]
            if i == j or T[i]["t"] == T[j]["t"] or T[i]["rot"] or T[j]["rot"]:
                continue
            ox, oy = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0)
            if ox > 2 and oy > 2 and ox * oy > .04 * min((ax1 - ax0) * (ay1 - ay0), (bx1 - bx0) * (by1 - by0)):
                faults.append("%s and %s overlap by %d × %d px" % (q(T[i]), q(T[j]), ox, oy))
    sizes = sorted({round(t["fs"]) for t in T}, reverse=True)
    merged = [s for k, s in enumerate(sizes) if not k or sizes[k - 1] / s > 1.06]
    fams = sorted({t["fam"] for t in T})
    if len(merged) > 4:
        notes.append("%d type sizes (%s): two or three are enough" % (len(merged), ", ".join(map(str, merged))))
    if len(fams) > 2:
        notes.append("%d families: %s" % (len(fams), ", ".join(fams)))
    if len(merged) > 1 and merged[0] / merged[1] < 1.6 and merged[0] < .2 * short:
        notes.append("the two largest sizes are %d and %d px: no clear first level in the type" % (merged[0], merged[1]))
    if d["ui"]:
        notes.append("interface parts on a poster (%s): remove" % ", ".join(d["ui"][:3]))
    if d["glow"]:
        notes.append("glow or drop shadow is used: remove unless the school asks for it")
    if d["grad"]:
        notes.append("%d gradient(s): flat colour is the default" % d["grad"])
    if d["sw"] > W + 2 or d["sh"] > H + 2:
        faults.append("the page is %d × %d px, larger than the sheet %d × %d" % (d["sw"], d["sh"], W, H))
    return list(dict.fromkeys(faults)), list(dict.fromkeys(notes)), merged, fams


def cmd_check(a):
    bad = False
    for f, (faults, notes, sizes, fams) in zip(a.files, each(lambda f: check_one(f, size_of(a.size)), a.files)):
        bad |= bool(faults)
        print("%s: %s" % (f, "%d fault(s)" % len(faults) if faults else "no mechanical faults"))
        for x in faults:
            print("  FAULT " + x)
        for x in notes:
            print("  look  " + x)
        print("  type  %s px; %s" % (", ".join(map(str, sizes)) or "none", ", ".join(fams) or "no live text"))
    sys.exit(1 if bad else 0)


def cmd_fonts(a):
    names = FONTS + [x.strip() for x in (a.also or "").split(",") if x.strip()]
    js = ("<script>const T=%s,F=%s,c=document.createElement('canvas').getContext('2d'),w=(f,t)=>{c.font=f;return c.measureText(t).width},"
          "S=[...new Set(T.replace(/\\s/g,''))],r=[];for(const f of F){const has=b=>S.every(x=>Math.abs(w(b+' 100px \"'+f+'\",monospace',x)-w(b+' 100px \"'+f+'\",serif',x))<.01);"
          "const L=w('700 100px \"'+f+'\",monospace','i')!=w('700 100px monospace','i')||w('700 100px \"'+f+'\",serif','W')!=w('700 100px serif','W');"
          "if(L)r.push([f,has('700')?(has('400')?'':'bold only'):(has('400')?'regular only':null),Math.round(w('700 100px \"'+f+'\"',T))])}"
          "document.title='x';const p=document.createElement('pre');p.id='__poster';p.textContent=btoa(unescape(encodeURIComponent(JSON.stringify(r))));document.documentElement.appendChild(p)</script>"
          % (json.dumps(a.text).replace("</", "<\\/"), json.dumps(names)))
    import base64
    tmpd = tempfile.mkdtemp(prefix="poster-"); tmp = os.path.join(tmpd, "fonts.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("<!doctype html><meta charset=utf-8><body>" + js)
    m = re.search(r'<pre id="__poster">([^<]+)</pre>', run(url_of(tmp), (900, 600), ["--dump-dom"]))
    shutil.rmtree(tmpd, ignore_errors=True)
    if not m:
        sys.exit("poster.py: could not test the fonts")
    rows = json.loads(base64.b64decode(m.group(1)).decode("utf-8"))
    good = [r for r in rows if r[1] is not None]
    print("Installed and complete for this text (bold width at 100 px, narrow to wide):")
    for f, only, wd in sorted(good, key=lambda r: r[2]):
        print(("  %-26s %5d  %s" % (f, wd, only)).rstrip())
    rest = [r[0] for r in rows if r[1] is None]
    if rest:
        print("Installed but missing letters: " + ", ".join(rest))
    print("System fonts differ between machines: deliver the PNG or PDF, or embed the font file.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    for name, fn in (("shot", cmd_shot), ("check", cmd_check)):
        c = s.add_parser(name); c.add_argument("files", nargs="+"); c.add_argument("--size", default="900x1200"); c.set_defaults(fn=fn)
        if name == "shot":
            c.add_argument("--scale", type=float, default=1)
    c = s.add_parser("sheet"); c.add_argument("files", nargs="+"); c.add_argument("-o", "--output", default="sheet.png")
    c.add_argument("--thumb", type=float, default=14); c.set_defaults(fn=cmd_sheet)
    c = s.add_parser("zoom"); c.add_argument("file")
    for v in "xywh":
        c.add_argument(v, type=int)
    c.add_argument("--size", default="900x1200"); c.set_defaults(fn=cmd_zoom)
    c = s.add_parser("fonts"); c.add_argument("text"); c.add_argument("--also"); c.set_defaults(fn=cmd_fonts)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
