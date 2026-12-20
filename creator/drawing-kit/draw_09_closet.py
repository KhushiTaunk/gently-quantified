"""09 - How to Read My Closet (autumn 2025). A double page: her almirah, one small symbol per garment.
Shape = garment family (circle tops, square bottoms, diamond ethnic wear, triangle dresses, dome scarves).
Outline colour = the garment's real colour (hex sampled from her pencil outline; W = white, drawn as a plain ink outline).
Pattern inside = garment type. Leaf pairs under the symbol = how often it is worn (0 untouched ... 3 regular).
Every symbol below was read off zoomed crops of ../photo/09-closet.jpg, shelf by shelf, left to right."""
import math
from doodle import Doodle, INK

W = None                 # white / uncoloured garment
K = "#403E3D"            # black pencil
GY = "#787573"           # grey pencil
SL = "#6C747B"           # blue-grey (slate) pencil
AU = "#463E5A"           # very dark purple-navy pencil

# garment type -> (family, pattern)
TYPES = {
    "crop": ("circle", "rings"), "tshirt": ("circle", "vlines"), "shirt": ("circle", "hlines"),
    "woollen": ("circle", "hatch"), "shrug": ("circle", "vzig"), "jacket": ("circle", "hzig"),
    "skirt": ("square", "nested"), "pants": ("square", "vlines"), "night": ("square", "hlines"),
    "shorts": ("square", "hzig"), "plazo": ("square", "vzig"),
    "kurti": ("diamond", "nested"), "lehenga": ("diamond", "vzig"), "sharara": ("diamond", "hzig"),
    "sdress": ("triangle", "hlines"), "ldress": ("triangle", "vlines"), "ljump": ("triangle", "vzig"), "sjump": ("triangle", "hzig"),
    "wscarf": ("dome", "vlines"), "escarf": ("dome", "hlines"),
}

# ---- the almirah: compartments as (x0, y0, x1, y1) on the 2000 x 1000 canvas; EMPTY ones get a light X
CABINETS = [(45, 45, 1010, 955), (1020, 45, 1955, 955)]          # left page, right page
SHELF = {
    "A": (59, 59, 996, 415), "C": (59, 789, 477, 941), "D": (499, 441, 996, 686), "E": (499, 710, 996, 941),
    "G": (1034, 262, 1466, 461), "H": (1034, 485, 1466, 686), "I": (1034, 710, 1466, 941),
    "J": (1490, 59, 1941, 502), "L": (1490, 641, 1941, 772), "M": (1490, 796, 1941, 941),
}
EMPTY = [(59, 441, 477, 543), (59, 565, 477, 653), (59, 677, 477, 765), (1034, 59, 1466, 238), (1490, 530, 1941, 615)]

# ---- the garments: (shelf, size, y of the row, x of first symbol, x of last symbol, [(colour, type, leaf pairs), ...])
ROWS = [
 # top-left shelf: jackets, dresses, scarves, jumpsuits
 ("A", "big", 108, 134, 939, [(K, "jacket", 0), (K, "jacket", 0), (K, "jacket", 0), ("#F7DE96", "jacket", 2),
     ("#81AED2", "ldress", 2), ("#DD8FA3", "ldress", 1), ("#E58AA3", "ldress", 1),
     ("#F7BA3F", "sdress", 2), ("#FEFB53", "sdress", 2), ("#FFFA46", "sdress", 3), ("#609CCC", "sdress", 1)]),
 ("A", "big", 220, 111, 924, [("#74A06F", "sdress", 1), ("#73A170", "sdress", 1), ("#6A9B5F", "sdress", 1), (K, "sdress", 2),
     (K, "sdress", 3), ("#FBDF86", "sdress", 2), (W, "sdress", 2), ("#6D7546", "sdress", 3), ("#6EC08A", "sdress", 1),
     ("#4E6270", "sdress", 2), ("#BC7291", "sdress", 1)]),
 ("A", "big", 328, 104, 960, [(W, "sdress", 1), (W, "sdress", 0), (W, "sdress", 1),
     ("#AD3B5A", "escarf", 1), ("#3C4D80", "escarf", 1), (W, "escarf", 0), (W, "jacket", 1),
     (K, "sjump", 0), ("#E69179", "sjump", 0), (W, "ljump", 0), ("#96653C", "ljump", 1), (W, "sdress", 1), (W, "sdress", 2)]),
 # bottom-left drawer: woollens
 ("C", "big", 838, 113, 362, [(GY, "woollen", 2), ("#132A6B", "woollen", 2), ("#9E3A65", "woollen", 1), (W, "woollen", 1)]),
 # ethnic wear, upper box: kurtis
 ("D", "big", 486, 543, 955, [("#355854", "kurti", 1), ("#314479", "kurti", 1), ("#7FABD4", "kurti", 1), ("#669FC8", "kurti", 2),
     ("#FDF947", "kurti", 2), ("#FCFA4D", "kurti", 3), ("#FCF96A", "kurti", 3)]),
 ("D", "big", 586, 577, 921, [("#8B3C5D", "kurti", 1), ("#5AA881", "kurti", 1), ("#E4818F", "kurti", 0),
     (W, "kurti", 0), (W, "kurti", 0), (W, "kurti", 1)]),
 # ethnic wear, lower box: shararas, lehengas, kurtis
 ("E", "big", 757, 551, 952, [("#FAF883", "sharara", 1), ("#225A4C", "sharara", 2), ("#354577", "sharara", 2), (GY, "sharara", 1),
     ("#98C0C7", "lehenga", 1), (W, "lehenga", 1)]),
 ("E", "big", 855, 551, 952, [("#F9CA54", "lehenga", 1), (W, "kurti", 2), (W, "kurti", 2), (W, "kurti", 1), (W, "kurti", 2), (W, "kurti", 2)]),
 # crop tops (four packed rows)
 ("G", "small", 286, 1068, 1432, [(W, "crop", 3), (W, "crop", 3), (W, "crop", 3), (W, "crop", 1), (W, "crop", 1),
     (SL, "crop", 2), (SL, "crop", 2), ("#DB9D5B", "crop", 3)]),
 ("G", "small", 330, 1094, 1406, [("#3F7CA6", "crop", 1), ("#2E76A5", "crop", 1), ("#5D875F", "crop", 1), ("#608663", "crop", 1),
     ("#7D9D73", "crop", 1), ("#E9AD3F", "crop", 1), ("#E2AE5A", "crop", 3)]),
 ("G", "small", 374, 1068, 1432, [("#D69853", "crop", 2), ("#6D5034", "crop", 1), ("#754F32", "crop", 0), ("#D2705A", "crop", 0),
     ("#2D78A9", "crop", 0), (AU, "crop", 1), ("#974865", "crop", 3), ("#A04D6F", "crop", 3)]),
 ("G", "small", 418, 1094, 1406, [("#2A324B", "crop", 3), ("#9A5970", "crop", 2), (W, "crop", 0), (W, "crop", 1), (W, "crop", 1),
     ("#AC485A", "crop", 0), ("#A14153", "crop", 2)]),
 # crop tops (first row) and shirts
 ("H", "small", 510, 1072, 1420, [("#7C5B3B", "crop", 3), ("#795636", "crop", 2), ("#E09243", "crop", 1), ("#9E536E", "crop", 3),
     ("#CC6175", "crop", 1), ("#427594", "crop", 2), ("#3574A1", "crop", 3)]),
 ("H", "small", 556, 1101, 1391, [("#9B546A", "shirt", 1), ("#F8E59B", "shirt", 3), ("#D9C797", "shirt", 3), (W, "shirt", 3),
     (W, "shirt", 3), ("#1B72AF", "shirt", 3)]),
 ("H", "small", 602, 1072, 1420, [("#EFE2B8", "shirt", 2), ("#F7E6A8", "shirt", 3), ("#285B4E", "shirt", 3), ("#235B4D", "shirt", 3),
     (SL, "shirt", 3), (AU, "shirt", 3), ("#3D345A", "shirt", 3)]),
 ("H", "small", 648, 1101, 1391, [("#426A8A", "shirt", 1), ("#906A47", "shirt", 0), (W, "shirt", 2), (W, "shirt", 2),
     (SL, "shirt", 0), (AU, "shirt", 0)]),
 # skirts and shorts
 ("I", "med", 757, 1078, 1386, [("#355854", "skirt", 1), ("#8B6440", "skirt", 1), ("#34467E", "skirt", 1), (K, "skirt", 1),
     ("#959B71", "skirt", 2), (GY, "skirt", 2)]),
 ("I", "med", 848, 1080, 1422, [("#6E82A5", "shorts", 1), ("#61759A", "shorts", 0), (GY, "shorts", 0), ("#FEFB70", "shorts", 1),
     (W, "shorts", 2), (W, "shorts", 2)]),
 # top-right shelf: T-shirts, western scarves, shrugs, two more crop tops
 ("J", "big", 106, 1539, 1893, [("#9F6E4B", "tshirt", 2), ("#B0805F", "tshirt", 2), (K, "tshirt", 3), (W, "tshirt", 1),
     ("#397FAB", "tshirt", 1), (K, "tshirt", 1)]),
 ("J", "big", 204, 1533, 1888, [("#5E805E", "tshirt", 3), ("#4688AE", "tshirt", 3), ("#F6B134", "tshirt", 2), ("#F1A936", "tshirt", 2),
     ("#F7B7B8", "tshirt", 1), ("#B94C4A", "tshirt", 1)]),
 ("J", "big", 298, 1542, 1902, [("#A23C4E", "wscarf", 1), ("#575134", "wscarf", 1), (W, "wscarf", 1), ("#417382", "shrug", 1), (W, "shrug", 1)]),
 ("J", "big", 390, 1539, 1905, [(K, "shrug", 0), ("#AA6D43", "shrug", 2), ("#518FC0", "shrug", 3), ("#769B6D", "crop", 2),
     (W, "crop", 1), (W, "crop", 0)]),
 # pants and plazos
 ("L", "tiny", 664, 1529, 1914, [(K, "pants", 3), (K, "pants", 1), (K, "pants", 1), ("#2E3F6E", "pants", 2), ("#7A5031", "pants", 1),
     ("#996F4E", "pants", 1), ("#F3EC57", "pants", 1), ("#6F7541", "pants", 1)]),
 ("L", "tiny", 723, 1529, 1914, [("#B88B64", "plazo", 3), ("#B58459", "plazo", 3), ("#568553", "plazo", 3), ("#BB5149", "plazo", 3),
     (W, "plazo", 3), (K, "plazo", 3), (K, "pants", 2), (K, "pants", 2), (W, "pants", 2)]),
 # night lowers
 ("M", "med", 836, 1524, 1908, [("#49789A", "night", 3), ("#EDB3B3", "night", 3), ("#F0AC35", "night", 3), ("#C0655F", "night", 3),
     ("#538AB0", "night", 1), (GY, "night", 1), (GY, "night", 2), (K, "night", 0)]),
]

# ---- sizes: s = half-size of the shape, band = width of the coloured outline, k = leaf scale, thin = ink line width
SIZES = {"big": dict(s=25, band=5.2, k=1.0, thin=1.6), "med": dict(s=20, band=5.0, k=0.86, thin=1.45),
         "small": dict(s=16, band=4.4, k=0.56, thin=1.2), "tiny": dict(s=15, band=4.4, k=0.56, thin=1.2)}
FRAME = "#9A9794"

d = Doodle(2000, 1000, seed=9, wobble=2.6)
f = lambda v: ("%.1f" % v).rstrip("0").rstrip(".")


# ---------- geometry: each family gives an outline path and a polygon at a given offset from its centre line
def geo(family, cx, cy, s):
    """Returns (path(off), pts(off), bottom_y). off > 0 grows the shape outward, off < 0 shrinks it."""
    if family == "circle":
        def pts(off):
            return [(cx + (s + off) * math.cos(a), cy + (s + off) * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]]
        def path(off):
            r = s + off
            return "M%s %s A%s %s 0 1 0 %s %s A%s %s 0 1 0 %s %s Z" % (f(cx - r), f(cy), f(r), f(r), f(cx + r), f(cy), f(r), f(r), f(cx - r), f(cy))
        return path, pts, cy + s
    if family == "dome":
        R, top, yb = s * 1.12, cy - s * 0.88, cy + s * 0.88
        def dims(off):
            return R + off, yb + off, (yb - top) + 2 * off
        def pts(off):
            r, b, h = dims(off)
            return [(cx - r, b), (cx + r, b)] + [(cx + r * math.cos(a), b - h * math.sin(a)) for a in [math.pi * i / 24 for i in range(1, 24)]]
        def path(off):
            r, b, h = dims(off)
            return "M%s %s L%s %s A%s %s 0 0 0 %s %s Z" % (f(cx - r), f(b), f(cx + r), f(b), f(r), f(h), f(cx - r), f(b))
        return path, pts, yb
    if family == "square":
        base, cen, rin, bottom = [(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s), (cx - s, cy + s)], (cx, cy), s, cy + s
    elif family == "diamond":
        p, q = s * 1.16, s * 1.24                                    # half diagonals (a touch taller than wide, like hers)
        base, cen, rin, bottom = [(cx, cy - q), (cx + p, cy), (cx, cy + q), (cx - p, cy)], (cx, cy), p * q / math.hypot(p, q), cy + q
    else:                                                            # triangle
        hb, H = s * 1.16, s * 2.08
        ya, yb = cy - H / 2, cy + H / 2
        rin = hb * H / (hb + math.hypot(hb, H))
        base, cen, bottom = [(cx, ya), (cx + hb, yb), (cx - hb, yb)], (cx, yb - rin), yb
    def pts(off):
        k = (rin + off) / rin
        return [(cen[0] + (x - cen[0]) * k, cen[1] + (y - cen[1]) * k) for x, y in base]
    def path(off):
        return "M" + " L".join("%s %s" % (f(x), f(y)) for x, y in pts(off)) + " Z"
    return path, pts, bottom


def clip(P, p0, dv):
    """Clip the infinite line p0 + t*dv to the convex polygon P. Returns the two end points, or None."""
    ts = []
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        ex, ey = x2 - x1, y2 - y1
        den = dv[0] * ey - dv[1] * ex
        if abs(den) < 1e-9:
            continue
        t = ((x1 - p0[0]) * ey - (y1 - p0[1]) * ex) / den
        u = ((x1 - p0[0]) * dv[1] - (y1 - p0[1]) * dv[0]) / den
        if -1e-6 <= u <= 1 + 1e-6:
            ts.append(t)
    if len(ts) < 2 or max(ts) - min(ts) < 0.8:
        return None
    return [(p0[0] + t * dv[0], p0[1] + t * dv[1]) for t in (min(ts), max(ts))]


def lin(a, b, n, pad=0.0):
    a, b = a + pad, b - pad
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def pattern(kind, family, P, thin, big):
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h, cx, cy = x1 - x0, y1 - y0, (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    def seg(p0, dv):
        c = clip(P, p0, dv)
        if c:
            d.line(c, sw=thin)
    if kind == "vlines":
        n = 4 if big else 3
        for i in range(n):
            seg((x0 + w * (i + 1) / (n + 1), cy), (0, 1))
    elif kind == "hlines":
        n = 4 if (big and family != "circle") else 3
        for i in range(n):
            seg((cx, y0 + h * (i + 1) / (n + 1)), (1, 0))
    elif kind == "hatch":
        step = w / 5.2
        for i in range(-4, 5):
            seg((cx + i * step * 1.414, cy), (1, 1))
            seg((cx + i * step * 1.414, cy), (1, -1))
    elif kind == "vzig":                                             # tall zigzag: up and down between the bottom and top edges
        n = 7 if big else 5
        tri = family == "triangle"
        pts = []
        for i, x in enumerate(lin(x0, x1, n, pad=w * (0.02 if tri else 0.13))):
            c = clip(P, (x, cy), (0, 1)) or [(x, y1), (x, y1)]
            top, bot = (c[0], c[1]) if c[0][1] < c[1][1] else (c[1], c[0])
            down = (i % 2 == 0) if tri else (i % 2 == 1)             # triangles start on the base, the rest start at the top
            pts.append((x, bot[1] - 0.6) if down else (x, top[1] + 0.6))
        d.line(pts, sw=thin)
    elif kind == "hzig":                                             # wide zigzag: left and right between the side edges
        n = 4 if family == "triangle" else 5
        pad = h * (0.2 if family in ("triangle", "diamond") else 0.14)
        pts = []
        for i, y in enumerate(lin(y0, y1, n, pad=pad)):
            if family == "triangle":
                y = y0 + h * (0.34, 0.56, 0.78, 0.97)[i]
            c = clip(P, (cx, y), (1, 0)) or [(cx, y), (cx, y)]
            lf, rt = (c[0], c[1]) if c[0][0] < c[1][0] else (c[1], c[0])
            pts.append((rt[0] - 0.6, y) if i % 2 else (lf[0] + 0.6, y))
        d.line(pts, sw=thin)
    elif kind == "rings":
        r = w / 2
        for k in (0.62, 0.24):
            rr = r * k
            d.path("M%s %s A%s %s 0 1 0 %s %s A%s %s 0 1 0 %s %s Z" % (f(cx - rr), f(cy), f(rr), f(rr), f(cx + rr), f(cy), f(rr), f(rr), f(cx - rr), f(cy)), sw=thin)
    elif kind == "nested":
        for k in (0.62, 0.26):
            d.poly([(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in P], sw=thin)


def leaves(cx, y, n, k, thin):
    """n leaf pairs on a short stem hanging from (cx, y). No leaves = no stem."""
    if not n:
        return
    first, gap, L, Wd, tail = 10.5 * k, 9.6 * k, 15.5 * k, 8.4 * k, 7 * k
    d.line([(cx, y), (cx, y + first + gap * (n - 1) + tail)], sw=thin)
    a, b, tilt = L / 0.75, Wd / 0.577, math.radians(14)
    for i in range(n):
        py = y + first + gap * i
        for sgn in (-1, 1):
            c1 = (a * math.cos(tilt) - b * math.sin(tilt), -a * math.sin(tilt) - b * math.cos(tilt))
            c2 = (a * math.cos(tilt) + b * math.sin(tilt), -a * math.sin(tilt) + b * math.cos(tilt))
            d.path("M%s %s C%s %s %s %s %s %s" % (f(cx), f(py), f(cx + sgn * c1[0]), f(py + c1[1]), f(cx + sgn * c2[0]), f(py + c2[1]), f(cx), f(py)), sw=thin)


def symbol(cx, cy, colour, gtype, n, size):
    z = SIZES[size]
    family, kind = TYPES[gtype]
    path, pts, bottom = geo(family, cx, cy, z["s"])
    hb = z["band"] / 2
    if colour:
        d.path(path(0), stroke=colour, sw=z["band"])                # the garment's colour
    d.path(path(hb), sw=z["thin"])                                   # ink edges of the band
    d.path(path(-hb), sw=z["thin"])
    pattern(kind, family, pts(-hb - z["thin"] / 2), z["thin"] * 0.92, size == "big")
    leaves(cx, bottom + hb, n, z["k"], z["thin"])


# ---------- the almirah
for x0, y0, x1, y1 in CABINETS:
    d.rect(x0, y0, x1 - x0, y1 - y0, stroke=FRAME, sw=1.6)
for x0, y0, x1, y1 in list(SHELF.values()) + EMPTY:
    d.rect(x0, y0, x1 - x0, y1 - y0, stroke=FRAME, sw=1.6)
for x0, y0, x1, y1 in EMPTY:
    d.line([(x0, y0), (x1, y1)], stroke="#B9B6B3", sw=1.2)
    d.line([(x0, y1), (x1, y0)], stroke="#B9B6B3", sw=1.2)

# ---------- the garments
count = {}
for shelf, size, y, xa, xb, items in ROWS:
    for i, (colour, gtype, n) in enumerate(items):
        symbol(xa + (xb - xa) * i / (len(items) - 1), y, colour, gtype, n, size)
    count[shelf] = count.get(shelf, 0) + len(items)

d.save("svg/09-closet.svg")
print(count, "total", sum(count.values()))
