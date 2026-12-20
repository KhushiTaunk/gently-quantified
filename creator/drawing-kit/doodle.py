"""doodle.py - a small hand-drawn SVG kit for redrawing Khushi's Dear Data pages.

You describe clean geometry (rects, circles, polygons, lines, arcs, text). The kit renders it as a doodle:
ink lines get a gentle hand wobble, fills look like coloured pencil, labels use a handwriting font.

    from doodle import Doodle, PAL
    d = Doodle(1000, 1000, seed=7)
    d.rect(100, 100, 80, 60, fill="work")          # pencil-filled box with ink outline
    d.circle(300, 130, 30, fill="food")
    d.poly([(400,160),(440,90),(480,160)], fill="clean")
    d.line([(100,220),(480,220)])                  # ink line (polyline)
    d.dot(300, 260, 5, "self")                     # small solid dot (unachieved-task marker)
    d.text(290, 300, "9th July", size=22)
    d.save("out.svg")

Coordinates are in a W x H canvas, origin top-left. Category colours are fixed: see PAL.
"""
import math, random

INK = "#2A2622"
PAL = {"work": "#F29A2E", "self": "#EE7C8A", "food": "#6CBF4B", "clean": "#3F9BE0", "workout": "#BF3E98", "misc": "#5B4DB3",
       "grey": "#A9A7A4", "yellow": "#F4D548", "red": "#B5303A", "coral": "#F4977A", "navy": "#2F4FB5", "sky": "#55B6EE",
       "dkgreen": "#2F8F5B", "olive": "#8CB84A", "wood": "#D9A05B", "paper": "#FFFFFF"}
FONT = "'Shantell Sans','Bradley Hand','Noteworthy','Comic Sans MS',cursive"


def _f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


class Doodle:
    def __init__(self, w=1000, h=1000, seed=1, wobble=4.0):
        self.w, self.h, self.seed, self.wobble = w, h, seed, wobble
        self.rnd = random.Random(seed)
        self.fills, self.inks, self.texts, self.colors = [], [], [], {}

    # ---------- colour helpers
    def col(self, c):
        return PAL.get(c, c)

    def _fill_ref(self, c):
        hexc = self.col(c)
        if hexc not in self.colors:
            self.colors[hexc] = "pc%d" % len(self.colors)
        return "url(#%s)" % self.colors[hexc]

    # ---------- primitives (ideal geometry; wobble is applied at render time)
    def path(self, d, fill=None, stroke=INK, sw=2.2, dash=None, opacity=1, solid=False):
        """Raw SVG path. fill: colour key/hex for pencil fill, None for no fill. solid=True gives a flat (non-pencil) fill."""
        if fill:
            f = self.col(fill) if solid else self._fill_ref(fill)
            self.fills.append('<path d="%s" fill="%s"%s/>' % (d, f, "" if opacity == 1 else ' opacity="%s"' % opacity))
        if stroke:
            extra = (' stroke-dasharray="%s"' % dash) if dash else ""
            self.inks.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (d, self.col(stroke), _f(sw), extra))

    def line(self, pts, stroke=INK, sw=2.2, dash=None, smooth=False):
        """Open polyline through pts. smooth=True draws a curve through the points."""
        self.path(self._d(pts, False, smooth), None, stroke, sw, dash)

    def poly(self, pts, fill=None, stroke=INK, sw=2.2, smooth=False, dash=None, solid=False):
        """Closed polygon (or closed smooth blob if smooth=True)."""
        self.path(self._d(pts, True, smooth), fill, stroke, sw, dash, solid=solid)

    def rect(self, x, y, w, h, fill=None, stroke=INK, sw=2.2, r=0, level=None, dash=None, solid=False):
        """Box. level (0..1) fills only the bottom part of the box (a 'how much was achieved' box)."""
        if r:
            d = "M%s %s h%s q%s 0 %s %s v%s q0 %s %s %s h%s q%s 0 %s %s v%s q0 %s %s %s z" % (
                _f(x + r), _f(y), _f(w - 2 * r), _f(r), _f(r), _f(r), _f(h - 2 * r), _f(r), _f(-r), _f(r),
                _f(-(w - 2 * r)), _f(-r), _f(-r), _f(-r), _f(-(h - 2 * r)), _f(-r), _f(r), _f(-r))
        else:
            d = "M%s %s h%s v%s h%s z" % (_f(x), _f(y), _f(w), _f(h), _f(-w))
        if fill and level is not None:
            lv = max(0.0, min(1.0, level))
            if lv > 0:
                self.path("M%s %s h%s v%s h%s z" % (_f(x), _f(y + h * (1 - lv)), _f(w), _f(h * lv), _f(-w)), fill, None, solid=solid)
                if lv < 0.98:
                    self.line([(x, y + h * (1 - lv)), (x + w, y + h * (1 - lv))], sw=sw * 0.7)
            self.path(d, None, stroke, sw, dash)
        else:
            self.path(d, fill, stroke, sw, dash, solid=solid)

    def circle(self, cx, cy, r, fill=None, stroke=INK, sw=2.2, dash=None, solid=False):
        self.ellipse(cx, cy, r, r, fill, stroke, sw, dash, solid=solid)

    def ellipse(self, cx, cy, rx, ry, fill=None, stroke=INK, sw=2.2, dash=None, rot=0, solid=False):
        pts = []
        for i in range(24):
            a = 2 * math.pi * i / 24
            x, y = rx * math.cos(a), ry * math.sin(a)
            if rot:
                c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
                x, y = x * c - y * s, x * s + y * c
            pts.append((cx + x, cy + y))
        self.path(self._d(pts, True, True), fill, stroke, sw, dash, solid=solid)

    def arc(self, cx, cy, r, a0, a1, stroke=INK, sw=2.2, dash=None):
        """Open arc. Angles in degrees, 0 = 12 o'clock, clockwise."""
        self.line(self._arc_pts(cx, cy, r, a0, a1), stroke, sw, dash, smooth=True)

    def wedge(self, cx, cy, r0, r1, a0, a1, fill=None, stroke=INK, sw=2.0, solid=False):
        """Ring segment between radii r0 < r1 and angles a0 < a1 (degrees, 0 = 12 o'clock, clockwise). r0=0 gives a pie slice."""
        outer = self._arc_pts(cx, cy, r1, a0, a1)
        inner = self._arc_pts(cx, cy, r0, a1, a0) if r0 > 0 else [(cx, cy)]
        self.path(self._d(outer + inner, True, False), fill, stroke, sw, solid=solid)

    def dot(self, x, y, r=4, color=INK):
        self.fills.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (_f(x), _f(y), _f(r), self.col(color)))

    def text(self, x, y, s, size=20, anchor="middle", rot=0, color=INK, weight=400, italic=False):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        tr = ' transform="rotate(%s %s %s)"' % (_f(rot), _f(x), _f(y)) if rot else ""
        self.texts.append('<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s" font-weight="%s"%s%s>%s</text>' % (
            _f(x), _f(y), _f(size), anchor, self.col(color), weight, ' font-style="italic"' if italic else "", tr, s))

    # ---------- geometry helpers
    def _arc_pts(self, cx, cy, r, a0, a1):
        n = max(3, int(abs(a1 - a0) / 6) + 2)
        return [(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]

    def polar(self, cx, cy, r, a):
        """Point at radius r and angle a (degrees, 0 = 12 o'clock, clockwise)."""
        return (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))

    def _d(self, pts, closed, smooth):
        if not smooth:
            return "M" + " L".join("%s %s" % (_f(x), _f(y)) for x, y in pts) + (" Z" if closed else "")
        n = len(pts)
        def P(i):
            return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
        d = "M%s %s" % (_f(pts[0][0]), _f(pts[0][1]))
        for i in range(n if closed else n - 1):
            p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += " C%s %s %s %s %s %s" % (_f(c1[0]), _f(c1[1]), _f(c2[0]), _f(c2[1]), _f(p2[0]), _f(p2[1]))
        return d + (" Z" if closed else "")

    # ---------- render
    def _pattern(self, hexc, pid):
        """Coloured-pencil texture as pure vector (scales cleanly at any size): a soft base tint, darker strokes of the
        same colour, and thin paper-white flecks where the pencil skipped."""
        r = random.Random(hash(hexc) & 0xffff)
        T = 64
        lines = []
        y = -4.0
        while y < T + 4:
            y += r.uniform(2.6, 4.2)
            x0, x1 = -6, T + 6
            mid = (x0 + x1) / 2 + r.uniform(-8, 8)
            lines.append('<path d="M%s %s Q%s %s %s %s" stroke="%s" stroke-width="%s" opacity="%s" fill="none" stroke-linecap="round"/>' % (
                x0, _f(y + r.uniform(-.8, .8)), _f(mid), _f(y + r.uniform(-1.6, 1.6)), x1, _f(y + r.uniform(-.8, .8)), hexc,
                _f(r.uniform(1.9, 3.1)), _f(r.uniform(.45, .85))))
        y = -2.0
        while y < T + 2:
            y += r.uniform(4.5, 9.5)
            xa = r.uniform(-6, T * 0.5); xb = xa + r.uniform(T * 0.35, T * 0.9)
            lines.append('<path d="M%s %s L%s %s" stroke="#fff" stroke-width="%s" opacity="%s" fill="none" stroke-linecap="round"/>' % (
                _f(xa), _f(y), _f(xb), _f(y + r.uniform(-1.2, 1.2)), _f(r.uniform(.7, 1.3)), _f(r.uniform(.35, .7))))
        return ('<pattern id="%s" width="%d" height="%d" patternUnits="userSpaceOnUse" patternTransform="rotate(%d)">'
                '<rect width="%d" height="%d" fill="%s" opacity=".6"/>%s</pattern>') % (pid, T, T, r.choice([-38, -44, -52, -33]), T, T, hexc, "".join(lines))

    def svg(self, standalone=True):
        defs = "".join(self._pattern(h, p) for h, p in self.colors.items())
        s = self.seed
        defs += ('<filter id="hand%d" x="-3%%" y="-3%%" width="106%%" height="106%%">'
                 '<feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="%d" result="n1"/>'
                 '<feDisplacementMap in="SourceGraphic" in2="n1" scale="%s" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
                 '<feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="1" seed="%d" result="n2"/>'
                 '<feDisplacementMap in="d1" in2="n2" scale="1.1" xChannelSelector="G" yChannelSelector="R"/></filter>') % (s, s, _f(self.wobble), s + 7)
        body = ('<g filter="url(#hand%d)"><g>%s</g>'
                '<g stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
                '<g font-family="%s">%s</g>') % (s, "".join(self.fills), "".join(self.inks), FONT, "".join(self.texts))
        head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"%s>' % (self.w, self.h, ' width="%d" height="%d"' % (self.w, self.h) if standalone else ' role="img"')
        return head + "<defs>" + defs + "</defs>" + body + "</svg>"

    def save(self, path):
        open(path, "w").write(self.svg())
        return path
