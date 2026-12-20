"""Instagram: the wardrobe post as a standalone carousel (12 Dec 2026). "I have nothing to wear."
Run: python3 -I build_w.py [1 2 3 5 6 7] [data]     (Google Chrome + network for fonts)

Seven slides. 4 is the moving one (a video slide in the post, live in the prototype):
  1 cover: the painted wardrobe, full                      5 the same wardrobe, only the regulars in colour
  2 the notebook spread, by hand                           6 three small truths, in her symbols
  3 how to read one symbol (four rules)                    7 the question back
  4 the symbols leave their shelves and hang by how often she wears them
Every count comes from dear-data/redraw/draw_09_closet.py (my reading of her page; she must confirm 180 / 42 / 24)."""
import colorsys, json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
C2 = os.path.abspath(os.path.join(HERE, "..", "carousel-2-capture-develop-frame"))
sys.path.insert(0, C2)
import build_c2 as B
from doodle import Doodle, INK
WR, SYM = B.WR, B.SYM
W, H, HEAD, GREY, HONEY = B.W, B.H, B.HEAD, B.GREY, B.HONEY
ROWS, TYPES, SHELF, EMPTY, SIZES = SYM["ROWS"], SYM["TYPES"], SYM["SHELF"], SYM["EMPTY"], SYM["SIZES"]
ITEMS = [(r[0], r[1], c, t, n) for r in ROWS for (c, t, n) in r[5]]
TOTAL = len(ITEMS)
BY = [sum(1 for i in ITEMS if i[4] == k) for k in range(4)]            # untouched, rarely, occasional, regulars
WARD = (62, 440, 956, 846)                                               # the wardrobe's place on a slide (same on 1, 4 and 5)

def head(eyebrow, title, sub, sub_top=238, color=HEAD):
    return ('<div class="abs eyebrow">%s</div><div class="abs h" style="color:%s">%s</div><div class="abs sub" style="top:%dpx;color:%s">%s</div>'
            % (eyebrow, color, title, sub_top, GREY, sub))

def hl(t):
    return '<span class="hl" style="--c:rgba(244,213,72,.8)">%s</span>' % t

# ---------------------------------------------------------------- 1 cover
def s1():
    WR.KEEP = None
    body = WR.wardrobe(*WARD, wall="full")
    return B.page("#FFFFFF", [B.paint(body)], head("My wardrobe, in data", "&ldquo;I have %s to wear.&rdquo;" % hl("nothing"),
                  "I said it so often, I decided to prove it."))

# ---------------------------------------------------------------- 2 the notebook, 3 how to read (drawings as approved, new words)
def swap(html, eyebrow, title, sub):
    a = html.index('<div class="abs eyebrow">'); b = html.index("</div></body>")
    return html[:a] + head(eyebrow, title, sub) + html[b:]

def s2():
    return swap(B.s2(), "So I counted", "I drew every piece I own.", "Two notebook pages. One symbol for every piece.")

def s3():
    return swap(B.s3(), "How to read one", "Every shape is one piece.", "Each one says four things. Take this yellow gown.")

# ---------------------------------------------------------------- 5 the wardrobe she actually wears
def s5():
    WR.KEEP = lambda it: it[2] == 3
    body = WR.wardrobe(*WARD, wall="full")
    WR.KEEP = None
    return B.page("#FFFFFF", [B.paint(body)], head("The answer", "This is the wardrobe<br>I %s wear." % hl("actually"),
                  "%d regulars. The other %d mostly wait." % (BY[3], TOTAL - BY[3]), sub_top=304))

# ---------------------------------------------------------------- 6 three small truths
def pick(gtype, colour="any"):
    return [(c, t, n) for (_s, _z, c, t, n) in ITEMS if t in gtype and (colour == "any" or c == colour)]

def s6():
    d = Doodle(W, H, seed=61, wobble=2.4)
    rows = [("every plazo I own is a regular", pick(("plazo",))),
            ("four jumpsuits, three never worn", pick(("sjump", "ljump"))),
            ("three black jackets, zero outings", pick(("jacket",), SYM["K"]))]
    y = 480
    for k, (text, items) in enumerate(rows):
        n = len(items); gap = 118; x0 = W / 2.0 - gap * (n - 1) / 2.0
        for i, (c, t, lv) in enumerate(items):
            B.sym(d, x0 + i * gap, y, c, t, lv, 38)
        d.text(W / 2.0, y + 166, text, size=36, color=HEAD, weight=500)
        if k < 2:
            d.line([(360, y + 214), (720, y + 214)], stroke="#D8D2C7", sw=2, dash="3 9")
        y += 290
    return B.page("#FFFFFF", [B.layer(d, "a")], head("What the leaves said", "Three small truths.", "More leaves, more wear. No leaves, never worn."))

# ---------------------------------------------------------------- 7 the question back
def s7():
    d = Doodle(W, H, seed=71, wobble=2.6)
    cx, cy, r = W / 2.0, 660, 168
    d.circle(cx, cy, r, stroke="#FFFFFF", sw=17, dash="36 24")
    d.circle(cx, cy, r + 16, stroke=INK, sw=3)
    d.circle(cx, cy, r - 16, stroke=INK, sw=3)
    d.text(cx, cy + 50, "?", size=170, color=INK, weight=600)
    d.line([(cx, cy + r + 16), (cx, cy + r + 120)], stroke=INK, sw=3, dash="6 12")         # a stem with no leaves yet
    d.text(cx, 1040, "the one you own and never wear", size=40, color=INK, weight=500)
    d.text(cx, 1096, "tell me in the comments", size=32, color="#5A4520")
    html = ('<div class="abs eyebrow" style="color:#FFFFFF">Your turn</div><div class="abs h" style="color:%s">Which piece of yours<br>has no leaves?</div>' % INK)
    return B.page(HONEY, [B.layer(d, "a")], html)

# ---------------------------------------------------------------- 7, three endings to choose from (13 Dec): the joke is on me
ASK = "send this to someone who says it too"

def eyes(d, cx, cy, s, look=-1):
    """Two half-closed eyes across a symbol, pupils pushed to one side: the side-eye."""
    ex, rx, ry = s * .40, s * .34, s * .40
    for sx in (-1, 1):
        x = cx + sx * ex
        pts = [(x - rx, cy)] + [(x + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(160, 10, -20)] + [(x + rx, cy)]
        d.poly(pts, fill="#FFFFFF", stroke=INK, sw=max(2.4, s * .06), solid=True)
        d.circle(x + look * rx * .42, cy + ry * .36, s * .125, fill=INK, stroke=INK, sw=1, solid=True)
    d.line([(cx - ex - rx - s * .07, cy), (cx + ex + rx + s * .07, cy)], stroke=INK, sw=max(4, s * .13))     # one heavy lid across both

def s7a():
    d = Doodle(W, H, seed=72, wobble=2.2)
    e = Doodle(W, H, seed=75, wobble=1.2)                                                                # the eyes sit on their own layer, over the patterns
    never = [(c, t, n) for (_s, _z, c, t, n) in ITEMS if n == 0]
    order = sorted(never, key=lambda it: (FAM_ORDER.index(TYPES[it[1]][0]), hue_key(it[0])))
    cols, gx, gy, s = 6, 156, 192, 52
    x0, y0 = W / 2.0 - gx * (cols - 1) / 2.0, 446
    for k, (c, t, n) in enumerate(order):
        x, y = x0 + (k % cols) * gx, y0 + (k // cols) * gy
        B.sym(d, x, y, c, t, n, s)
        eyes(e, x, y + (s * .26 if TYPES[t][0] == "triangle" else -s * .04), s)
    d.text(W / 2.0, 1232, ASK, size=38, color=HEAD, weight=500)
    return B.page("#FFFFFF", [B.layer(d, "a"), B.layer(e, "b")], head("Meanwhile", "&ldquo;I have %s to wear.&rdquo;" % hl("nothing"),
                  "The %d pieces I have never worn, every time I say it:" % len(never)))

def s7d():
    """7, final (13 Dec): the cover quote corrected by hand, and the 24 never-worn pieces giving her the side-eye."""
    d = Doodle(W, H, seed=72, wobble=2.2)
    e = Doodle(W, H, seed=75, wobble=1.2)
    never = [(c, t, n) for (_s, _z, c, t, n) in ITEMS if n == 0]
    order = sorted(never, key=lambda it: (FAM_ORDER.index(TYPES[it[1]][0]), hue_key(it[0])))
    cols, gx, gy, s = 6, 156, 156, 47
    x0, y0 = W / 2.0 - gx * (cols - 1) / 2.0, 634
    for k, (c, t, n) in enumerate(order):
        x, y = x0 + (k % cols) * gx, y0 + (k // cols) * gy
        B.sym(d, x, y, c, t, n, s)
        eyes(e, x, y + (s * .26 if TYPES[t][0] == "triangle" else -s * .04), s)
    d.text(W / 2.0, 1250, "the %d I have never worn, watching me say it" % len(never), size=34, color=GREY, weight=500)
    strike = ('<svg viewBox="0 0 100 20" preserveAspectRatio="none" style="position:absolute;left:-4%;top:42%;width:108%;height:30%;overflow:visible">'
              '<path d="M0 13 C16 6,30 15,48 9 S82 6,100 10" fill="none" stroke="#F3B146" stroke-width="14" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')
    html = ('<div class="abs eyebrow">Correction</div>'
            '<div class="abs" style="left:80px;top:262px;font:600 106px/1.1 \'DynaPuff\',sans-serif;color:%s;white-space:nowrap">&ldquo;I have '
            '<span style="position:relative;display:inline-block">nothing%s'
            '<span style="position:absolute;left:50%%;bottom:97%%;transform:translateX(-50%%) rotate(-4deg);white-space:nowrap;font:600 62px/1 %s;color:#DE9426">180 things</span></span>'
            '<br>to wear.&rdquo;</div>' % (HEAD, strike, B.HAND))
    return B.page("#FFFFFF", [B.layer(d, "a"), B.layer(e, "b")], html)

def s7b():
    d = Doodle(W, H, seed=73, wobble=2.4)
    d.text(W / 2.0, 1232, ASK, size=38, color=INK, weight=500)
    strike = ('<svg viewBox="0 0 100 20" preserveAspectRatio="none" style="position:absolute;left:-3%;top:40%;width:106%;height:34%;overflow:visible">'
              '<path d="M0 13 C16 5,30 16,48 9 S82 5,100 11" fill="none" stroke="#FFFFFF" stroke-width="13" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')
    html = ('<div class="abs eyebrow" style="color:#FFFFFF">Correction</div>'
            '<div class="abs" style="left:80px;top:330px;font:600 128px/1.12 \'DynaPuff\',sans-serif;color:%s">&ldquo;I have<br>'
            '<span style="position:relative;display:inline-block">nothing%s'
            '<span style="position:absolute;left:104%%;top:8%%;white-space:nowrap;font:500 64px/1 %s;color:%s;transform:rotate(-5deg)">180 things</span></span><br>to wear.&rdquo;</div>'
            '<div class="abs" style="left:84px;top:842px;font:500 46px/1.3 %s;color:%s">Turns out I was the liar.<br>Sorry, wardrobe.</div>'
            '<div class="abs" style="left:84px;top:1010px;font:400 30px/1.4 \'Sora\',sans-serif;color:#5A4520">%d pieces. %d on repeat. %d never worn.</div>'
            % (INK, strike, B.HAND, INK, B.HAND, INK, TOTAL, BY[3], BY[0]))
    return B.page(HONEY, [B.layer(d, "a")], html)

def s7c():
    d = Doodle(W, H, seed=74, wobble=2.4)
    d.text(W / 2.0, 1262, ASK, size=38, color=INK, weight=500)
    row = lambda a, b, bold=False: ('<div style="display:flex;align-items:baseline;%s"><span>%s</span><span style="flex:1;border-bottom:3px dotted #B9B2A6;margin:0 12px 8px"></span><span>%s</span></div>'
                                    % ("font-weight:700" if bold else "", a, b))
    rule = '<div style="border-top:3px dashed #2A2622;margin:16px 0"></div>'
    bars = "".join('<span style="display:inline-block;width:%dpx;height:50px;background:#2A2622;margin-right:%dpx"></span>' % (w, g)
                   for w, g in zip([4, 2, 7, 3, 2, 6, 3, 8, 2, 4, 3, 7, 2, 5, 3, 2, 8, 4, 2, 6, 3, 5, 2, 7, 4, 3, 6, 2, 4, 8], [5, 4, 3, 6, 4, 3, 5, 3, 6, 4, 3, 5, 4, 3, 6, 4, 3, 5, 4, 3, 6, 3, 5, 4, 3, 6, 4, 3, 5, 0]))
    zig = ",".join("%s%% %s" % (round(100 - i * 100 / 24.0, 2), "100%" if i % 2 == 0 else "calc(100% - 20px)") for i in range(25))
    receipt = ('<div class="abs" style="left:190px;top:296px;width:700px;padding:44px 54px 66px;background:#FFFDF8;color:#2A2622;font:400 33px/1.5 \'JetBrains Mono\',monospace;'
               'transform:rotate(-2.2deg);filter:drop-shadow(0 14px 16px rgba(60,40,5,.28));clip-path:polygon(0 0,100%% 0,%s)">'
               '<div style="text-align:center;font-weight:700;font-size:38px;letter-spacing:.06em">MY WARDROBE</div>'
               '<div style="text-align:center;font-size:25px;color:#6B645B">counted by hand, one symbol each</div>%s%s%s%s%s%s%s%s%s'
               '<div style="text-align:center;margin-top:6px">&ldquo;I have nothing to wear&rdquo;</div>'
               '<div style="text-align:center;font-weight:700;font-size:40px;letter-spacing:.08em;margin-top:4px">CLAIM DECLINED</div>'
               '<div style="text-align:center;margin-top:20px;line-height:0">%s</div></div>'
               % (zig, rule, row("PIECES OWNED", TOTAL, True), row("REGULARS", BY[3]), row("NOW AND THEN", BY[2]), row("RARELY", BY[1]), row("NEVER WORN", BY[0]),
                  rule, row("EXCUSES LEFT", 0, True), rule, bars))
    html = ('<div class="abs eyebrow" style="color:#FFFFFF">The bill</div><div class="abs h" style="color:%s">The receipt is in.</div>' % INK) + receipt
    return B.page(HONEY, [B.layer(d, "a")], html)

# ---------------------------------------------------------------- 4 the moving slide: data for the browser
def hue_key(c):
    if c is None: return (0, 0, 0)
    if c == SYM["K"]: return (9, 0, 0)
    if c in (SYM["GY"], SYM["SL"]): return (8, 0, 0)
    r, g, b = [int(c[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b); h *= 360
    band = 1 if (h < 20 or h >= 330) else 2 if h < 45 else 3 if h < 70 else 4 if h < 170 else 5 if h < 260 else 6
    return (band, round(h), -round(v, 2))

FAM_ORDER = ["circle", "square", "triangle", "diamond", "dome"]
def snippets():
    """Every garment as its own little drawing around (0, 0), plus where it sits on the notebook page."""
    out = []
    for shelf, size, y, xa, xb, items in ROWS:
        for i, (c, t, n) in enumerate(items):
            dd = Doodle(10, 10); SYM["d"] = dd
            SYM["symbol"](0, 0, c, t, n, size)
            out.append(dict(g="".join(dd.inks), px=xa + (xb - xa) * i / (len(items) - 1.0), py=y, s=SIZES[size]["s"], lv=n, t=t,
                            fam=TYPES[t][0], hk=hue_key(c), c=c or "#FFFFFF"))
    return out

def hang_layout(sy, groups, per_row, cw, ch, size, x0, x1, top):
    """Groups hang side by side from one rail: each a block of `per_row` columns. Returns positions and the label anchors."""
    n = len(groups); bw = per_row * cw; gap = (x1 - x0 - n * bw) / (n - 1.0) if n > 1 else 0
    pos, labels = {}, []
    for gi, (label, idx) in enumerate(groups):
        bx = x0 + gi * (bw + gap)
        for k, i in enumerate(idx):
            pos[i] = (bx + (k % per_row + .5) * cw, top + (k // per_row) * ch + size, size / float(sy[i]["s"]))
        labels.append(dict(x=bx + bw / 2.0, n=len(idx), label=label, bx=bx, bw=bw))
    return pos, labels

def data():
    sy = snippets()
    X0, Y0, WW, HH = WARD
    mx = lambda x: X0 + (x - 45) / 1910.0 * WW
    my = lambda y: Y0 + (y - 45) / 910.0 * HH
    K = .55
    shelf = dict((i, (mx(s["px"]), my(s["py"]) - 6, K)) for i, s in enumerate(sy))
    boxes = [[round(mx(a), 1), round(my(b), 1), round(mx(c), 1), round(my(d), 1)] for a, b, c, d in list(SHELF.values())]
    empty = [[round(mx(a), 1), round(my(b), 1), round(mx(c), 1), round(my(d), 1)] for a, b, c, d in EMPTY]
    cab = [[round(mx(a), 1), round(my(b), 1), round(mx(c), 1), round(my(d), 1)] for a, b, c, d in SYM["CABINETS"]]
    order = lambda idx: sorted(idx, key=lambda i: (FAM_ORDER.index(sy[i]["fam"]), sy[i]["hk"]))
    wear = [(lab, order([i for i, s in enumerate(sy) if s["lv"] == k])) for k, lab in enumerate(["untouched", "rarely", "now and then", "regulars"])]
    wpos, wlab = hang_layout(sy, wear, 5, 38, 55, 14.5, 84, 996, 452)
    kinds = [("tops", "circle"), ("bottoms", "square"), ("dresses", "triangle"), ("ethnic wear", "diamond"), ("scarves", "dome")]
    kind = [(lab, sorted([i for i, s in enumerate(sy) if s["fam"] == f], key=lambda i: (-sy[i]["lv"], sy[i]["hk"]))) for lab, f in kinds]
    kpos, klab = hang_layout(sy, kind, 6, 30, 49, 11.5, 70, 1010, 452)
    cols = {}
    for i, s in enumerate(sy):
        cols.setdefault(s["hk"][0], []).append(i)
    col = [("", sorted(cols[b], key=lambda i: (sy[i]["hk"], -sy[i]["lv"]))) for b in sorted(cols, key=lambda b: -len(cols[b]))]
    cpos, clab = hang_layout(sy, col, 3, 36, 51, 12.5, 70, 1010, 452)
    P = lambda pos: [[round(pos[i][0], 1), round(pos[i][1], 1), round(pos[i][2], 3)] for i in range(len(sy))]
    return dict(n=TOTAL, by=BY, sym=[dict(g=s["g"], lv=s["lv"], c=s["c"]) for s in sy], boxes=boxes, empty=empty, cab=cab,
                states=dict(shelf=dict(pos=P(shelf), labels=[]), wear=dict(pos=P(wpos), labels=wlab), kind=dict(pos=P(kpos), labels=klab),
                            colour=dict(pos=P(cpos), labels=clab)))

SLIDES = {"1": ("1-cover", s1), "2": ("2-by-hand", s2), "3": ("3-how-to-read", s3), "5": ("5-regulars", s5), "6": ("6-small-truths", s6), "7": ("7-correction", s7d), "8": ("8-receipt", s7c), "7old": ("options/7-your-turn-old", s7),
          "7a": ("options/7a-side-eye", s7a), "7b": ("options/7b-correction", s7b), "7c": ("options/7c-receipt", s7c)}
if __name__ == "__main__":
    args = sys.argv[1:] or ["1", "2", "3", "5", "6", "7", "8", "data"]
    os.makedirs(os.path.join(HERE, "options"), exist_ok=True)
    print("pieces", TOTAL, "untouched / rarely / occasional / regulars", BY)
    for k in args:
        if k == "data":
            os.makedirs(os.path.join(HERE, "prototype"), exist_ok=True)
            open(os.path.join(HERE, "prototype", "data.js"), "w").write("window.WARDROBE=" + json.dumps(data(), separators=(",", ":")) + ";")
            print("wrote prototype/data.js"); continue
        name, fn = SLIDES[k]
        html = os.path.join(HERE, "slide-%s.html" % k)
        open(html, "w").write(fn())
        assert "—" not in open(html).read()
        subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=8000",
                        "--run-all-compositor-stages-before-draw", "--window-size=%d,%d" % (W, H), "--screenshot=" + os.path.join(HERE, name + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
        print("wrote", name + ".png")
