"""Instagram post 3, pin board variation (29 Nov 2026): the whole canvas is one cork board.
Run: python3 -I build_board.py [1 2]   (needs Google Chrome and a network connection for the fonts)

Two slides cut from one board, 2160 x 1350. Every sketch is a print pinned to the board, every caption is a small
paper card pinned beside it, the keepers are stickers pinned on top, and red thread runs pin to pin to tie the
pieces together. Nothing appears twice; the October ride is pinned across the seam."""
import math, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_c3 as C
B = C.B
W, H = 1080, 1350
INK, CREAM, YEL, HONEY, THREAD = "#2A2622", "#FFF8EA", "#F4D548", "#C98A1B", "#C8372D"
CORK, CORK_INK, WOOD = "#E6CCA4", "#A57C4E", "#CF9E62"
OUTLINE = 'stroke="#2A2622" stroke-width="2.4" stroke-linejoin="round" filter="url(#sk)"'      # every edge is drawn by hand
PINS = ["#D9503F", "#F3B146", "#3F9BE0", "#6CBF4B", "#BF3E98", "#00658C"]

def f(v):
    return C.f(v)

def at(cx, cy, rot, dx, dy):
    """A point given in an item's own frame (offset from its centre), on the board."""
    a = math.radians(rot)
    return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))

class Board:
    def __init__(self):
        self.items, self.pins, self.threads, self.named, self.frame = [], [], [], {}, ""

    def pin(self, x, y, color=None, size=11):
        self.pins.append((x, y, color or PINS[len(self.pins) % len(PINS)], size)); return (x, y)

    def print_(self, name, cx, cy, w, h, key, crop, rot=0, border=18, pins=1, color=None):
        s = ('<g transform="translate(%s %s) rotate(%s)"><rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#FFFFFF"/>%s'
             '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="none" %s/><rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#2A2622" stroke-opacity=".35" stroke-width="1.4" filter="url(#sk)"/></g>'
             % (f(cx), f(cy), rot, f(-w / 2 - border), f(-h / 2 - border), f(w + 2 * border), f(h + 2 * border), C.pic(-w / 2, -h / 2, w, h, key, crop),
                f(-w / 2 - border), f(-h / 2 - border), f(w + 2 * border), f(h + 2 * border), OUTLINE, f(-w / 2), f(-h / 2), f(w), f(h)))
        self.items.append((s, cx, max(w, h) / 2 + 40))
        if pins == 1:
            p = self.pin(*at(cx, cy, rot, 0, -h / 2 - border / 2 + 2), color=color)
        else:
            p = self.pin(*at(cx, cy, rot, -w / 2 + 30, -h / 2 - border / 2 + 2), color=color)
            self.pin(*at(cx, cy, rot, w / 2 - 30, -h / 2 - border / 2 + 2), color=color)
        self.named[name] = p

    def grid4(self, name, cx, cy, size, items, rot=0, border=18, gap=10):
        c = (size - gap) / 2.0; rows = (len(items) + 1) // 2
        gw, gh = size, rows * c + (rows - 1) * gap
        ox, oy = -gw / 2 - border, -gh / 2 - border
        body = '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#FFFFFF"/>' % (f(ox), f(oy), f(gw + 2 * border), f(gh + 2 * border))
        for i, (key, crop) in enumerate(items):
            x = -gw / 2 + (i % 2) * (c + gap); y = -gh / 2 + (i // 2) * (c + gap)
            body += C.pic(x, y, c, c, key, crop) + '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#2A2622" stroke-opacity=".35" stroke-width="1.4" filter="url(#sk)"/>' % (f(x), f(y), f(c), f(c))
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="none" %s/>' % (f(ox), f(oy), f(gw + 2 * border), f(gh + 2 * border), OUTLINE)
        self.items.append(('<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(cx), f(cy), rot, body), cx, size * .75))
        self.named[name] = self.pin(*at(cx, cy, rot, 0, -gh / 2 - border / 2 + 2))

    def card(self, name, cx, cy, lines, rot=0, size=30, w=None, color=CREAM, ink=INK, rule=True):
        """A small paper card with handwritten lines, pinned at the top."""
        lw = max(len(l) for l in lines) * size * .5 + 56
        w = w or lw; h = len(lines) * size * 1.25 + 44
        body = '<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="%s" %s/>' % (f(-w / 2), f(-h / 2), f(w), f(h), color, OUTLINE)
        if rule:
            body += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#E08B83" stroke-width="2" filter="url(#sk)"/>' % (f(-w / 2 + 14), f(-h / 2 + 24), f(w / 2 - 14), f(-h / 2 + 24))
        for i, l in enumerate(lines):
            y = -h / 2 + 30 + size * .95 + i * size * 1.25
            body += '<text x="0" y="%s" text-anchor="middle" font-family="\'Shantell Sans\',cursive" font-size="%s" font-weight="500" fill="%s">%s</text>' % (f(y), size, ink, l)
        self.items.append(('<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(cx), f(cy), rot, body), cx, w / 2 + 30))
        self.named[name] = self.pin(*at(cx, cy, rot, 0, -h / 2 + 12), size=9)

    def keeper(self, cx, cy, i, size=130, rot=0):
        s, r, _ = C.keeper(cx, cy, i, size, rot)
        s = s.replace('filter="url(#die8_7)"', 'filter="url(#dieflat)"')
        self.items.append((s, cx, size))
        self.pin(*at(cx, cy, rot, size * .08, -size * .2), size=8)

    def raw(self, s, cx, r):
        self.items.append((s, cx, r))

    def thread(self, a, b, sag=.07):
        (x1, y1), (x2, y2) = self.named[a], self.named[b]
        d = math.hypot(x2 - x1, y2 - y1)
        self.threads.append("M%s %s Q%s %s %s %s" % (f(x1), f(y1), f((x1 + x2) / 2), f((y1 + y2) / 2 + d * sag), f(x2), f(y2)))

    def svg(self, x0):
        keep = lambda cx, r: cx + r > x0 and cx - r < x0 + W
        body = "".join(s for s, cx, r in self.items if keep(cx, r))
        body += "".join('<path d="%s" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="2.6" transform="translate(2 4)"/><path d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (d, d, THREAD) for d in self.threads)
        for (x, y, c, r) in self.pins:
            if x + 30 > x0 and x - 30 < x0 + W:
                body += ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2A2622" stroke-width="2" stroke-linecap="round" filter="url(#sk)"/>' % (f(x + r * .3), f(y + r * .3), f(x + r * 1.15), f(y + r * 1.25))
                         + '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="#2A2622" stroke-width="2.2" filter="url(#sk)"/>' % (f(x), f(y), f(r), c)
                         + '<path d="M%s %s Q%s %s %s %s" fill="none" stroke="#FFFFFF" stroke-opacity=".85" stroke-width="%s" stroke-linecap="round"/>' % (
                             f(x - r * .55), f(y + r * .05), f(x - r * .5), f(y - r * .5), f(x + r * .05), f(y - r * .58), f(max(1.6, r * .22))))
        return body + self.frame

BOARD_DEFS = ('<filter id="sk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="7" result="n"/>'
              '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.4" xChannelSelector="R" yChannelSelector="G"/></filter>'
              '<pattern id="hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(-32)"><line x1="0" y1="6" x2="22" y2="6" stroke="#B8905F" stroke-opacity=".22" stroke-width="2"/>'
              '<line x1="4" y1="17" x2="15" y2="17" stroke="#B8905F" stroke-opacity=".16" stroke-width="2"/></pattern>'
              '<pattern id="woodgrain" width="40" height="14" patternUnits="userSpaceOnUse"><path d="M0 4 Q10 2 20 4 T40 4 M0 10 Q12 12 24 10 T40 10" fill="none" stroke="#8A5A2B" stroke-opacity=".5" stroke-width="1.4"/></pattern>'
              '<filter id="dieflat" x="-25%" y="-25%" width="150%" height="160%" color-interpolation-filters="sRGB">'
              '<feMorphology in="SourceAlpha" operator="dilate" radius="15" result="big"/><feMorphology in="big" operator="erode" radius="7" result="shape"/>'
              '<feGaussianBlur in="shape" stdDeviation="1.2" result="soft"/><feComponentTransfer in="soft" result="hard"><feFuncA type="linear" slope="6" intercept="-2.5"/></feComponentTransfer>'
              '<feMorphology in="hard" operator="dilate" radius="2" result="rim"/><feFlood flood-color="#2A2622"/><feComposite in2="rim" operator="in" result="ink"/>'
              '<feFlood flood-color="#FFFFFF"/><feComposite in2="hard" operator="in" result="base"/>'
              '<feMerge><feMergeNode in="ink"/><feMergeNode in="base"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
              '<filter id="flat" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#3A2614" flood-opacity=".32"/></filter>'
              '<filter id="soft"><feGaussianBlur stdDeviation="1.6"/></filter>'
              '<radialGradient id="pinhl" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".85"/><stop offset=".25" stop-color="#FFFFFF" stop-opacity=".25"/>'
              '<stop offset=".7" stop-color="#000000" stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity=".3"/></radialGradient>'
              '<filter id="cork" filterUnits="userSpaceOnUse" x="-20" y="-20" width="2200" height="1390">'
              '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5" result="n"/>'
              '<feColorMatrix in="n" type="matrix" values="0 0 0 0 .45  0 0 0 0 .29  0 0 0 0 .15  2.8 0 0 0 -1.45" result="dark"/>'
              '<feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="1" seed="9" result="m"/>'
              '<feColorMatrix in="m" type="matrix" values="0 0 0 0 .96  0 0 0 0 .86  0 0 0 0 .7  0 2.6 0 0 -1.5" result="light"/>'
              '<feTurbulence type="fractalNoise" baseFrequency=".004" numOctaves="2" seed="2" result="w"/>'
              '<feColorMatrix in="w" type="matrix" values="0 0 0 0 .55  0 0 0 0 .36  0 0 0 0 .18  0 0 1.2 0 -.5" result="wash"/>'
              '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="wash"/><feMergeNode in="dark"/><feMergeNode in="light"/></feMerge></filter>')

def scene():
    b = Board()
    rnd = random.Random(12); grain = ""
    for _ in range(1500):
        x, y, L, a = rnd.uniform(0, 2160), rnd.uniform(0, 1350), rnd.uniform(3, 9), rnd.uniform(0, math.pi)
        k = rnd.random()
        if k < .55:
            grain += 'M%s %sl%s %s' % (f(x), f(y), f(L * math.cos(a)), f(L * math.sin(a)))
        elif k < .85:
            grain += 'M%s %sq%s %s %s %s' % (f(x), f(y), f(L * .5), f(-L * .5), f(L), f(0))
        else:
            grain += 'M%s %sh.5' % (f(x), f(y))
    F = 24                                                              # the frame, drawn round the whole board
    bands = "M0 0H2160V%dH0Z M0 %dH2160V1350H0Z M0 0H%dV1350H0Z M%d 0H2160V1350H%dZ" % (F, 1350 - F, F, 2160 - F, 2160 - F)
    b.frame = ('<path d="%s" fill="%s"/><path d="%s" fill="url(#woodgrain)"/>' % (bands, WOOD, bands)
               + '<path d="M%d %dH%dV%dH%dZ" fill="none" %s/>' % (F, F, 2160 - F, 1350 - F, F, OUTLINE)
               + '<path d="M3 3H2157V1347H3Z" fill="none" %s/>' % OUTLINE)
    b.raw('<rect x="-20" y="-20" width="2200" height="1390" fill="%s"/><rect x="-20" y="-20" width="2200" height="1390" fill="url(#hatch)"/>'
          '<path d="%s" fill="none" stroke="%s" stroke-opacity=".55" stroke-width="1.6" stroke-linecap="round"/>' % (CORK, grain, CORK_INK), 1080, 3000)
    # ================= slide 1 =================
    title = ('<g transform="translate(345 222) rotate(-2)"><rect x="-325" y="-150" width="650" height="300" rx="4" fill="%s" stroke="#2A2622" stroke-width="2.4" filter="url(#sk)"/>'
             '<text x="-285" y="-82" font-family="Sora,sans-serif" font-size="22" font-weight="600" letter-spacing="3.5" fill="%s">ON THIS PAGE</text>'
             '<text x="-288" y="-8" font-family="\'DynaPuff\',sans-serif" font-size="58" font-weight="600" fill="%s">I turn my life</text>'
             '<rect x="-160" y="32" width="370" height="48" rx="8" fill="%s" transform="rotate(-1 30 56)"/>'
             '<text x="-288" y="72" font-family="\'DynaPuff\',sans-serif" font-size="58" font-weight="600" fill="%s">into data stories.</text>'
             '<text x="-286" y="122" font-family="\'Shantell Sans\',cursive" font-size="26" font-weight="500" fill="#5E5E5E">my days, my cafes, my books, my months</text></g>'
             % (CREAM, HONEY, INK, YEL, INK))
    b.raw(title, 345, 360)
    b.named["title"] = b.pin(*at(345, 222, -2, 0, -136), color=PINS[0], size=13)
    b.named["title_b"] = b.pin(*at(345, 222, -2, -270, 132), color=PINS[2], size=10)
    b.print_("cafes", 820, 296, 400, 290, "cafes", (560, 560, 1300, 943), rot=2)
    b.grid4("days", 272, 782, 420, [("clock", (40, 40, 900, 900)), ("flowers", (30, 40, 900, 900)), ("suns", (40, 40, 900, 900)),
                                    ("jenga", (40, 60, 880, 880)), ("faces", (30, 40, 920, 920)), ("pyr", (20, 40, 940, 940))], rot=-2)
    b.print_("shelf", 805, 640, 500, 250, "shelf", (300, 497, 2400, 1201), rot=2.5)
    b.print_("panel", 790, 912, 384, 258, "bookpanel", (280, 146, 2240, 1506), rot=-2)
    b.print_("ride", 1010, 1192, 900, 290, "ride", C.RIDE, rot=-1.5, pins=2)
    b.card("c_cafes", 972, 478, ["my cafes"], rot=4)
    b.card("c_days", 468, 452, ["my days"], rot=5)
    b.card("c_books", 972, 1004, ["my books"], rot=4)
    b.card("c_ride", 290, 1240, ["a month as", "a roller coaster"], rot=-3)
    b.keeper(600, 110, 5, 130, rot=-8)
    b.keeper(1036, 640, 4, 122, rot=8)
    b.keeper(520, 1160, 0, 122, rot=-6)
    # ================= slide 2 =================
    X = 1080
    come = ('<g transform="translate(%s 200) rotate(2)"><rect x="-245" y="-130" width="490" height="260" rx="4" fill="%s" stroke="#2A2622" stroke-width="2.4" filter="url(#sk)"/>'
            '<text x="-205" y="-62" font-family="Sora,sans-serif" font-size="22" font-weight="600" letter-spacing="3.5" fill="%s">NEXT</text>'
            '<rect x="-212" y="-40" width="340" height="66" rx="8" fill="%s" transform="rotate(-1.5 -40 -8)"/>'
            '<text x="-205" y="14" font-family="\'DynaPuff\',sans-serif" font-size="70" font-weight="600" fill="%s">Coming up</text>'
            '<text x="-203" y="80" font-family="\'Shantell Sans\',cursive" font-size="28" font-weight="500" fill="#5E5E5E">one story at a time.</text>'
            '<text x="-203" y="114" font-family="\'Shantell Sans\',cursive" font-size="28" font-weight="500" fill="#5E5E5E">follow along.</text></g>' % (f(X + 300), CREAM, HONEY, YEL, INK))
    b.raw(come, X + 300, 300)
    b.named["come"] = b.pin(*at(X + 300, 200, 2, 0, -118), color=PINS[0], size=13)
    b.named["come_b"] = b.pin(*at(X + 300, 200, 2, -205, 116), color=PINS[3], size=10)
    b.print_("closet", X + 800, 205, 440, 220, "closet", (0, 0, 1769, 886), rot=-2)
    b.print_("snakes", X + 285, 650, 370, 380, "snakes", (340, 560, 1150, 1180), rot=-2)
    b.print_("stars", X + 790, 575, 290, 290, "stars", (960, 605, 600, 600), rot=3)
    b.print_("kites", X + 730, 895, 420, 200, "kites", (0, 20, 982, 468), rot=-2)
    b.print_("hex", X + 545, 1160, 230, 200, "hex", (150, 150, 690, 600), rot=3)
    b.print_("chem", X + 800, 1168, 240, 196, "chem", (40, 80, 880, 720), rot=-3)
    b.print_("abacus", X + 1012, 1150, 170, 210, "abacus", (220, 0, 700, 860), rot=4)
    b.card("c_closet", X + 905, 360, ["a wardrobe as data"], rot=3, size=26)
    b.card("c_snakes", X + 330, 885, ["a month as", "a board game"], rot=-3, size=28)
    b.card("c_stars", X + 905, 748, ["or as a night sky"], rot=4, size=26)
    b.card("c_kites", X + 640, 1010, ["my notebook, by hand"], rot=-3, size=24)
    b.keeper(X + 565, 360, 1, 126, rot=-6)
    b.keeper(X + 70, 870, 3, 122, rot=8)
    b.keeper(X + 1030, 470, 6, 126, rot=6)
    b.keeper(X + 560, 740, 2, 122, rot=5)
    b.keeper(X + 1015, 990, 8, 126, rot=-5)
    b.keeper(X + 470, 990, 7, 118, rot=4)
    # ================= thread =================
    for a, c in [("title", "cafes"), ("title_b", "days"), ("days", "shelf"), ("shelf", "panel"), ("c_ride", "ride"),
                 ("come", "closet"), ("come_b", "snakes"), ("snakes", "stars")]:
        b.thread(a, c)
    return b

def slide(i):
    C._dies.clear()
    b = scene()
    body = b.svg(i * W)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s%s</defs><g transform="translate(%d 0)">%s</g></svg>'
           % (W, H, W, H, C.defs(), BOARD_DEFS, -i * W, body))
    return B.page(CORK, [svg], "")

NAMES = ["board-1-what-i-do", "board-2-coming-up"]
if __name__ == "__main__":
    for k in (sys.argv[1:] or ["1", "2"]):
        i = int(k) - 1
        html = os.path.join(HERE, "board-%s.html" % k)
        open(html, "w").write(slide(i))
        assert "—" not in open(html).read()
        subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=9000", "--run-all-compositor-stages-before-draw",
                        "--window-size=%d,%d" % (W, H), "--screenshot=" + os.path.join(HERE, NAMES[i] + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
        print("wrote", NAMES[i] + ".png")
