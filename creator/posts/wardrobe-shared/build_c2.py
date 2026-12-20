"""Instagram post 2, third draft (26 Nov 2026): "I turned my wardrobe into data."
Run: python3 -I build_c2.py [1 2 3 4 5]   (needs Google Chrome and a network connection for the fonts)

One story, five slides:
  1 the wardrobe itself, painted in watercolour from the page's own data (wardrobe.py)
  2 capture = the notebook spread, both pages, with the top rail up close
  3 how to read it = one painted dress and the symbol it became
  4 vibe code = the code that redraws the page, on a tablet that hangs from the same line
  5 for fun = a wall of other notebook pages
Everything hangs: clothes in the wardrobe, then a red clothes line with wooden pegs that runs through slides 2 to 5 and meets at the edges (LINE)."""
import math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GQ = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(GQ, "dear-data", "redraw"))
sys.path.insert(0, HERE)
from doodle import Doodle, PAL, INK
import wardrobe as WR

W, H = 1080, 1350
HONEY, NIGHT, LIGHT, GREY, THREAD, HEAD = "#F3B146", "#141210", "#F4EFE6", "#5E5E5E", "#D9503F", "#3F3B37"
LINE, SAG = 420, 18
PIECES = WR.TOTAL          # garments on the wardrobe page (counted from the redraw data)
SITE = os.path.abspath(os.path.join(GQ, "..", "khushitaunk-site", "public", "assets"))
PH = GQ + "/dear-data/photo/"
IMG = {"suns": PH + "15-suns.jpg", "flowers": PH + "04-flowers.jpg", "kites": PH + "12-kites.jpg", "jenga": PH + "13-jenga.jpg", "clock": PH + "05-radial-clock.jpg",
       "gave": PH + "16-work-gave-back.jpg", "faces": PH + "08-faces.jpg", "hex": PH + "14-hexagons.jpg", "closet": PH + "09-closet.jpg", "dna": PH + "11-dna.jpg",
       "closet_code": HERE + "/assets/closet-coded.png", "cases": HERE + "/assets/case-studies-top.jpg", "cases2": HERE + "/assets/case-studies-low.jpg",
       "bee": HERE + "/assets/bee.png"}
PAGES = 17                  # notebook pages photographed so far (dear-data/photo)
CODE_LINES = 267            # length of dear-data/redraw/draw_09_closet.py, the script that redraws the wardrobe page

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=DynaPuff:wght@500;600;700&family=JetBrains+Mono:wght@400;700&family=Shantell+Sans:wght@400;500;600&family=Sora:wght@400;500;600&display=block" rel="stylesheet">')
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden}.slide>svg{position:absolute;left:0;top:0}
.abs{position:absolute}.eyebrow{left:84px;top:89px;font:600 28px/1 'Sora',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#F3B146}
.h{left:80px;top:147px;font:600 60px/1.16 'DynaPuff',sans-serif}.sub{left:84px;top:238px;font:400 30px/1.4 'Sora',sans-serif}
.hl{background:linear-gradient(transparent 52%,var(--c) 52%,var(--c) 94%,transparent 94%);padding:0 4px;margin:0 -4px}"""
HAND = "'Shantell Sans','Bradley Hand',cursive"
SHADOW = '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#1b1408" flood-opacity=".22"/></filter>'

def ly(x):
    """Height of the drying line at x: it sags a little in the middle and meets LINE at both slide edges."""
    return LINE + SAG * math.sin(math.pi * max(0, min(W, x)) / W)

def thread(d, x0=-12, x1=W + 12):
    d.line([(x, ly(x)) for x in [x0 + (x1 - x0) * i / 24.0 for i in range(25)]], stroke=THREAD, sw=4.5, smooth=True)

def peg(d, x, tilt=0):
    """A wooden clothes peg sitting on the line at x."""
    y = ly(x)
    def R(px, py):
        a = math.radians(tilt); dx, dy = px - x, py - y
        return (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a))
    d.poly([R(x - 11, y - 30), R(x + 11, y - 30), R(x + 9, y + 44), R(x - 9, y + 44)], fill="wood", stroke=INK, sw=2.6)
    d.line([R(x - 11, y - 2), R(x + 11, y - 2)], stroke=INK, sw=2.4)
    d.line([R(x, y + 8), R(x, y + 44)], stroke=INK, sw=1.8)

def photo(x, y, w, h, key, fit="slice", bg="#FFFFFF", al="xMidYMid"):
    return ('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/><image x="%s" y="%s" width="%s" height="%s" preserveAspectRatio="%s %s" href="file://%s"/>'
            % (x, y, w, h, bg, x, y, w, h, al, fit, IMG[key]))

def peg_at(d, x, y, tilt=0):
    """A peg at any point (used where one print hangs from the print above it)."""
    def R(px, py):
        a = math.radians(tilt); dx, dy = px - x, py - y
        return (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a))
    d.poly([R(x - 10, y - 26), R(x + 10, y - 26), R(x + 8, y + 30), R(x - 8, y + 30)], fill="wood", stroke=INK, sw=2.4)
    d.line([R(x - 10, y - 2), R(x + 10, y - 2)], stroke=INK, sw=2.2)

def sheet(cx, top, w, ph, key, rot=0, pad=12, al="xMidYMid", inner=""):
    """A plain white-bordered print with its top edge at `top`, turned around its top centre."""
    x0 = cx - w / 2.0
    body = '<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="#FFFFFF" stroke="#E4DED2" stroke-width="1.5" filter="url(#sh)"/>' % (x0, top, w, ph + 2 * pad)
    body += photo(x0 + pad, top + pad, w - 2 * pad, ph, key, al=al)
    body += '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#E9E3D8" stroke-width="1.5"/>' % (x0 + pad, top + pad, w - 2 * pad, ph)
    return '<g transform="rotate(%s %s %s)">%s%s</g>' % (rot, cx, top, body, inner)

def garment(d, cx, cy, r, family, colour, leaves=1):
    """One wardrobe symbol in her grammar: the shape is the garment family, the outline its real colour, leaf pairs = how often it is worn."""
    if family == "triangle":
        pts = [(cx, cy - r), (cx + r * .95, cy + r * .78), (cx - r * .95, cy + r * .78)]
        d.poly(pts, stroke=colour, sw=7)
        for k in (.25, .5, .75):
            y = cy - r + (r * 1.78) * k * .92 + 6; hw = r * .95 * k * .78
            d.line([(cx - hw, y), (cx + hw, y)], sw=2)
        base = cy + r * .78
    elif family == "diamond":
        d.poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], stroke=colour, sw=7)
        for k in (.62, .3):
            d.poly([(cx, cy - r * k), (cx + r * k, cy), (cx, cy + r * k), (cx - r * k, cy)], sw=2)
        base = cy + r
    else:
        d.circle(cx, cy, r * .86, stroke=colour, sw=7)
        for k in (.56, .28):
            d.circle(cx, cy, r * k, sw=2)
        base = cy + r * .86
    d.line([(cx, base + 3), (cx, base + 14 + leaves * 15)], sw=2.4)
    for i in range(leaves):
        y = base + 16 + i * 15
        d.ellipse(cx - 11, y, 10, 5.5, sw=2, rot=18); d.ellipse(cx + 11, y, 10, 5.5, sw=2, rot=-18)


def print_(cx, w, ph, key, rot=0, cap="", pad=20, foot=74, fit="slice", top=None, inner=""):
    """A white-bordered print hanging from the line at cx. Returns (svg, box) where box = (x, y, w, h) of the picture area before rotation."""
    y0 = (ly(cx) + 10) if top is None else top
    x0 = cx - w / 2.0; h = pad + ph + foot
    body = '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#FFFFFF" stroke="#E4DED2" stroke-width="1.5" filter="url(#sh)"/>' % (x0, y0, w, h)
    if key:
        body += photo(x0 + pad, y0 + pad, w - 2 * pad, ph, key, fit)
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#E9E3D8" stroke-width="1.5"/>' % (x0 + pad, y0 + pad, w - 2 * pad, ph)
    if cap:
        body += '<text x="%s" y="%s" font-family="%s" font-size="30" text-anchor="middle" fill="%s">%s</text>' % (cx, y0 + pad + ph + foot * .62, HAND, GREY, cap)
    return '<g transform="rotate(%s %s %s)">%s%s</g>' % (rot, cx, ly(cx), body, inner), (x0 + pad, y0 + pad, w - 2 * pad, ph)

def layer(d, prefix):
    """A Doodle layer as its own svg, with ids renamed so two layers on one slide never share a pattern or filter id."""
    s = d.svg()
    return s.replace('id="pc', 'id="%spc' % prefix).replace("url(#pc", "url(#%spc" % prefix).replace('id="hand', 'id="%shand' % prefix).replace("url(#hand", "url(#%shand" % prefix)

def raw(body, defs=""):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s%s</defs>%s</svg>' % (W, H, W, H, SHADOW, defs, body)

def page(bg, layers, html):
    return ('<!doctype html><html><head><meta charset="utf-8">%s<style>%s</style></head><body><div class="slide" style="background:%s">%s%s</div></body></html>'
            % (FONTS, CSS, bg, "".join(layers), html))

def arrow(d, pts, color=GREY, sw=2.8):
    d.line(pts, stroke=color, sw=sw, smooth=True)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    for s in (2.6, -2.6):
        d.line([(x2, y2), (x2 - 20 * math.cos(a + s * .2), y2 - 20 * math.sin(a + s * .2))], stroke=color, sw=sw)

# the real symbol painter from the redraw script (shape, coloured outline, pattern, leaf pairs)
SYM = {}
exec(open(os.path.join(GQ, "dear-data", "redraw", "draw_09_closet.py")).read().split("# ---------- the almirah")[0], SYM)

def sym(d, cx, cy, colour, gtype, n, s):
    """One wardrobe symbol at any size, drawn on Doodle layer d."""
    keep = SYM["SIZES"]["big"]
    SYM["d"] = d
    SYM["SIZES"]["big"] = dict(s=s, band=s * .21, k=s / 25.0, thin=max(1.5, s * .062))
    SYM["symbol"](cx, cy, colour, gtype, n, "big")
    SYM["SIZES"]["big"] = keep

def crop(x, y, w, h, key, sx, sy, sw_, sh_, iw, ih):
    """A window onto part of a photo: the source box (sx, sy, sw_, sh_) in image pixels fills (x, y, w, h)."""
    return ('<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/><svg x="%s" y="%s" width="%s" height="%s" viewBox="%s %s %s %s" preserveAspectRatio="xMidYMid slice">'
            '<image width="%s" height="%s" href="file://%s"/></svg>' % (x, y, w, h, x, y, w, h, sx, sy, sw_, sh_, iw, ih, IMG[key]))

def paint(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s</defs>%s</svg>' % (W, H, W, H, WR.FILTERS, body)

# ------------------------------------------------------------------ 1: the wardrobe, painted from its own data
def s1():
    body = WR.wardrobe(62, 440, 956, 846, wall="full")
    html = ('<div class="abs eyebrow">A data story</div><div class="abs h" style="color:%s">I turned my wardrobe<br>into <span class="hl" style="--c:rgba(244,213,72,.8)">data.</span></div>'
            '<div class="abs sub" style="top:304px;color:%s">%d pieces. First by hand, then in code.</div>' % (HEAD, GREY, PIECES))
    return page("#FFFFFF", [paint(body)], html)

# ------------------------------------------------------------------ 2: capture = the notebook spread, both pages, hanging from one peg
def s2():
    back, front = Doodle(W, H, seed=21, wobble=3.0), Doodle(W, H, seed=22, wobble=2.4)
    back.line([(x, ly(x)) for x in [96 + (W + 12 - 96) * i / 24.0 for i in range(25)]], stroke=THREAD, sw=4.5, smooth=True)
    back.circle(92, ly(92), 9, fill=THREAD, stroke=INK, sw=2.4, solid=True)          # the pin the line starts from
    IW, IH = 1769, 886
    TILT, PX = 18, 196                                                               # the sheet swings from one peg near its corner
    w, pad = 1040, 16; pw = w - 2 * pad; ph = pw * IH / float(IW)
    x0, top = PX - 44, ly(PX) + 10
    body = '<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="#FFFFFF" stroke="#E4DED2" stroke-width="1.5" filter="url(#sh)"/>' % (x0, top, w, ph + 2 * pad)
    body += photo(x0 + pad, top + pad, pw, ph, "closet")
    body += '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#E9E3D8" stroke-width="1.5"/>' % (x0 + pad, top + pad, pw, ph)
    body += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#D9D2C5" stroke-width="2"/>' % (x0 + w / 2.0, top + pad, x0 + w / 2.0, top + pad + ph)   # the fold between the two pages
    out = '<g transform="rotate(%s %s %s)">%s</g>' % (TILT, PX, top, body)
    peg(front, PX, 6)
    def at(px, py):
        """A point of the photo (in photo pixels) -> where it lands on the slide."""
        k = pw / float(IW); x, y = x0 + pad + px * k - PX, top + pad + py * k - top
        a = math.radians(TILT)
        return (PX + x * math.cos(a) - y * math.sin(a), top + x * math.sin(a) + y * math.cos(a))
    # two notes in the corners the tilt leaves free
    front.text(836, 506, "a cross is a drawer", size=32, color=HEAD, weight=500)
    front.text(836, 546, "I kept shut", size=30, color=GREY)
    tx, ty = at(1180, 30)
    arrow(front, [(770, 570), (752, 606), (tx, ty - 6)], color="#8A857D", sw=2.6)
    front.text(236, 1232, "every box", size=32, color=HEAD, weight=500)
    front.text(236, 1272, "is a shelf of my wardrobe", size=30, color=GREY)
    bx, by = at(330, 872)
    arrow(front, [(236, 1188), (250, 1150), (bx, by + 8)], color="#8A857D", sw=2.6)
    html = ('<div class="abs eyebrow">First</div><div class="abs h" style="color:%s">I capture it by hand.</div>'
            '<div class="abs sub" style="color:%s">Two notebook pages. One symbol for every piece.</div>' % (HEAD, GREY))
    return page("#FFFFFF", [layer(back, "a"), raw(out), layer(front, "b")], html)

# ------------------------------------------------------------------ 3: how to read it = one painted dress, and the symbol it became
def s3():
    back, front = Doodle(W, H, seed=31, wobble=3.0), Doodle(W, H, seed=32, wobble=2.2)
    thread(back)
    dx = 226
    dress = WR.evening_gown(dx, ly(dx) + 84, ly(dx), s=.95)                                 # a floor-length one-shoulder evening gown
    # the symbol, on a small print pegged to the line
    cx, pw_, phh = 850, 316, 500; top = ly(cx) + 10
    card = ('<g transform="rotate(2 %s %s)"><rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#FFFFFF" stroke="#E4DED2" stroke-width="1.5" filter="url(#sh)"/></g>'
            % (cx, top, cx - pw_ / 2.0, top, pw_, phh))
    peg(front, cx, 2)
    sy = top + 178
    sym(front, cx + 4, sy, "#FFFA46", "ldress", 3, 86)                                    # vertical lines inside = a long dress in her key
    # the reading rules sit between the dress and its symbol
    notes = [(516, 500, "1. its shape", "a triangle is a dress", [(660, 508), (738, 516), (806, 574)]),
             (516, 624, "2. its outline", "the real colour", [(632, 632), (704, 634), (764, 652)]),
             (516, 748, "3. the lines inside", "the type of outfit", [(664, 752), (752, 740), (808, 680)]),
             (516, 906, "4. its leaves", "how often I wear it", [(660, 906), (738, 888), (800, 822)])]
    for (nx, ny, a, b, pts) in notes:
        front.text(nx, ny, a, size=32, color=HEAD, weight=500)
        front.text(nx, ny + 40, b, size=28, color=GREY)
        arrow(front, pts, color="#8A857D", sw=2.4)
    front.text(510, 828, "here, an evening gown", size=27, color="#C98A1B", weight=500)
    # the five shapes
    ky = 1178
    front.line([(84, ky - 96), (996, ky - 96)], stroke="#D8D2C7", sw=2, dash="3 9")
    front.text(84, ky - 54, "five shapes for five kinds of clothes, each with its own lines inside", size=28, color=GREY, anchor="start")
    for i, (c, t, name) in enumerate([("#DD8FA3", "ldress", "dress"), ("#669FC8", "kurti", "ethnic wear"), ("#DB9D5B", "crop", "top"),
                                      ("#34467E", "skirt", "bottom"), ("#A23C4E", "wscarf", "scarf")]):
        kx = 150 + i * 195
        sym(front, kx, ky + 30, c, t, 0, 38)
        front.text(kx, ky + 118, name, size=28, color=HEAD)
    html = ('<div class="abs eyebrow">How to read it</div><div class="abs h" style="color:%s">Every shape is one piece.</div>'
            '<div class="abs sub" style="color:%s">Each one says four things. Take this yellow gown.</div>' % (HEAD, GREY))
    return page("#FFFFFF", [layer(back, "a"), raw(card), paint(dress), layer(front, "b")], html)

# ------------------------------------------------------------------ 4: vibe code = the page as the code that redraws it
CODE = [(" # top-left shelf: jackets, dresses", None),
        (' ("A", "big", 108, 134, 939, [', None),
        ('   ("#F7DE96", "jacket", 2),', None),
        ('   ("#81AED2", "ldress", 2),', None),
        ('   ("#DD8FA3", "ldress", 1),', ("#DD8FA3", "ldress", 1)),
        ('   ("#F7BA3F", "sdress", 2),', None),
        ('   ("#FEFB53", "sdress", 2),', None),
        (" # ethnic wear, upper box: kurtis", None),
        (' ("D", "big", 486, 543, 955, [', None),
        ('   ("#314479", "kurti", 1),', None),
        ('   ("#669FC8", "kurti", 2),', ("#669FC8", "kurti", 2)),
        ('   ("#FCFA4D", "kurti", 3),', None),
        (" # crop tops, four packed rows", None),
        (' ("G", "small", 286, 1068, 1432, [', None),
        ('   ("#DB9D5B", "crop", 3),', ("#DB9D5B", "crop", 3)),
        ('   ("#3F7CA6", "crop", 1),', None),
        ('   ("#5D875F", "crop", 1),', None)]

def s4():
    import re
    back, front = Doodle(W, H, seed=41, wobble=3.0), Doodle(W, H, seed=42, wobble=2.6)
    thread(back)
    TW, TH, ROT = 940, 650, -1.6                                                    # the tablet hangs from two pegs, like everything else
    tx, ty = 540 - TW / 2.0, ly(540) + 16
    sx, sy, sw_, sh_ = tx + 24, ty + 24, TW - 48, TH - 48                           # its screen
    BAR, SPLIT = 46, 540                                                            # title bar; code on the left, what it draws on the right
    MONO = "'JetBrains Mono',monospace"
    dev = ('<rect x="%s" y="%s" width="%s" height="%s" rx="42" fill="#23201D" filter="url(#sh)"/><rect x="%s" y="%s" width="%s" height="%s" rx="40" fill="none" stroke="#4A453F" stroke-width="2"/>'
           % (tx, ty, TW, TH, tx + 3, ty + 3, TW - 6, TH - 6))
    dev += '<circle cx="540" cy="%s" r="4.5" fill="#4A453F"/>' % (ty + 12)
    dev += ('<clipPath id="scr"><rect x="%s" y="%s" width="%s" height="%s" rx="14"/></clipPath><g clip-path="url(#scr)">'
            '<rect x="%s" y="%s" width="%s" height="%s" fill="#1B1917"/><rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/><rect x="%s" y="%s" width="%s" height="%s" fill="#2E2A26"/>'
            % (sx, sy, sw_, sh_, sx, sy, sw_, sh_, sx + SPLIT, sy, sw_ - SPLIT, sh_, sx, sy, sw_, BAR))
    for i, c in enumerate(["#D9503F", "#F3B146", "#6CBF4B"]):
        dev += '<circle cx="%s" cy="%s" r="6.5" fill="%s"/>' % (sx + 24 + i * 22, sy + BAR / 2.0, c)
    dev += '<text x="%s" y="%s" font-family="%s" font-size="16" fill="#B9B2A6">draw_09_closet.py</text>' % (sx + 100, sy + BAR / 2.0 + 5.5, MONO)
    dev += '<text x="%s" y="%s" font-family="Sora,sans-serif" font-size="15" letter-spacing="1.5" fill="#B9B2A6">WHAT IT DRAWS</text>' % (sx + SPLIT + 22, sy + BAR / 2.0 + 5.5)
    FS, LH = 19, 29.0; CW = FS * .6
    lx, ly0 = sx + 20, sy + BAR + 44
    txt, glyphs = "", Doodle(W, H, seed=43, wobble=1.6)
    for i, (line, g) in enumerate(CODE):
        y = ly0 + i * LH
        if g:                                                                       # the line that is being read
            txt += '<rect x="%s" y="%s" width="%s" height="%s" fill="#38322C"/>' % (sx, y - 20, SPLIT, 27)
        col = "#7D766B" if line.strip().startswith("#") else ("#FFFFFF" if g else "#CFC8BC")
        txt += '<text x="%s" y="%s" xml:space="preserve" font-family="%s" font-size="%s" font-weight="%s" fill="%s">%s</text>' % (
            lx, y, MONO, FS, 700 if g else 400, col, line.replace("&", "&amp;").replace("<", "&lt;"))
        for m in re.finditer(r'"#([0-9A-F]{6})"', line):                            # every colour value sits on a chip of that colour
            hx = m.group(1); lum = (int(hx[0:2], 16) * 299 + int(hx[2:4], 16) * 587 + int(hx[4:6], 16) * 114) / 1000.0
            cx_ = lx + m.start() * CW
            txt += ('<rect x="%s" y="%s" width="%s" height="23" rx="4" fill="#%s"/><text x="%s" y="%s" font-family="%s" font-size="%s" font-weight="%s" fill="%s">%s</text>'
                    % (cx_ - 3, y - 17.5, 9 * CW + 6, hx, cx_, y, MONO, FS, 700 if g else 400, "#1B1917" if lum >= 120 else "#FFFFFF", m.group(0)))
    gx = sx + SPLIT + (sw_ - SPLIT) / 2.0 + 18
    for k, (i, (line, g)) in enumerate([(i, c) for i, c in enumerate(CODE) if c[1]]):
        y = ly0 + i * LH - 7; gy = sy + BAR + 84 + k * 174
        glyphs.line([(lx + len(line) * CW + 12, y), (sx + SPLIT + 30, y), (gx - 70, gy)], stroke="#9A938A", sw=2, dash="3 8")
        sym(glyphs, gx, gy, g[0], g[1], g[2], 40)
    dev += txt + '</g>'
    out = '<g transform="rotate(%s 540 %s)">%s%s</g>' % (ROT, ty, dev, layer(glyphs, "g"))
    peg(front, 250, ROT); peg(front, 830, ROT)
    ny = ty + TH + 86
    front.text(540, ny, "one line of code is one piece:", size=30, color=GREY)
    front.text(540, ny + 46, "its colour, what it is, how often I wear it", size=33, color="#C98A1B", weight=500)
    html = ('<div class="abs eyebrow">Then</div><div class="abs h" style="color:%s">I vibe code it.</div>'
            '<div class="abs sub" style="color:%s">%d lines of Python redraw all %d pieces.</div>' % (HEAD, GREY, CODE_LINES, PIECES))
    return page("#FFFFFF", [layer(back, "a"), raw(out), layer(front, "b")], html)

# ------------------------------------------------------------------ 5: for fun = a wall of other notebook pages, more of them below the edge
def s5():
    back, front = Doodle(W, H, seed=51, wobble=3.0), Doodle(W, H, seed=52, wobble=2.4)
    thread(back)
    w, pad = 322, 12; ph = w - 2 * pad; hh = ph + 2 * pad
    cols = [190, 540, 890]
    rows = [["flowers", "suns", "jenga"], ["clock", "gave", "dna"], ["kites", "faces", "hex"]]
    rots = [[-2, 1.5, -1.5], [1.5, -2, 2], [-1.5, 2, -1]]
    out = [[], [], []]
    for c, cx in enumerate(cols):
        top = ly(cx) + 8
        for r in range(3):
            out[r].append(sheet(cx, top, w, ph, rows[r][c], rot=rots[r][c], pad=pad))
            (peg(front, cx, rots[r][c]) if r == 0 else peg_at(front, cx, top + 2, rots[r][c]))
            top += hh + 8
    svg = "".join(out[2] + out[1] + out[0])
    html = ('<div class="abs eyebrow">And the rest</div><div class="abs h" style="color:%s">I capture my days as data,<br><span class="hl" style="--c:rgba(244,213,72,.8)">for fun.</span></div>'
            '<div class="abs sub" style="top:304px;color:%s">By hand, in a notebook. %d pages so far.</div>' % (HEAD, GREY, PAGES))
    return page("#FFFFFF", [layer(back, "a"), raw(svg), layer(front, "b")], html)

SLIDES = {"1": ("1-wardrobe", s1), "2": ("2-by-hand", s2), "3": ("3-how-to-read", s3), "4": ("4-vibe-code", s4), "5": ("5-for-fun", s5)}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if __name__ == "__main__":
    for k in (sys.argv[1:] or sorted(SLIDES)):
        name, fn = SLIDES[k]
        html = os.path.join(HERE, "slide-%s.html" % k)
        open(html, "w").write(fn())
        assert "—" not in open(html).read()
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw",
                        "--window-size=%d,%d" % (W, H), "--screenshot=" + os.path.join(HERE, name + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
        print("wrote", name + ".png")
