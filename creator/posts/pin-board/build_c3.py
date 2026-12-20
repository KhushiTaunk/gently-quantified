"""Instagram post 3, third draft (29 Nov 2026): "I turn my life into data stories."  A newcomer's map of the page.
Run: python3 -I build_c3.py [1 2]   (needs Google Chrome and a network connection for the fonts)

A collage, 2160 x 1350, cut into two slides, on a flat black band behind the title, with the rest of each slide covered by visuals. Every visual is a plain print with a white border;
only the keepers (the feelings from the library) are cut out along their outline. Nothing appears twice.
The October ride is one long print that crosses the seam between the slides.
  1 what I do: my days (four notebook pages), my cafes, my books, a month as a roller coaster
  2 coming up: a wardrobe as data, kites, a month as a board game or a night sky, and more pages"""
import math, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GQ = os.path.abspath(os.path.join(HERE, "..", ".."))
C2 = os.path.join(HERE, "..", "carousel-2-capture-develop-frame")
sys.path.insert(0, C2)
import build_c2 as B

W, H = 1080, 1350
INK, NIGHT, CREAM, YEL, HONEY, PINK, BLUE, GREEN, PURPLE, INDIGO, ORANGE = "#2A2622", "#141210", "#FFF8EA", "#F4D548", "#F3B146", "#EE7C8A", "#3F9BE0", "#6CBF4B", "#BF3E98", "#5B4DB3", "#F29A2E"
PH, SH, CUT, CAFE = GQ + "/dear-data/photo/", HERE + "/shots/", HERE + "/cut/", GQ + "/work-cafes/drawings/"
IMG = {  # key: (file, width, height)
    "clock": (PH + "05-radial-clock.jpg", 982, 984), "flowers": (PH + "04-flowers.jpg", 982, 984), "jenga": (PH + "13-jenga.jpg", 982, 984),
    "hex": (PH + "14-hexagons.jpg", 982, 984), "dna": (PH + "11-dna.jpg", 982, 984), "chem": (PH + "10-chemistry.jpg", 982, 984),
    "gave": (PH + "16-work-gave-back.jpg", 982, 984), "rhythm": (PH + "07-rhythm.jpg", 982, 984), "suns": (PH + "15-suns.jpg", 982, 984),
    "kites": (PH + "12-kites.jpg", 982, 984), "pyr": (PH + "03-pyramids.jpg", 982, 984), "closet": (PH + "09-closet.jpg", 1769, 886), "faces": (PH + "08-faces.jpg", 982, 984), "bookpanel": (SH + "book-open.png", 2800, 1800), "abacus": (PH + "06-abacus.jpg", 982, 984),
    "cafes": (SH + "cafes.png", 3200, 2000), "shelf": (SH + "shelf-b.png", 3000, 2000), "ride": (SH + "october.png", 3000, 2300),
    "snakes": (SH + "nov-snakes.png", 2800, 2000), "stars": (SH + "nov-stars.png", 2800, 2800),
    "roastea": (CAFE + "roastea.png", 1280, 960), "nerlu": (CAFE + "nerlu.png", 1280, 960), "champaca": (CAFE + "champaca.png", 1280, 960), "mara": (CAFE + "mara.png", 1280, 960),
    "keepers": (CUT + "keepers.png", 3000, 800), "c_suns": (CUT + "15-suns.png", 2000, 2000), "c_kites": (CUT + "12-kites.png", 2000, 2000),
    "c_pyr": (CUT + "03-pyramids.png", 2000, 2000), "c_faces": (CUT + "08-faces.png", 2000, 2000), "gown": (C2 + "/figma/drawing-3.png", 2160, 2700)}
KEEPER_X = [512, 755, 992, 1242, 1484, 1726, 1969, 2211, 2456]      # tense, mysterious, dark, sad, romantic, hopeful, adventurous, reflective, inspiring

_n = [0]
_dies = {}
def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")

def pic(x, y, w, h, key, crop):
    """The crop (x, y, w, h in the image's own pixels) drawn to fill the box."""
    path, iw, ih = IMG[key]
    return ('<svg x="%s" y="%s" width="%s" height="%s" viewBox="%s %s %s %s" preserveAspectRatio="xMidYMid slice"><image width="%s" height="%s" href="file://%s"/></svg>'
            % (f(x), f(y), f(w), f(h), crop[0], crop[1], crop[2], crop[3], iw, ih, path))

def ground(x, y, w, h, key, crop, dark=0, tint=None):
    """A full-bleed picture used as background for one part of the slide."""
    s = '<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/>%s' % (f(x), f(y), f(w), f(h), pic(x, y, w, h, key, crop))
    if dark:
        s += '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" fill-opacity="%s"/>' % (f(x), f(y), f(w), f(h), tint or NIGHT, dark)
    return (s, max(w, h), x + w / 2.0)

def panel(cx, cy, w, h, key, crop, rot=0, border=12, bc="#FFFFFF"):
    """A print with a stark border."""
    s = ('<g transform="translate(%s %s) rotate(%s)"><rect x="%s" y="%s" width="%s" height="%s" fill="%s" filter="url(#st)"/><rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/>%s</g>'
         % (f(cx), f(cy), rot, f(-w / 2 - border), f(-h / 2 - border), f(w + 2 * border), f(h + 2 * border), bc, f(-w / 2), f(-h / 2), f(w), f(h), pic(-w / 2, -h / 2, w, h, key, crop)))
    return (s, math.hypot(w, h) / 2.0 + border + 30, cx)

def grid4(cx, cy, size, items, rot=0, border=14, gap=8):
    """Four square pages in one white border, two by two."""
    c = (size - gap) / 2.0
    body = '<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF" filter="url(#st)"/>' % (f(-size / 2 - border), f(-size / 2 - border), f(size + 2 * border), f(size + 2 * border))
    for i, (key, crop) in enumerate(items):
        x = -size / 2 + (i % 2) * (c + gap); y = -size / 2 + (i // 2) * (c + gap)
        body += pic(x, y, c, c, key, crop)
    return ('<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(cx), f(cy), rot, body), size * .75 + border + 30, cx)

def diecut(cx, cy, w, h, key, crop, rot=0, edge=9, close=8):
    """A cut-out that follows the drawing's own outline: white edge, soft shadow. The picture must have a transparent background."""
    fid = "die%d_%d" % (edge, close)
    _dies[fid] = (edge, close)
    s = ('<g transform="translate(%s %s) rotate(%s)"><g filter="url(#%s)">%s</g></g>' % (f(cx), f(cy), rot, fid, pic(-w / 2, -h / 2, w, h, key, crop)))
    return (s, math.hypot(w, h) / 2.0 + edge + 40, cx)

def keeper(cx, cy, i, size=150, rot=0):
    return diecut(cx, cy, size, size * 200 / 190.0, "keepers", (KEEPER_X[i] - 95, 50, 190, 200), rot, edge=8, close=7)

def strip(cx, top, w, items, rot=0, gap=12, bc=NIGHT):
    """A strip of square prints, one under the other, like a contact strip."""
    n = len(items); ph = w - 2 * gap; hh = gap + n * (ph + gap)
    body = '<rect x="%s" y="0" width="%s" height="%s" fill="%s" filter="url(#st)"/>' % (f(-w / 2), f(w), f(hh), bc)
    for i, (key, crop) in enumerate(items):
        y = gap + i * (ph + gap)
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/>%s' % (f(-w / 2 + gap), f(y), f(ph), f(ph), pic(-w / 2 + gap, y, ph, ph, key, crop))
    return ('<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(cx), f(top), rot, body), hh + w, cx)

def pill(cx, cy, text, rot=0, fill=PINK, ink="#FFFFFF", size=24):
    w = len(text) * size * .74 + 46; h = size + 26
    s = ('<g transform="translate(%s %s) rotate(%s)"><rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" filter="url(#tp)"/>'
         '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="none" stroke="%s" stroke-opacity=".75" stroke-width="2" stroke-dasharray="5 6"/>'
         '<text x="0" y="%s" text-anchor="middle" font-family="Sora,sans-serif" font-size="%s" font-weight="600" letter-spacing="%s" fill="%s">%s</text></g>'
         % (f(cx), f(cy), rot, f(-w / 2), f(-h / 2), f(w), f(h), f(h / 2), fill, f(-w / 2 + 5), f(-h / 2 + 5), f(w - 10), f(h - 10), f(h / 2 - 5), ink,
            f(size * .36), size, f(size * .1), ink, text.upper()))
    return (s, w / 2.0 + 30, cx)

def burst(cx, cy, r, lines, rot=0, fill=YEL, ink=INK, size=24):
    pts = []
    for i in range(32):
        a = math.pi * i / 16.0; rr = r if i % 2 == 0 else r * .82
        pts.append("%s %s" % (f(rr * math.cos(a)), f(rr * math.sin(a))))
    t = "".join('<text x="0" y="%s" text-anchor="middle" font-family="\'DynaPuff\',sans-serif" font-size="%s" font-weight="600" fill="%s">%s</text>'
                % (f((i - (len(lines) - 1) / 2.0) * size * 1.08 + size * .34), size, ink, ln.upper()) for i, ln in enumerate(lines))
    return ('<g transform="translate(%s %s) rotate(%s)"><path d="M%s Z" fill="%s" filter="url(#tp)"/>%s</g>' % (f(cx), f(cy), rot, " L".join(pts), fill, t), r + 30, cx)

def star(cx, cy, r, fill=PINK, rot=0, points=5, inner=.46):
    pts = []
    for i in range(points * 2):
        a = math.pi * i / points - math.pi / 2; rr = r if i % 2 == 0 else r * inner
        pts.append("%s %s" % (f(rr * math.cos(a)), f(rr * math.sin(a))))
    return ('<path transform="translate(%s %s) rotate(%s)" d="M%s Z" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" filter="url(#tp)"/>' % (f(cx), f(cy), rot, " L".join(pts), fill, fill, f(r * .16)), r + 20, cx)

def paper(x0, x1, y0, y1, fill=CREAM, seed=5, side="right"):
    """A band of torn paper: one long edge is uneven."""
    rnd = random.Random(seed); n = int((y1 - y0) / 26)
    xe = x1 if side == "right" else x0
    edge = [(xe + rnd.uniform(-7, 7), y0 + (y1 - y0) * i / float(n)) for i in range(n + 1)]
    other = x0 if side == "right" else x1
    d = "M%s %s " % (f(other), f(y0)) + " ".join("L%s %s" % (f(x), f(y)) for x, y in edge) + " L%s %s Z" % (f(other), f(y1))
    return ('<path d="%s" fill="%s" filter="url(#st)"/>' % (d, fill), (y1 - y0), (x0 + x1) / 2.0)

def rule(x0, y0, x1, y1, w=10, c="#FFFFFF"):
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"/>' % (f(x0), f(y0), f(x1), f(y1), c, w), abs(x1 - x0) + abs(y1 - y0), (x0 + x1) / 2.0)

def defs():
    d = ('<filter id="st" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="9" stdDeviation="9" flood-color="#0B0906" flood-opacity=".42"/></filter>'
         '<filter id="tp" x="-20%" y="-50%" width="140%" height="220%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#0B0906" flood-opacity=".38"/></filter>'
         '<filter id="rough" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n"/>'
         '<feDisplacementMap in="SourceGraphic" in2="n" scale="12" xChannelSelector="R" yChannelSelector="G"/></filter>')
    for fid, (edge, close) in _dies.items():
        d += ('<filter id="%s" x="-25%%" y="-25%%" width="150%%" height="160%%" color-interpolation-filters="sRGB">'
              '<feMorphology in="SourceAlpha" operator="dilate" radius="%s" result="big"/><feMorphology in="big" operator="erode" radius="%s" result="shape"/>'
              '<feGaussianBlur in="shape" stdDeviation="1.2" result="soft"/><feComponentTransfer in="soft" result="hard"><feFuncA type="linear" slope="6" intercept="-2.5"/></feComponentTransfer>'
              '<feFlood flood-color="#FFFFFF"/><feComposite in2="hard" operator="in" result="base"/>'
              '<feDropShadow in="base" dx="0" dy="8" stdDeviation="8" flood-color="#0B0906" flood-opacity=".45" result="sh"/>'
              '<feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' % (fid, edge + close, close))
    return d

RIDE = (460, 1440, 2140, 660)                                    # the track of the October ride in october.png

def scene():
    """Everything, back to front, in the coordinates of the long collage (x 0..2160), on a flat black ground.
    Visuals are plain prints with a white border; only the keepers (the feelings) are cut out along their outline."""
    G, S, T = [], [], []; g, a, t = G.append, S.append, T.append     # grounds, prints, labels
    BAND = 430                                                       # flat black only behind the title; below it, all collage
    # ================= slide 1: what I do =================
    g(ground(0, BAND, 1080, H - BAND, "cafes", (186, 560, 1314, 1119)))          # the cafe map is the ground of the cover
    a(grid4(268, 700, 452, [("clock", (40, 40, 900, 900)), ("flowers", (30, 40, 900, 900)),
                            ("suns", (40, 40, 900, 900)), ("jenga", (40, 60, 880, 880))], rot=-3))
    a(panel(292, 1172, 470, 320, "shelf", (840, 440, 1660, 1129), rot=2))
    a(panel(845, 1300, 330, 220, "pyr", (0, 80, 982, 655), rot=-4))
    a(panel(1000, 1040, 830, 274, "ride", RIDE, rot=-2))                                   # October: crosses into slide 2
    a(keeper(524, 452, 5, 140, rot=-8))
    a(keeper(1012, 846, 4, 140, rot=8))
    a(keeper(560, 1000, 0, 140, rot=-6))
    t(pill(150, 468, "my days", rot=-4, fill=ORANGE))
    t(pill(860, 470, "my cafes", rot=3, fill=BLUE))
    t(pill(180, 1012, "my books", rot=-3, fill=PURPLE))
    t(pill(770, 1214, "a month as a roller coaster", rot=-2, fill=PINK, size=20))
    # ================= slide 2: coming up =================
    X = 1080
    g(ground(X, BAND, 1080, H - BAND, "dna", (40, 100, 900, 767)))               # the DNA page is the ground of slide 2
    a(panel(X + 828, 190, 450, 225, "closet", (0, 0, 1769, 886), rot=3))
    a(panel(X + 770, 540, 470, 224, "kites", (0, 20, 982, 468), rot=-3))
    a(panel(X + 262, 610, 420, 432, "snakes", (340, 560, 1150, 1180), rot=-3))
    a(panel(X + 820, 880, 290, 290, "stars", (960, 605, 600, 600), rot=4))
    a(panel(X + 640, 1232, 330, 300, "hex", (120, 120, 760, 690), rot=-3))
    a(panel(X + 205, 1300, 330, 250, "chem", (40, 60, 900, 680), rot=3))
    a(panel(X + 975, 1215, 230, 260, "abacus", (200, 0, 760, 860), rot=5))
    a(keeper(X + 520, 360, 1, 140, rot=-6))
    a(keeper(X + 70, 890, 3, 136, rot=8))
    a(keeper(X + 1010, 680, 6, 140, rot=6))
    a(keeper(X + 500, 900, 2, 136, rot=5))
    a(keeper(X + 860, 1060, 8, 140, rot=-5))
    a(keeper(X + 420, 1330, 7, 136, rot=-4))
    t(pill(X + 822, 342, "a wardrobe as data", rot=3, fill=YEL, ink=NIGHT, size=20))
    t(pill(X + 760, 676, "my notebook, by hand", rot=-3, fill=ORANGE, size=20))
    t(pill(X + 262, 852, "a month as a board game", rot=3, fill=INDIGO, size=20))
    t(pill(X + 815, 1046, "or as a night sky", rot=-3, fill=GREEN, ink=NIGHT, size=20))
    return G + S + T

def letters(text, size, color, seed, shadow=NIGHT, spin=5.0):
    rnd = random.Random(seed); out = ""
    for ch in text:
        if ch == " ":
            out += '<span style="display:inline-block;width:%dpx"></span>' % (size * .3)
        else:
            out += '<span style="display:inline-block;transform:rotate(%sdeg) translateY(%spx)">%s</span>' % (f(rnd.uniform(-spin, spin)), f(rnd.uniform(-5, 5)), ch)
    sh = "text-shadow:5px 6px 0 %s;" % shadow if shadow else ""
    return '<span style="color:%s;%s">%s</span>' % (color, sh, out)

STYLE = ("<style>.lt{position:absolute;font:700 86px/1 'DynaPuff',sans-serif;white-space:nowrap;isolation:isolate}"
         ".sw{position:relative;display:inline-block;padding:0 16px}.sw::before{content:'';position:absolute;inset:-2px -6px -8px -6px;background:var(--c);border-radius:14px 26px 18px 30px;"
         "transform:rotate(-1.4deg);filter:url(#rough);z-index:-1}"
         ".tag{position:absolute;font:600 24px/1 'Sora',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#141210;background:#F3B146;padding:9px 16px 8px;border-radius:999px}"
         ".hand{position:absolute;font:500 36px/1.2 'Shantell Sans',cursive;color:#FFF8EA;text-shadow:2px 3px 0 #141210}</style>")

def head(i):
    if i == 0:
        return (STYLE + '<div class="tag" style="left:80px;top:74px;transform:rotate(-2deg)">On this page</div>'
                '<div class="lt" style="left:76px;top:150px">%s</div>'
                '<div class="lt" style="left:76px;top:262px">%s <span class="sw" style="--c:%s">%s</span></div>'
                % (letters("I TURN MY LIFE", 86, CREAM, 3, shadow=None), letters("INTO", 86, CREAM, 5, shadow=None), YEL, letters("DATA STORIES", 86, NIGHT, 7, shadow=None, spin=3.5)))
    return (STYLE + '<div class="tag" style="left:64px;top:70px;transform:rotate(-2deg)">Next</div>'
            '<div class="lt" style="left:60px;top:140px;font-size:96px"><span class="sw" style="--c:%s">%s</span></div>'
            '<div class="lt" style="left:110px;top:250px;font-size:96px">%s</div>'
            '<div class="hand" style="left:250px;top:266px;transform:rotate(-3deg);text-shadow:none;font-size:29px;color:#F3B146">one story at a time.<br>follow along.</div>'
            % (YEL, letters("COMING", 96, NIGHT, 11, shadow=None, spin=3.5), letters("UP", 96, CREAM, 13, shadow=None)))

def slide(i):
    _n[0] = 0; _dies.clear()
    body = "".join(s for (s, r, cx) in scene() if cx + r > i * W and cx - r < (i + 1) * W)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s</defs><g transform="translate(%d 0)">%s</g></svg>'
           % (W, H, W, H, defs(), -i * W, body))
    return B.page(NIGHT, [svg], head(i))

NAMES = ["1-what-i-do", "2-coming-up"]
if __name__ == "__main__":
    for k in (sys.argv[1:] or ["1", "2"]):
        i = int(k) - 1
        html = os.path.join(HERE, "slide-%s.html" % k)
        open(html, "w").write(slide(i))
        assert "—" not in open(html).read()
        subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=9000", "--run-all-compositor-stages-before-draw",
                        "--window-size=%d,%d" % (W, H), "--screenshot=" + os.path.join(HERE, NAMES[i] + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
        print("wrote", NAMES[i] + ".png")
