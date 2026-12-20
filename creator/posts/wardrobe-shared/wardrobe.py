"""Watercolour wardrobe for Instagram post 2 (26 Nov 2026).
The almirah is painted from the same data as the notebook page: the shelves come from SHELF / EMPTY and every garment from ROWS
in dear-data/redraw/draw_09_closet.py, so each painted piece has its real colour and sits on its real shelf.
Look: loose ink line over transparent washes (svg filters: wobbly edge, pigment pooling at the rim, grain)."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GQ = os.path.abspath(os.path.join(HERE, "..", ".."))
RED = os.path.join(GQ, "dear-data", "redraw")
sys.path.insert(0, RED)
_src = open(os.path.join(RED, "draw_09_closet.py")).read()
DATA = {}
exec(_src.split("# ---- sizes")[0], DATA)                     # W, K, GY, SL, AU, TYPES, SHELF, EMPTY, ROWS
SHELF, EMPTY, ROWS, TYPES = DATA["SHELF"], DATA["EMPTY"], DATA["ROWS"], DATA["TYPES"]
TOTAL = sum(len(r[5]) for r in ROWS)
KEEP = None                             # optional predicate on (colour, type, leaf pairs): pieces that fail it are drawn as ghosts

SEPIA = "#33271F"
DEEP, LIGHT_ = "#7A4F26", "#FFFDF6"      # the dark and the light of the wood
CAST = "#6E5F54"                        # shadow that clothes and boards throw on the back panel
WOOD, WOOD2, PANEL, SHADE = "#DDAE72", "#E8C596", "#FCF8F0", "#9A8672"

def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")

FILTERS = """
<filter id="wc" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="3" seed="4" result="warp"/>
 <feDisplacementMap in="SourceGraphic" in2="warp" scale="5" xChannelSelector="R" yChannelSelector="G" result="shape"/>
 <feGaussianBlur in="shape" stdDeviation="0.55" result="soft"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed="11" result="blot"/>
 <feColorMatrix in="blot" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.5 0 0 0 0.02" result="blotA"/>
 <feComposite in="soft" in2="blotA" operator="in" result="body"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="1" seed="2" result="grain"/>
 <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0.7 0 0 0.6" result="grainA"/>
 <feComposite in="body" in2="grainA" operator="in" result="body2"/>
 <feMorphology in="soft" operator="erode" radius="1.3" result="core"/>
 <feGaussianBlur in="core" stdDeviation="1.1" result="coreB"/>
 <feComposite in="soft" in2="coreB" operator="out" result="rim"/>
 <feColorMatrix in="rim" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.75 0" result="rim2"/>
 <feMerge><feMergeNode in="body2"/><feMergeNode in="rim2"/></feMerge>
</filter>
<filter id="wcl" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="7" result="warp"/>
 <feDisplacementMap in="SourceGraphic" in2="warp" scale="26" xChannelSelector="R" yChannelSelector="G" result="shape"/>
 <feGaussianBlur in="shape" stdDeviation="1.2" result="soft"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="23" result="blot"/>
 <feColorMatrix in="blot" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.7 0 0 0 -0.1" result="blotA"/>
 <feComposite in="soft" in2="blotA" operator="in" result="body"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="1" seed="5" result="grain"/>
 <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0.6 0 0 0.66" result="grainA"/>
 <feComposite in="body" in2="grainA" operator="in" result="body2"/>
 <feMorphology in="soft" operator="erode" radius="3" result="core"/>
 <feGaussianBlur in="core" stdDeviation="2.4" result="coreB"/>
 <feComposite in="soft" in2="coreB" operator="out" result="rim"/>
 <feColorMatrix in="rim" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.6 0" result="rim2"/>
 <feMerge><feMergeNode in="body2"/><feMergeNode in="rim2"/></feMerge>
</filter>
<filter id="wcm" x="-12%" y="-12%" width="124%" height="124%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="3" seed="14" result="warp"/>
 <feDisplacementMap in="SourceGraphic" in2="warp" scale="9" xChannelSelector="R" yChannelSelector="G" result="shape"/>
 <feGaussianBlur in="shape" stdDeviation="0.8" result="soft"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="3" seed="31" result="blot"/>
 <feColorMatrix in="blot" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 0" result="blotA"/>
 <feComposite in="soft" in2="blotA" operator="in" result="body"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="1" seed="6" result="grain"/>
 <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0.6 0 0 0.66" result="grainA"/>
 <feComposite in="body" in2="grainA" operator="in" result="body2"/>
 <feMorphology in="soft" operator="erode" radius="2.2" result="core"/>
 <feGaussianBlur in="core" stdDeviation="1.8" result="coreB"/>
 <feComposite in="soft" in2="coreB" operator="out" result="rim"/>
 <feColorMatrix in="rim" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.7 0" result="rim2"/>
 <feMerge><feMergeNode in="body2"/><feMergeNode in="rim2"/></feMerge>
</filter>
<filter id="wink" x="-5%" y="-5%" width="110%" height="110%">
 <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="9" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G"/>
</filter>"""


class Paint:
    """Collects washes (below) and ink lines (above). k scales filter-independent sizes for big hero pieces."""
    def __init__(self, seed=3):
        self.r = random.Random(seed)
        self.w, self.i = [], []
        self.mute = False                                             # True while a ghost garment is drawn: paper and a faint line, no colour

    def wash(self, d, c, op=.8, big=False, mult=True, rule=None, flt=None):
        if self.mute:
            if c != "#FFFDF8":
                return
            op = .9
        self.w.append('<path d="%s" fill="%s" fill-opacity="%s"%s filter="url(#%s)"%s/>' % (
            d, c, op, ' fill-rule="%s"' % rule if rule else "", flt or ("wcl" if big else "wc"), ' style="mix-blend-mode:multiply"' if mult else ""))

    def ink(self, d, sw=1.4, c=SEPIA, op=.88, top=True):
        if self.mute:
            op, c = op * .42, "#8C8279"
        s = '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linecap="round" stroke-linejoin="round"/>' % (d, c, f(sw * 1.4), min(1, op + .1))
        (self.i if top else self.w).append(s)

    def light(self, d, op=.5, flt="wc"):
        """A lifted highlight: paper showing through the paint."""
        if self.mute:
            return
        self.w.append('<path d="%s" fill="%s" fill-opacity="%s" filter="url(#%s)"/>' % (d, LIGHT_, op, flt))

    def j(self, a=1.0):
        return self.r.uniform(-a, a)

    def body(self):
        return '<g>%s</g><g filter="url(#wink)">%s</g>' % ("".join(self.w), "".join(self.i))


def poly(pts, closed=True):
    return "M" + " L".join("%s %s" % (f(x), f(y)) for x, y in pts) + (" Z" if closed else "")

def soft(pts, closed=True, t=.5):
    """Smooth curve through pts (Catmull-Rom to cubic Bezier)."""
    n = len(pts)
    def P(i):
        return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = "M%s %s" % (f(pts[0][0]), f(pts[0][1]))
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += " C%s %s %s %s %s %s" % (f(c1[0]), f(c1[1]), f(c2[0]), f(c2[1]), f(p2[0]), f(p2[1]))
    return d + (" Z" if closed else "")

def rr(x, y, w, h, r):
    r = min(r, w / 2.0, h / 2.0)
    return ("M%s %s H%s Q%s %s %s %s V%s Q%s %s %s %s H%s Q%s %s %s %s V%s Q%s %s %s %s Z" % (
        f(x + r), f(y), f(x + w - r), f(x + w), f(y), f(x + w), f(y + r), f(y + h - r), f(x + w), f(y + h), f(x + w - r), f(y + h),
        f(x + r), f(x), f(y + h), f(x), f(y + h - r), f(y + r), f(x), f(y), f(x + r), f(y)))

def loose_rect(p, x, y, w, h, sw=1.4, over=4, op=.88):
    """Four separate ink strokes that overshoot the corners a little, like a quick hand."""
    for (a, b) in [((x - p.r.uniform(0, over), y + p.j()), (x + w + p.r.uniform(0, over), y + p.j())),
                   ((x + w + p.j(), y - p.r.uniform(0, over)), (x + w + p.j(), y + h + p.r.uniform(0, over))),
                   ((x + w + p.r.uniform(0, over), y + h + p.j()), (x - p.r.uniform(0, over), y + h + p.j())),
                   ((x + p.j(), y + h + p.r.uniform(0, over)), (x + p.j(), y - p.r.uniform(0, over)))]:
        p.ink(poly([a, b], False), sw=sw, op=op)

def tint(c):
    """Garment colour -> paint. White stays paper; the black pencil becomes a soft Payne's grey."""
    if c is None:
        return None
    return {"#403E3D": "#3A3F4B", "#787573": "#8A8B8F", "#6C747B": "#67737F", "#463E5A": "#40395A"}.get(c, c)

# ---------------------------------------------------------------- garments on hangers, seen from the front of a packed rail
HANG = {  # type: (width at shoulder, width at hem, length, kind)
    "jacket": (19, 19, 170, "coat"), "ldress": (13, 27, 286, "dress"), "sdress": (13, 24, 204, "dress"),
    "ljump": (14, 17, 292, "jump"), "sjump": (14, 17, 190, "jump"), "escarf": (5, 6, 226, "scarf"), "wscarf": (5, 6, 206, "scarf"),
    "tshirt": (17, 15, 138, "coat"), "shrug": (15, 13, 178, "coat"), "crop": (16, 14, 92, "coat")}

def hang(p, cx, rail, colour, gtype, scale=1.0):
    wt, wb, L, kind = HANG[gtype]
    wt, wb, L = wt * scale, wb * scale, L * (1 + p.j(.07))
    y = rail + 15
    c = tint(colour)
    if kind == "scarf":
        pts = [(cx - wt, y - 2), (cx + wt, y - 2), (cx + wt + 1, y + L), (cx + 1, y + L + 4), (cx, y + L * .82), (cx - wt, y + L * .8)]
    elif kind == "jump":
        pts = [(cx, y - 1), (cx + wt / 2 + 1, y + 5), (cx + wb / 2 + 1, y + L), (cx + 1.5, y + L), (cx, y + L * .62), (cx - 1.5, y + L), (cx - wb / 2 - 1, y + L), (cx - wt / 2 - 1, y + 5)]
    elif kind == "coat":                                                 # a sleeve falls from each shoulder, then the body hangs straight
        sl = min(L * .5, 62)
        pts = [(cx, y - 1), (cx + wt / 2 + 1, y + 6), (cx + wt / 2 + 2, y + sl), (cx + wb / 2 - 1.5, y + sl + 3), (cx + wb / 2 - 1.5 + p.j(.6), y + L + p.j(2)),
               (cx - wb / 2 + 1.5 + p.j(.6), y + L + p.j(2)), (cx - wb / 2 + 1.5, y + sl + 3), (cx - wt / 2 - 2, y + sl), (cx - wt / 2 - 1, y + 6)]
    else:
        pts = [(cx, y - 1), (cx + wt / 2 + 1, y + 6), (cx + wt * .36, y + L * .2), (cx + (wt + wb) / 4 + p.j(.6), y + L * .55), (cx + wb / 2 + p.j(1), y + L + p.j(3)),
               (cx + wb * .2, y + L + 3 + p.j(1.5)), (cx - wb * .2, y + L + p.j(1.5)), (cx - wb / 2 + p.j(1), y + L + p.j(3)), (cx - (wt + wb) / 4 + p.j(.6), y + L * .55),
               (cx - wt * .36, y + L * .2), (cx - wt / 2 - 1, y + 6)]
    d = soft(pts, t=.35)
    if c is None:
        p.wash(d, "#FFFDF8", op=.96, mult=False)
        p.wash(soft([(cx + 1, y + 8), (cx + wb / 2, y + L * .55), (cx + wb / 2, y + L), (cx + 1, y + L)], t=.3), "#B9C2CC", op=.4)
        p.ink(d, sw=1.0, op=.6, top=False)
    else:
        p.wash(d, "#FFFDF8", op=.9, mult=False)                          # paper under the paint, so the piece behind does not show through
        p.wash(d, c, op=.86)
        if kind != "scarf":                                              # the far side in shade, a light streak down the near side
            p.wash(soft([(cx + 1.5, y + L * .16), (cx + wb / 2 - 1, y + L * .6), (cx + wb / 2 - 1, y + L - 3), (cx + 1.5, y + L - 3)], t=.3), c, op=.55)
            p.wash(soft([(cx + wt * .2, y + L * .5), (cx + wb / 2 - 1, y + L * .7), (cx + wb / 2 - 1, y + L - 3), (cx + wb * .2, y + L - 3)], t=.3), "#3A3F4B", op=.14)
            p.light(soft([(cx - wt * .3, y + 14), (cx - wt * .12, y + 14), (cx - wb * .2, y + L * .7), (cx - wb * .36, y + L * .7)], t=.3), op=.34)
        p.ink(d, sw=.8, op=.38, top=False)
        if kind == "coat" and gtype == "jacket":
            p.ink(poly([(cx, y + 6), (cx + p.j(.6), y + L - 6)], False), sw=.9, op=.45)
    # the hanger: a hook over the rail and two short shoulders
    p.ink("M%s %s L%s %s Q%s %s %s %s" % (f(cx), f(y), f(cx), f(rail - 3), f(cx + 4), f(rail - 8), f(cx + 5), f(rail - 2)), sw=1.1, op=.8, top=False)
    p.ink(poly([(cx - wt / 2 - 2, y + 6), (cx, y - 1), (cx + wt / 2 + 2, y + 6)], False), sw=1.1, op=.8, top=False)

def rail_section(p, box, items, scale=1.0):
    x0, y0, x1, y1 = box
    rail = y0 + 22
    p.ink(poly([(x0 + 4, rail - 2 + p.j(.5)), (x1 - 4, rail - 2 + p.j(.5))], False), sw=1.6)
    p.ink(poly([(x0 + 4, rail + 2 + p.j(.5)), (x1 - 4, rail + 2 + p.j(.5))], False), sw=1.1, op=.7)
    n = len(items); pad = 20
    xs = [x0 + pad + (x1 - x0 - 2 * pad) * (i + .5) / n for i in range(n)]
    low = [(xs[i] + 9, rail + 15 + HANG[items[i][1]][2] + 9) for i in range(0, n, 3)]                # the shadow follows the hems, a little to the right
    p.wash(soft([(x0 + 18, rail + 8), (min(x1 - 6, xs[-1] + 18), rail + 8)] + low[::-1], t=.3), CAST, op=.17)
    for i, (colour, gtype, _lv) in enumerate(items):
        cx = x0 + pad + (x1 - x0 - 2 * pad) * (i + .5) / n + p.j(1.2)
        p.mute = bool(KEEP) and not KEEP((colour, gtype, _lv))
        hang(p, cx, rail, colour, gtype, scale)
        p.mute = False

# ---------------------------------------------------------------- folded garments in piles
def folded(p, x, y, w, h, colour, trim=False):
    c = tint(colour)
    d = rr(x, y, w, h, min(h * .34, 8))
    if p.mute:                                                           # a ghost piece: bare paper, so the shadow behind does not show through
        p.wash(d, "#FFFDF8", op=.9, mult=False)
    if c is None:
        p.wash(d, "#FFFDF8", op=.96, mult=False)
        p.wash(rr(x + 2, y + h * .55, w - 4, h * .45, h * .2), "#B9C2CC", op=.42)
    else:
        p.wash(d, c, op=.84)
        p.wash(rr(x + 1.5, y + h * .5, w - 3, h * .5, min(h * .3, 7)), c, op=.5)
        p.wash(rr(x + w * .62, y + h * .5, w * .38 - 1.5, h * .5, min(h * .3, 7)), "#3A3F4B", op=.16)
        p.light(rr(x + w * .12, y + h * .14, w * .46, max(2.2, h * .16), 2), op=.42)
    p.ink(d, sw=.95, op=.62, top=False)
    p.ink(poly([(x + w * .1, y + h * .52 + p.j(.4)), (x + w * (.78 + p.j(.1)), y + h * .5 + p.j(.4))], False), sw=.8, op=.42, top=False)
    if trim:                                                             # heavy wedding wear: a line of gold along the fold
        p.ink(poly([(x + w * .08, y + h * .24), (x + w * .92, y + h * .24)], False), sw=1.6, c="#C99A2E", op=.9, top=False)

def piles(p, box, items, counts, w, h, trim_types=()):
    x0, y0, x1, y1 = box
    n = len(counts); gap = (x1 - x0 - n * w) / (n + 1.0)
    it = iter(items)
    for k, cnt in enumerate(counts):
        px = x0 + gap + k * (w + gap)
        yy = y1 - 5
        p.wash(rr(px + w * .5, yy - cnt * h * .96, w * .66, cnt * h * .96, 6), CAST, op=.24)     # the shadow of the pile on the back panel
        p.wash(rr(px - 3, yy - 3, w + 12, 7, 3), CAST, op=.4)                                    # and where it sits on the shelf
        for _ in range(cnt):
            colour, gtype, _l = next(it)
            hh = h * (1 + p.j(.1)); ww = w * (1 - p.r.uniform(0, .08))
            yy -= hh + .6
            p.mute = bool(KEEP) and not KEEP((colour, gtype, _l))
            folded(p, px + (w - ww) / 2 + p.j(2), yy, ww, hh, colour, trim=gtype in trim_types)
            p.mute = False

def drawer(p, box, knobs=2, door=False):
    x0, y0, x1, y1 = box
    p.wash(rr(x0 + 3, y0 + 3, x1 - x0 - 6, y1 - y0 - 6, 3), WOOD2, op=.7)
    p.wash(rr(x0 + 6, y0 + (y1 - y0) * .55, x1 - x0 - 12, (y1 - y0) * .45 - 6, 3), "#B98345", op=.34)
    p.wash(rr(x1 - 26, y0 + 6, 20, y1 - y0 - 12, 3), DEEP, op=.16)
    p.light(rr(x0 + 9, y0 + 9, x1 - x0 - 18, 4, 2), op=.55)
    loose_rect(p, x0 + 7, y0 + 7, x1 - x0 - 14, y1 - y0 - 14, sw=1.0, over=2, op=.5)
    cy = (y0 + y1) / 2.0
    if door:                                                             # a closed locker: two leaves, knobs at the middle
        cx = (x0 + x1) / 2.0
        p.ink(poly([(cx + p.j(.6), y0 + 4), (cx + p.j(.6), y1 - 4)], False), sw=1.2, op=.7)
        ks = [cx - 12, cx + 12]
    else:
        ks = [x0 + (x1 - x0) * (i + 1) / (knobs + 1.0) for i in range(knobs)]
    for kx in ks:
        p.wash("M%s %s a5.5 4 0 1 0 11 0 a5.5 4 0 1 0 -11 0 Z" % (f(kx - 3), f(cy + 6)), DEEP, op=.4)
        p.wash("M%s %s a4.6 4.6 0 1 0 9.2 0 a4.6 4.6 0 1 0 -9.2 0 Z" % (f(kx - 4.6), f(cy)), "#5A3B22", op=.95)
        p.ink("M%s %s a4.8 4.8 0 1 0 9.6 0 a4.8 4.8 0 1 0 -9.6 0 Z" % (f(kx - 4.8), f(cy)), sw=1.0, op=.8)

# ---------------------------------------------------------------- the whole almirah
def wardrobe(X0, Y0, WW, HH, seed=3, doors=True, wall=True):
    """Returns the svg body. The cabinet is mapped from the notebook page (x 45..1955, y 45..955) to X0..X0+WW, Y0..Y0+HH."""
    p = Paint(seed)
    mx = lambda x: X0 + (x - 45) / 1910.0 * WW
    my = lambda y: Y0 + (y - 45) / 910.0 * HH
    box = lambda b: (mx(b[0]), my(b[1]), mx(b[2]), my(b[3]))
    S = dict((k, box(v)) for k, v in SHELF.items())
    E = [box(b) for b in EMPTY]
    X1, Y1 = X0 + WW, Y0 + HH
    if wall == "full":
        edge = soft([(-40, Y0 - 30), (180, Y0 - 48), (430, Y0 - 30), (700, Y0 - 50), (930, Y0 - 32), (1120, Y0 - 44)], closed=False, t=.6)   # the brushed top edge of the wall
        p.wash(edge + " L1120 %s L-40 %s Z" % (f(Y1 + 12), f(Y1 + 12)), "#A9D3DD", op=.5, big=True)
        p.wash(soft([(-40, Y0 + 60), (X0 - 46, Y0 + 20), (X0 - 40, Y1 + 8), (-40, Y1 + 8)], t=.4), "#5F9DB0", op=.3, big=True)
        p.wash(soft([(1120, Y0 + 40), (X1 + 44, Y0 + 30), (X1 + 40, Y1 + 8), (1120, Y1 + 8)], t=.4), "#5F9DB0", op=.38, big=True)
        p.wash(poly([(-40, Y1 + 8), (1120, Y1 + 8), (1120, Y1 + 90), (-40, Y1 + 90)]), "#D9B48A", op=.6, big=True)
        p.wash(poly([(-40, Y1 + 40), (1120, Y1 + 40), (1120, Y1 + 90), (-40, Y1 + 90)]), "#B98345", op=.3, big=True)
        for fy in (Y1 + 30, Y1 + 52):
            p.ink(poly([(-10, fy + p.j(1)), (1090, fy + p.j(1))], False), sw=.9, c="#8A5A2B", op=.4, top=False)
        p.wash(soft([(X0 - 60, Y1 + 12), (X0 + WW * .5, Y1 + 6), (X1 + 60, Y1 + 12), (X1 + 30, Y1 + 34), (X0 + WW * .5, Y1 + 40), (X0 - 30, Y1 + 34)], t=.8), "#5E4B3C", op=.55, big=True)
    elif wall:                                                           # one loose wash of wall behind, and the shadow on the floor
        p.wash(soft([(X0 - 30, Y0 + 60), (X0 + WW * .3, Y0 - 34), (X0 + WW * .72, Y0 - 12), (X1 + 34, Y0 + 90), (X1 + 26, Y1 - 120), (X1 + 40, Y1 + 30),
                     (X0 + WW * .5, Y1 + 44), (X0 - 38, Y1 + 28), (X0 - 24, Y1 - 200)], t=.9), "#A9D3DD", op=.5, big=True)
        p.wash(soft([(X0 - 44, Y1 + 16), (X0 + WW * .5, Y1 + 8), (X1 + 44, Y1 + 16), (X1 + 20, Y1 + 40), (X0 + WW * .5, Y1 + 48), (X0 - 20, Y1 + 40)], t=.8), "#8E7C6A", op=.4, big=True)
    p.w.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/>' % (f(X0 - 10), f(Y0 - 14), f(WW + 20), f(HH + 14)))
    # the wooden frame: the outer body with every compartment left as a hole
    holes = list(S.values()) + E
    d = rr(X0, Y0, WW, HH, 5) + " " + " ".join(poly([(a, b), (a, d2), (c, d2), (c, b)]) for a, b, c, d2 in holes)
    p.wash(d, WOOD, op=.86, rule="evenodd")
    for (a, b, c, d2) in holes:
        p.wash(rr(a - 3, b - 7, c - a + 6, 6, 2), DEEP, op=.42)           # the underside of the board above
        p.wash(rr(c + 1, b, 5, d2 - b, 2), DEEP, op=.2)                   # the side of the post on its right
        p.light(rr(a + 2, d2 + 2, c - a - 4, 3.4, 1.5), op=.6)            # light on the board below
    p.wash(rr(X1 - 15, Y0 + 2, 14, HH - 4, 3), DEEP, op=.3)
    p.wash(rr(X0 + 2, Y1 - 13, WW - 4, 12, 3), DEEP, op=.3)
    p.light(rr(X0 + 3, Y0 + 2.5, 5, HH - 5, 2), op=.5)
    p.wash(rr(X0 - 12, Y0 - 16, WW + 24, 17, 3), WOOD, op=.9)             # top board
    p.wash(rr(X0 - 12, Y0 - 6, WW + 24, 7, 2), DEEP, op=.34)
    p.light(rr(X0 - 6, Y0 - 14.5, WW + 12, 3.4, 1.5), op=.6)
    for gy in (Y0 + 5, Y0 + 9, Y1 - 9, Y1 - 5):
        p.ink(poly([(X0 + 30 + p.r.uniform(0, 200), gy + p.j(.5)), (X1 - 30 - p.r.uniform(0, 200), gy + p.j(.5))], False), sw=.7, c=DEEP, op=.35, top=False)
    for fx in (X0 + 10, X1 - 34):                                         # feet
        p.wash(poly([(fx, Y1 + 1), (fx + 24, Y1 + 1), (fx + 20, Y1 + 18), (fx + 4, Y1 + 18)]), "#8A6238", op=.9)
    if doors:                                                             # the two outer doors, swung open
        for sx, s in ((X0, -1), (X1, 1)):
            q = [(sx, Y0 + 2), (sx + s * 40, Y0 - 20), (sx + s * 40, Y1 + 22), (sx, Y1 - 2)]
            p.w.append('<path d="%s" fill="#FFFFFF"/>' % poly(q))
            p.wash(poly(q), WOOD2, op=.82)
            p.wash(poly([(sx + s * 20, Y0 - 9), (sx + s * 40, Y0 - 20), (sx + s * 40, Y1 + 22), (sx + s * 20, Y1 + 10)]), DEEP, op=.26 if s < 0 else .4)
            p.light(poly([(sx + s * 3, Y0 + 12), (sx + s * 7, Y0 + 10), (sx + s * 7, Y1 - 10), (sx + s * 3, Y1 - 12)]), op=.5)
            p.ink(poly(q), sw=1.5)
            p.ink(poly([(sx + s * 9, Y0 + 14), (sx + s * 31, Y0 + 2), (sx + s * 31, Y1 + 2), (sx + s * 9, Y1 - 14)]), sw=.9, op=.45)
            p.wash("M%s %s a4 5 0 1 0 8 0 a4 5 0 1 0 -8 0 Z" % (f(sx + s * 30 - 4), f((Y0 + Y1) / 2)), "#6B4A2E", op=.9)
    # back panels of the open shelves, each with the shadow of the board above it
    for (a, b, c, d2) in S.values():
        p.wash(rr(a + 1.5, b + 1.5, c - a - 3, d2 - b - 3, 2), PANEL, op=.9)
        hh = min(40, (d2 - b) * .22)
        p.wash(rr(a + 3, b + 3, c - a - 6, hh, 3), CAST, op=.26)
        p.wash(rr(a + 3, b + 3, c - a - 6, hh * .42, 3), CAST, op=.3)
        p.wash(rr(a + 3, b + 3, 16, d2 - b - 6, 3), CAST, op=.2)
        p.wash(rr(a + 3, d2 - 13, c - a - 6, 10, 3), SHADE, op=.26)
    # what is inside
    rows = {}
    for shelf, _s, _y, _a, _b, items in ROWS:
        rows.setdefault(shelf, []).extend(items)
    rail_section(p, S["A"], rows["A"])
    rail_section(p, S["J"], rows["J"], scale=.92)
    wC = (S["C"][2] - S["C"][0]); wD = (S["D"][2] - S["D"][0]); wG = (S["G"][2] - S["G"][0]); wL = (S["L"][2] - S["L"][0])
    piles(p, S["C"], rows["C"], [2, 2], wC * .4, 40)
    piles(p, S["D"], rows["D"], [5, 4, 4], wD * .28, 30)
    piles(p, S["E"], rows["E"], [4, 4, 4], wD * .28, 36, trim_types=("lehenga", "sharara"))
    piles(p, S["G"], rows["G"], [8, 7, 8, 7], wG * .21, 19)
    piles(p, S["H"], rows["H"], [7, 6, 7, 6], wG * .21, 21)
    piles(p, S["I"], rows["I"], [6, 6], wG * .4, 27)
    piles(p, S["L"], rows["L"], [6, 6, 5], wL * .28, 15.5)
    piles(p, S["M"], rows["M"], [4, 4], wL * .4, 24)
    for i, e in enumerate(E):
        drawer(p, e, door=(i == 3), knobs=2)
    # ink: the body, then every compartment
    loose_rect(p, X0, Y0, WW, HH, sw=2.2, over=5)
    loose_rect(p, X0 + 1.5, Y0 + 1, WW - 2, HH - 1, sw=1.0, over=7, op=.45)       # a second, lighter pass, as when a line is gone over
    loose_rect(p, X0 - 12, Y0 - 16, WW + 24, 16, sw=1.5, over=3)
    for (a, b, c, d2) in holes:
        loose_rect(p, a, b, c - a, d2 - b, sw=1.25, over=3, op=.8)
    for fx in (X0 + 10, X1 - 34):
        p.ink(poly([(fx, Y1 + 1), (fx + 4, Y1 + 18), (fx + 20, Y1 + 18), (fx + 24, Y1 + 1)], False), sw=1.3)
    return p.body()

if __name__ == "__main__":
    print("garments:", TOTAL)
    body = wardrobe(60, 410, 960, 880)
    html = ('<!doctype html><html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>%s</defs>%s</svg></body></html>' % (FILTERS, body))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "wardrobe-test.html")
    open(out, "w").write(html)


# ---------------------------------------------------------------- one dress, seen from the front, on a wooden hanger
def hero_dress(cx, top, hook_y, colour="#FFFA46", s=1.0, seed=5, stretch=1.0):
    """A sleeveless dress. top = y of the straps, hook_y = y of the line the hanger hooks over.
    stretch lengthens everything below the waist: 1.0 is a short dress, about 1.45 a floor-length gown."""
    p = Paint(seed)
    X = lambda v: cx + v * s
    Y = lambda v: top + (v if v <= 180 else 180 + (v - 180) * stretch) * s
    L = [(-27, 0), (-50, 6), (-58, 62), (-54, 128), (-47, 172), (-70, 262), (-104, 360), (-134, 440)]
    hem = [(-98, 456), (-58, 442), (-18, 458), (24, 444), (66, 458), (102, 444)]
    Rr = [(-x, y) for x, y in reversed(L)]
    neck = [(15, 30), (0, 42), (-15, 30)]
    pts = [(X(a), Y(b)) for a, b in L + hem + Rr + neck]
    d = soft(pts, t=.42)
    # hanger first, so the straps sit over it
    hk = top - 34 * s
    p.wash(soft([(X(-76), Y(14)), (X(0), hk - 6), (X(76), Y(14)), (X(72), Y(22)), (X(0), hk + 6), (X(-72), Y(22))], t=.2), "#C99A62", op=.9, flt="wc")
    p.ink(poly([(X(-76), Y(14)), (X(0), hk - 6), (X(76), Y(14))], False), sw=1.8, top=False)
    p.ink(poly([(X(-72), Y(22)), (X(0), hk + 6), (X(72), Y(22))], False), sw=1.4, op=.7, top=False)
    p.ink("M%s %s L%s %s C%s %s %s %s %s %s" % (f(cx), f(hk - 4), f(cx), f(hook_y + 14), f(cx - 2), f(hook_y - 16), f(cx + 20), f(hook_y - 18), f(cx + 19), f(hook_y + 3)), sw=3.2, c="#6B6F76", op=.95, top=False)
    p.wash(d, "#FFFDF8", op=.95, mult=False, flt="wcm")
    p.wash(d, colour, op=.88, flt="wcm")
    for (a, b, w_) in [(-30, -92, 20), (-8, -30, 18), (14, 34, 20), (34, 96, 22)]:             # folds of the skirt: the same paint again, and a little warmth
        fold = soft([(X(a), Y(186)), (X((a + b) / 2 - w_ * .2), Y(320)), (X(b - w_ / 2), Y(446)), (X(b + w_ / 2), Y(448)), (X((a + b) / 2 + w_ * .5), Y(320))], t=.5)
        p.wash(fold, colour, op=.5, flt="wcm")
        p.wash(fold, "#E9A23B", op=.2, flt="wcm")
    p.wash(soft([(X(-48), Y(156)), (X(0), Y(164)), (X(48), Y(156)), (X(47), Y(180)), (X(0), Y(190)), (X(-47), Y(180))], t=.4), "#E9A23B", op=.42, flt="wcm")
    p.wash(soft([(X(22), Y(44)), (X(56), Y(64)), (X(52), Y(150)), (X(30), Y(154))], t=.5), colour, op=.4, flt="wcm")
    p.ink(d, sw=2.0)
    for (a, b) in [(-30, -94), (-8, -32), (14, 34), (36, 98)]:
        p.ink(soft([(X(a), Y(192)), (X((a + b) / 2), Y(320)), (X(b), Y(438))], closed=False), sw=1.2, op=.5)
    p.ink(soft([(X(-48), Y(158)), (X(0), Y(166)), (X(48), Y(158))], closed=False), sw=1.4, op=.7)
    p.ink(soft([(X(-47), Y(180)), (X(0), Y(190)), (X(47), Y(180))], closed=False), sw=1.4, op=.7)
    return p.body()


# ---------------------------------------------------------------- the evening gown: one shoulder, a chiffon drape, painted in layers
def evening_gown(cx, top, hook_y, s=1.0, seed=8):
    """A floor-length one-shoulder gown on a wooden hanger, front view. Light comes from the upper left.
    Built like a watercolour: paper, a pale first wash, the lemon body, then folds in ochre and sienna,
    a whisper of violet in the deepest shade, lifted highlights, and a fine ink line that comes and goes."""
    p = Paint(seed)
    P = lambda x, y: (cx + x * s, top + y * s)
    PL = lambda pts: [P(x, y) for x, y in pts]
    PALE, LEMON, GOLD, OCHRE, SIENNA, SHADE = "#FFF8B8", "#FFEA3D", "#F9D23A", "#EDB043", "#CF8A33", "#8E7BB0"
    # ---- the hanger: the left arm sits under the strap, the right arm shows above the strapless side
    hk = top - 34 * s
    p.wash(soft([P(-78, 14), (cx, hk - 6), P(78, 14), P(74, 22), (cx, hk + 6), P(-74, 22)], t=.2), "#C99A62", op=.9)
    p.ink(poly([P(-78, 14), (cx, hk - 6), P(78, 14)], False), sw=1.5, top=False)
    p.ink(poly([P(-74, 22), (cx, hk + 6), P(74, 22)], False), sw=1.1, op=.7, top=False)
    p.ink("M%s %s L%s %s C%s %s %s %s %s %s" % (f(cx), f(hk - 4), f(cx), f(hook_y + 14), f(cx - 2), f(hook_y - 16), f(cx + 20), f(hook_y - 18), f(cx + 19), f(hook_y + 3)), sw=2.4, c="#6B6F76", op=.95, top=False)
    # ---- the chiffon drape: falls from the shoulder behind the gown and floats out on the left
    sash = PL([(-46, 4), (-80, 90), (-118, 190), (-132, 270), (-150, 350), (-176, 418), (-168, 442), (-150, 446), (-140, 430), (-120, 380), (-104, 300), (-92, 220), (-62, 110), (-24, 10)])
    p.wash(soft(sash, t=.5), "#FFFDF8", op=.9, mult=False, flt="wcm")
    p.wash(soft(sash, t=.5), PALE, op=.75, flt="wcm")
    p.wash(soft(PL([(-62, 40), (-100, 170), (-122, 270), (-146, 360), (-170, 424), (-160, 440), (-134, 360), (-110, 268), (-90, 170), (-66, 60)]), t=.5), GOLD, op=.32)
    p.wash(soft(PL([(-160, 400), (-176, 418), (-168, 442), (-150, 446), (-146, 428)]), t=.5), OCHRE, op=.3)
    p.light(soft(PL([(-40, 30), (-72, 130), (-96, 230), (-90, 232), (-64, 130), (-34, 30)]), t=.5), op=.55)
    p.ink(soft(sash, t=.5), sw=.8, op=.45, top=False)
    # ---- the gown's silhouette
    L = [(-40, 0), (-52, 40), (-50, 76), (-42, 150), (-52, 202), (-68, 282), (-96, 380), (-124, 468), (-152, 538)]
    hem = [(-160, 552), (-122, 545), (-84, 556), (-44, 547), (-4, 558), (36, 548), (76, 557), (116, 546), (160, 553)]
    R = [(150, 538), (126, 466), (100, 378), (72, 280), (54, 202), (40, 150), (52, 98), (56, 62)]
    neck = [(30, 46), (4, 28), (-16, 6)]                        # the diagonal neckline, from under the right arm up to the strap
    body = PL(L + hem + R + neck)
    d = soft(body, t=.4)
    start = len(p.w)                                            # every gown wash from here on is kept inside the line (no drips below the hem)
    p.wash(d, "#FFFDF8", op=.97, mult=False, flt="wcm")
    p.wash(d, PALE, op=.85, flt="wcm")
    p.wash(d, LEMON, op=.72, flt="wcm")
    p.light(soft(PL([(-40, 200), (-6, 210), (10, 320), (2, 450), (-30, 540), (-90, 540), (-80, 420), (-60, 300)]), t=.6), op=.32, flt="wcm")
    # the right half turns away from the light
    p.wash(soft(PL([(20, 60), (56, 62), (52, 98), (40, 150), (54, 202), (72, 280), (100, 378), (126, 466), (150, 538), (160, 553), (100, 552), (66, 470), (40, 300), (24, 170)]), t=.45), GOLD, op=.4, flt="wcm")
    p.wash(soft(PL([(110, 380), (126, 466), (150, 538), (160, 553), (130, 550), (108, 470), (94, 400)]), t=.45), OCHRE, op=.24, flt="wcm")
    p.wash(soft(PL([(130, 470), (150, 538), (160, 553), (136, 551), (122, 480)]), t=.45), SHADE, op=.08, flt="wcm")
    # the skirt: pleats fall from a gathered knot at the left hip, shadow folds and lit folds by turns
    KX, KY = -30, 160
    folds = [(-136, 26, "sh"), (-96, 22, "li"), (-56, 28, "sh"), (-12, 24, "li"), (34, 30, "sh"), (78, 22, "li"), (120, 30, "sh")]
    for hx, wd, kind in folds:
        a0 = (KX + (hx - KX) * .08, KY + 22)
        mid = ((KX + hx) / 2.0, 360)
        if kind == "sh":
            outer = PL([a0, (mid[0] - wd * .32, mid[1]), (hx - wd / 2.0, 548), (hx + wd / 2.0, 548), (mid[0] + wd * .32, mid[1])])
            core = PL([(a0[0] + 2, a0[1] + 40), (mid[0] - wd * .1, mid[1] + 20), (hx - wd * .14, 546), (hx + wd * .18, 546), (mid[0] + wd * .14, mid[1] + 20)])
            deep = .5 + .5 * max(0, hx) / 120.0                   # folds deepen towards the side in shade
            p.wash(soft(outer, t=.5), GOLD, op=.42, flt="wcm")
            p.wash(soft(outer, t=.5), OCHRE, op=.16 * deep + .06, flt="wcm")
            p.wash(soft(core, t=.5), SIENNA, op=.2 * deep)
            if hx > 30:
                p.wash(soft(core, t=.5), SHADE, op=.07)
        else:
            lit = PL([a0, (mid[0] - wd * .22, mid[1]), (hx - wd * .36, 540), (hx + wd * .3, 540), (mid[0] + wd * .2, mid[1])])
            p.light(soft(lit, t=.5), op=.7 if hx < 40 else .45, flt="wcm")
    # the hem: each wave tucks under into shade
    for i in range(len(hem) - 1):
        (x0, y0), (x1, y1) = hem[i], hem[i + 1]
        if y1 > y0:
            p.wash(soft(PL([(x0 + 6, y0 - 12), (x1 - 4, y1 - 9), (x1 - 8, y1 - 5), (x0 + 10, y0 - 7)]), t=.4), OCHRE, op=.35)
    # the bodice: soft pleats run from the shoulder down to the waist on the right
    for (x0, y0, x1, y1) in [(-34, 18, 38, 132), (-38, 50, 30, 150), (-44, 92, 14, 156)]:
        p.wash(soft(PL([(x0, y0), (x1, y1), (x1 - 6, y1 + 3), (x0 - 2, y0 + 8)]), t=.4), GOLD, op=.45)
    p.wash(soft(PL([(-16, 8), (4, 30), (30, 48), (56, 62), (54, 74), (28, 62), (2, 44), (-20, 22)]), t=.4), OCHRE, op=.32)   # the shadow under the neckline
    p.wash(soft(PL([(-50, 76), (-42, 150), (-34, 150), (-40, 80)]), t=.4), GOLD, op=.45)
    p.light(soft(PL([(-30, 20), (-12, 40), (-6, 86), (-22, 110), (-38, 70)]), t=.6), op=.66)                     # the lit curve of the bodice
    p.light(soft(PL([(-34, 2), (-20, 4), (-24, 12), (-36, 10)]), t=.4), op=.6)
    # the waist and the knot
    p.wash(soft(PL([(-42, 146), (40, 146), (42, 162), (-44, 164)]), t=.3), GOLD, op=.55)
    p.wash(soft(PL([(-42, 158), (42, 156), (44, 166), (-44, 168)]), t=.3), OCHRE, op=.22)
    p.wash("M%s %s a%s %s 0 1 0 %s 0 a%s %s 0 1 0 %s 0 Z" % (f(P(KX - 15, KY)[0]), f(P(KX, KY)[1]), f(15 * s), f(14 * s), f(30 * s), f(15 * s), f(14 * s), f(-30 * s)), OCHRE, op=.75)
    p.wash("M%s %s a%s %s 0 1 0 %s 0 a%s %s 0 1 0 %s 0 Z" % (f(P(KX - 3, KY + 5)[0]), f(P(KX, KY + 5)[1]), f(10 * s), f(8 * s), f(20 * s), f(10 * s), f(8 * s), f(-20 * s)), SIENNA, op=.5)
    p.light(soft(PL([(KX - 10, KY - 9), (KX + 2, KY - 11), (KX - 2, KY - 5), (KX - 11, KY - 3)]), t=.5), op=.75)
    # deeper darks: the far edge of the gown, under the arm, and the folds near the floor
    p.wash(soft(PL([(48, 66), (56, 62), (52, 98), (40, 150), (54, 202), (72, 280), (100, 378), (126, 466), (150, 538), (160, 553), (146, 552), (118, 470), (90, 380), (62, 282), (44, 204), (32, 150), (42, 96)]), t=.45), SIENNA, op=.34)
    p.wash(soft(PL([(36, 70), (56, 62), (52, 98), (40, 150), (54, 202), (72, 280), (100, 378), (126, 466), (150, 538), (160, 553), (128, 552), (100, 470), (74, 380), (50, 284), (32, 204), (24, 150), (30, 96)]), t=.45), GOLD, op=.4)
    p.wash(soft(PL([(140, 520), (150, 538), (160, 553), (148, 552), (136, 530)]), t=.45), SHADE, op=.12)
    p.wash(soft(PL([(-52, 40), (-50, 76), (-44, 140), (-48, 140), (-56, 76)]), t=.4), OCHRE, op=.3)
    p.wash(soft(PL([(4, 168), (40, 166), (52, 200), (36, 230), (14, 200)]), t=.5), OCHRE, op=.24)
    for hx in (-56, 34, 120):                                   # the deepest part of each shadow fold, tapering up into the skirt
        mx = (KX + hx) / 2.0
        p.wash(soft(PL([((mx + hx) / 2.0, 400), (hx + 7, 500), (hx + 9, 556), (hx - 7, 556), (hx - 5, 500)]), t=.5), SIENNA, op=.2 + .14 * max(0, hx) / 120.0)
    p.light(soft(PL([(-70, 300), (-62, 300), (-88, 470), (-110, 530), (-118, 530), (-96, 470)]), t=.5), op=.5)
    p.light(soft(PL([(-14, 230), (-6, 230), (-10, 420), (-18, 520), (-26, 520), (-20, 420)]), t=.5), op=.45)
    cid = "gclip%d" % seed
    p.w[start:] = ['<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (cid, d, cid, "".join(p.w[start:]))]
    # ---- ink: the outline, then a few fold lines that fade in and out
    p.ink(d, sw=1.25, op=.82)
    p.ink(soft(PL([(-16, 6), (4, 28), (30, 46), (56, 62)]), closed=False), sw=1.4, op=.9)
    p.ink(soft(PL([(-14, 152), (14, 153), (40, 150)]), closed=False), sw=.8, op=.45)
    p.ink("M%s %s a%s %s 0 1 0 %s 0 a%s %s 0 1 0 %s 0" % (f(P(KX - 14, KY)[0]), f(P(KX, KY)[1]), f(14 * s), f(13 * s), f(28 * s), f(14 * s), f(13 * s), f(-28 * s)), sw=1.1, op=.75)
    p.ink(soft(PL([(KX - 6, KY - 2), (KX + 3, KY - 4), (KX + 5, KY + 4), (KX - 3, KY + 6)]), closed=False), sw=.9, op=.6)
    for hx, wd, kind in folds:
        if kind == "sh":
            a = (KX + (hx - KX) * .2, KY + 60)
            b = ((KX + hx) / 2.0, 380)
            c = (hx + wd * .1, 520)
            p.ink(soft(PL([a, b, c]), closed=False), sw=.7, op=.28)
    for (x0, y0, x1, y1) in [(-34, 18, 38, 132), (-38, 50, 30, 150)]:
        p.ink(soft(PL([(x0 + 6, y0 + 10), ((x0 + x1) / 2.0, (y0 + y1) / 2.0 + 2), (x1 - 6, y1 - 4)]), closed=False), sw=.7, op=.34)
    return p.body()
