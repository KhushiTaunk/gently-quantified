"""Carousel 1 "Hello again", version 2 (25 Nov 2026): the slides carry a data story.
Run: python3 -I build_v2.py [3 4 5]   (needs Google Chrome and a network connection for the fonts)

Slides 1 and 2 are Khushi's own Figma edits (exported PNGs in this folder). This script draws 3, 4 and 5 with the
Gently Quantified doodle kit (dear-data/redraw/doodle.py), so they share the notebook hand.
One line runs through 3 -> 4 -> 5: it leaves each slide at the height where it enters the next.
Known facts used on slide 3: 39 posts on the page, the last on 12 Dec 2021. The spacing of the 39 peaks is NOT dated."""
import math, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "dear-data", "redraw"))
from doodle import Doodle, PAL, INK

W, H = 1080, 1350
HONEY, NIGHT, LIGHT, GREY, THREAD = "#F3B146", "#141210", "#F4EFE6", "#5E5E5E", "#D9503F"
HEAD = "#3F3B37"            # headings on the white slides: a step darker than her #5E5E5E, which read too light on slide 5
MOOD = ["#B5303A", "#8A6FE0", "#3F9BE0", "#EE7C8A", "#F4D548", "#6CBF4B", "#BF3E98", "#F29A2E"]
EXIT3, EXIT4 = 680, 900      # where the line leaves slide 3 and slide 4

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=DynaPuff:wght@500;600;700&family=Shantell+Sans:wght@400;500;600&family=Sora:wght@400;500;600&display=block" rel="stylesheet">')
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden}.slide>svg{position:absolute;left:0;top:0}
.abs{position:absolute}.eyebrow{left:84px;top:89px;font:600 28px/1 'Sora',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#F3B146}
.h{left:80px;top:147px;font:600 60px/1.16 'DynaPuff',sans-serif}.line{left:84px;font:400 30px/1.4 'Sora',sans-serif}
.hl{background:linear-gradient(transparent 52%,var(--c) 52%,var(--c) 94%,transparent 94%);padding:0 4px;margin:0 -4px}"""

DY = 110   # every drawing is shifted down by this much (the line still meets at the slide edges)

def page(bg, svg, html):
    svg = svg.replace("</defs>", '</defs><g transform="translate(0,%d)">' % DY, 1).replace("</svg>", "</g></svg>")
    return ('<!doctype html><html><head><meta charset="utf-8">%s<style>%s</style></head><body><div class="slide" style="background:%s">%s%s</div></body></html>'
            % (FONTS, CSS, bg, svg, html))

def sun(d, cx, cy, rc, tip, stroke=INK, sw=3, rays=(1, .7, .95, .55, .85), rot=8):
    """Her little sun: four quarters in the centre, five pencilled rays (how far each is filled = how bright)."""
    b0 = rc * 1.45
    for i, lv in enumerate(rays):
        a = rot + i * 72
        def pt(r, off):
            x, y = d.polar(cx, cy, r, a); nx, ny = math.cos(math.radians(a)), math.sin(math.radians(a))
            return (x + nx * off, y + ny * off)
        sh = b0 + (tip - b0) * .8
        outline = [pt(b0, -rc * .3), pt(sh, -rc * .52), pt(tip, 0), pt(sh, rc * .52), pt(b0, rc * .3)]
        f = b0 + (sh - b0) * lv
        d.poly([pt(b0, -rc * .3), pt(f, -rc * (.3 + .22 * lv)), pt(f, rc * (.3 + .22 * lv)), pt(b0, rc * .3)], fill="work", stroke=None)
        d.poly(outline, stroke=stroke, sw=sw * .8)
    for (a0, a1), c in zip([(270, 360), (0, 90), (90, 180), (180, 270)], ["self", "workout", "food", "clean"]):
        d.wedge(cx, cy, 0, rc, a0, a1, fill=c, stroke=stroke, sw=sw * .7)
    d.circle(cx, cy, rc * 1.2, stroke="red", sw=sw * .9)

def star(d, x, y, r, c=LIGHT):
    k = r * .24
    d.poly([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y), (x - k, y - k)], fill=c, stroke=None, solid=True)

# ------------------------------------------------------------------ 3: then I went quiet
def s3():
    d = Doodle(W, H, seed=3, wobble=3.2)
    r = random.Random(21)
    y0 = 830
    pts, tops = [(-10, y0)], []
    for i in range(39):                       # one peak per post: 39 posts, the last on 12 Dec 2021
        x = 52 + i * 9; h = r.choice([28, 40, 52, 66, 84, 104, 128]) * r.uniform(.8, 1.1)
        pts += [(x - 3.2, y0), (x, y0 - h), (x + 3.2, y0)]; tops.append((x, y0 - h))
    pts += [(404, y0), (930, y0), (950, 822), (966, 800), (980, 826), (1000, 770), (1016, 800), (1040, 730), (1056, 752), (1092, EXIT3 - 4)]
    d.line(pts, stroke=LIGHT, sw=4)
    cols = ["work", "self", "clean", "workout", "misc", "yellow", "food"]
    for i, (x, y) in enumerate(tops):
        d.dot(x, y - 10, 4.6, cols[(i * 3 + i // 4) % len(cols)])
    # years under the quiet stretch (Dec 2021 at x 404, Nov 2026 at x 940)
    for i, yr in enumerate(range(2022, 2027)):
        x = 405 + i * 109.8
        d.line([(x, y0 + 14), (x, y0 + 30)], stroke="#8E877C", sw=2.4)
        d.text(x, y0 + 66, str(yr), size=26, color="#8E877C")
    d.text(222, y0 - 176, "39 posts", size=42, color=LIGHT, weight=500)
    d.text(222, y0 + 66, "till Dec 2021", size=26, color="#8E877C")
    d.text(672, y0 - 40, "0 posts", size=42, color=LIGHT, weight=500)
    d.text(940, y0 + 122, "and now,", size=30, color=HONEY, weight=500)
    d.text(940, y0 + 160, "this one", size=30, color=HONEY, weight=500)
    d.line([(952, y0 + 84), (972, y0 + 52), (992, y0 + 22)], stroke=HONEY, sw=3, smooth=True)
    d.line([(976, y0 + 26), (993, y0 + 20), (994, y0 + 40)], stroke=HONEY, sw=3)
    # the night above the quiet line
    d.circle(742, 420, 54, fill="yellow", stroke=None)
    d.circle(768, 402, 49, fill=NIGHT, stroke=None, solid=True)
    for x, y, s in [(556, y0 - 96, 26), (590, y0 - 138, 34), (634, y0 - 190, 44)]:
        d.text(x, y, "z", size=s, color="#B9B2A6")
    for x, y, rr in [(470, 470, 9), (560, 350, 6), (880, 500, 8), (640, 540, 5), (830, 330, 6), (330, 380, 5)]:
        star(d, x, y, rr)
    sun(d, 990, 590, 20, 72, stroke=LIGHT, sw=2.6)
    html = ('<div class="abs eyebrow">Then</div><div class="abs h" style="color:%s">I went quiet.</div>'
            '<div class="abs" style="left:84px;top:1244px;font:400 22px/1.4 \'Sora\',sans-serif;color:#8E877C">Source: my own grid. 39 posts, the last on 12 Dec 2021.</div>' % LIGHT)
    return page(NIGHT, d.svg(), html)

# ------------------------------------------------------------------ 4: now I'm starting again
def spine(d, x, base, w, h, cols, lean=0):
    def R(px, py):
        if not lean: return (px, py)
        a = math.radians(lean); ox, oy = x, base
        return (ox + (px - ox) * math.cos(a) - (py - oy) * math.sin(a), oy + (px - ox) * math.sin(a) + (py - oy) * math.cos(a))
    top = 30; band = (h - top - 12) / 6.0
    d.poly([R(x, base - h), R(x + w, base - h), R(x + w, base - h + top), R(x, base - h + top)], fill=cols[0], stroke=None)
    for i in range(6):
        y = base - h + top + 6 + i * band
        d.poly([R(x + 5, y), R(x + w - 5, y), R(x + w - 5, y + band - 4), R(x + 5, y + band - 4)], fill=cols[(i + 1) % len(cols)], stroke=None)
    d.poly([R(x, base - h), R(x + w, base - h), R(x + w, base), R(x, base)], sw=3.2)
    d.line([R(x, base - h + top), R(x + w, base - h + top)], sw=2.4)

def s4():
    d = Doodle(W, H, seed=11, wobble=3.4)
    base = EXIT4
    for x, y in [(96, 630), (172, 548), (250, 472), (330, 520), (402, 640)]:       # struts under the hill
        d.line([(x, y + 8), (x, base + 40)], stroke="#B9B4AC", sw=2.4)
    d.line([(60, base + 40), (470, base + 40)], stroke="#B9B4AC", sw=2.4)
    track = [(-12, EXIT3 + 4), (0, EXIT3), (90, 628), (180, 520), (250, 456), (322, 500), (400, 640), (460, 722), (520, 742), (590, 740),
             (660, 716), (682, 648), (660, 580), (590, 556), (520, 580), (498, 648), (520, 716), (590, 740), (656, 762), (704, 806), (742, 858), (784, 890), (836, base), (1100, base)]
    d.line(track, sw=6, smooth=True)
    for i in range(1, 9):                                                         # sleepers on the first climb
        x = i * 24 + 4; y = EXIT3 - (x / 90.0) * 52 if x < 90 else 628 - (x - 90) / 90.0 * 108
        d.line([(x - 5, y - 9), (x + 5, y + 9)], sw=2.6)
    # the cart at the top of the hill
    cx, cy = 250, 432
    d.poly([(cx - 34, cy - 12), (cx - 26, cy + 14), (cx + 26, cy + 14), (cx + 34, cy - 12)], fill="work", sw=3.2)
    d.circle(cx - 16, cy + 18, 7.5, fill="paper", sw=2.8, solid=True); d.circle(cx + 16, cy + 18, 7.5, fill="paper", sw=2.8, solid=True)
    d.circle(cx, cy - 26, 15, fill="yellow", sw=2.8)
    d.line([(cx - 6, cy - 24), (cx, cy - 19), (cx + 6, cy - 24)], sw=2.2, smooth=True)
    d.dot(cx - 5, cy - 30, 1.8); d.dot(cx + 5, cy - 30, 1.8)
    for dx in (-52, -64, -76):                                                    # speed lines
        d.line([(cx + dx, cy - 6 + (dx + 52) * .4), (cx + dx - 16, cy + 2 + (dx + 52) * .4)], sw=2.4)
    sun(d, 890, 520, 34, 128)
    r = random.Random(5); x = 838
    for w, h in [(40, 168), (30, 196), (46, 150), (34, 182)]:
        cs = r.sample(MOOD, 4); spine(d, x, base - 3, w, h, cs); x += w + 2
    spine(d, x + 50, base - 3, 34, 150, r.sample(MOOD, 4), lean=-17)
    for x, y, t in [(250, base + 112, "a month that rode"), (250, base + 150, "like a roller coaster"), (590, 468, "a week of"), (590, 506, "little suns"),
                    (912, base + 112, "books, shelved"), (912, base + 150, "by how they felt")]:
        d.text(x, y, t, size=30, color=GREY)
    d.line([(660, 482), (724, 476), (776, 498)], stroke=GREY, sw=2.6, smooth=True)
    d.line([(756, 482), (778, 499), (754, 506)], stroke=GREY, sw=2.6)
    html = ('<div class="abs eyebrow">Now</div><div class="abs h" style="color:%s">I\'m starting again.</div>'
            '<div class="abs line" style="top:238px;color:%s">A peek at what is coming.</div>' % (HEAD, GREY))
    return page("#FFFFFF", d.svg(), html)

# ------------------------------------------------------------------ 5: what I do here
GRID = ["101101", "110110", "011011", "101101", "110110"]
ROWC = ["work", "self", "clean", "workout", "misc"]

def s5():
    d = Doodle(W, H, seed=23, wobble=3.0)
    y = EXIT4                                   # the one line comes in here and is the thread being woven
    c = 38; gx = 92; gy = y - 5.5 * c           # five finished rows sit above the working row
    warp = lambda j, y0, hh: ('<rect x="%s" y="%s" width="%s" height="%s" fill="#FFFFFF"/>' % (gx + j * c + 8, y0, c - 16, hh)
                              + '<path d="M%s %s v%s M%s %s v%s" stroke="#A9A49B" stroke-width="2.2" fill="none"/>' % (gx + j * c + 8, y0, hh, gx + (j + 1) * c - 8, y0, hh))
    for j in range(6):
        d.fills.append(warp(j, gy - 24, 5.5 * c + 24 + 34))
    for i, row in enumerate(GRID):
        d.fills.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="2.4"/>' % (gx - 18, gy + i * c + 6, 6 * c + 36, c - 12, d._fill_ref(ROWC[i]), INK))
        for j, bit in enumerate(row):
            if bit == "0":
                d.fills.append(warp(j, gy + i * c + 1, c - 2))
    # the thread: in from the last slide, over and under the day strips, then a loop, a second loop, and out to the needle
    ex = gx + 6 * c + 10
    path = [(-12, y), (gx - 10, y), (ex, y), (362, y - 6), (386, y - 44), (388, y - 120), (366, y - 210), (318, y - 310), (250, y - 365), (176, y - 372),
            (126, y - 330), (130, y - 270), (188, y - 248), (262, y - 272), (322, y - 334), (392, y - 400), (480, y - 440), (570, y - 450),
            (640, y - 410), (650, y - 340), (600, y - 300), (545, y - 325), (540, y - 385), (590, y - 430), (670, y - 430), (750, y - 380), (810, y - 365), (852, y - 380)]
    d.fills.append('<path d="%s" fill="none" stroke="%s" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>' % (d._d(path, False, True), INK))
    for j in (1, 3, 5):                         # under these day strips
        d.fills.append(warp(j, y - 12, 24))
    ex_, ey_ = 852, y - 380                     # the needle: eye here, pointing up and out to the right
    ang = math.radians(-16); ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux
    N = lambda t, o: (ex_ + ux * t + vx * o, ey_ + uy * t + vy * o)
    d.poly([N(-22, 0), N(-12, -9), N(30, -8), N(150, -3.5), N(184, 0), N(150, 3.5), N(30, 8), N(-12, 9)], fill="grey", sw=3.2)
    d.ellipse(ex_ + ux * 4, ey_ + uy * 4, 13, 4.2, fill="paper", sw=2.2, rot=-16, solid=True)
    d.line([N(4, 0), N(-6, 26), N(8, 54)], sw=5, smooth=True)                       # the loose tail through the eye
    for t in (204, 232):                        # where it is heading
        d.line([N(t, 0), N(t + 16, 0)], stroke=THREAD, sw=5)
    # b) the same cloth as pixels in a browser
    bx, by, bw, bh = 420, y - 200, 250, 250
    d.rect(bx, by, bw, bh, r=18, sw=3.4)
    d.line([(bx, by + 40), (bx + bw, by + 40)], sw=3)
    for i, cc in enumerate(["self", "yellow", "clean"]):
        d.circle(bx + 24 + i * 22, by + 20, 6, fill=cc, sw=2)
    # c) the same squares as an app screen
    px, py, pw, ph = 800, y - 250, 190, 340
    d.rect(px, py, pw, ph, r=28, sw=3.4)
    d.line([(px + 74, py + 16), (px + 116, py + 16)], sw=3.2)
    d.rect(px + 18, py + 40, pw - 36, 40, fill="work", sw=2.4)
    d.rect(px + 18, py + 94, 70, 84, fill="self", sw=2.4); d.rect(px + 102, py + 94, 70, 84, fill="clean", sw=2.4)
    for k in range(3):
        d.rect(px + 18, py + 194 + k * 30, 20, 20, fill=["workout", "misc", "work"][k], sw=2.2)
        d.line([(px + 50, py + 204 + k * 30), (px + 150 - k * 22, py + 204 + k * 30)], stroke="#B9B4AC", sw=3)
    d.rect(px + 46, py + 290, pw - 92, 30, fill="yellow", sw=2.4, r=12)
    # stitches from one to the next
    for x0, x1 in [(352, 408), (682, 788)]:
        d.line([(x0, y + 44), ((x0 + x1) / 2, y + 58), (x1, y + 44)], stroke=THREAD, sw=4.4, dash="14 12", smooth=True)
        d.line([(x1 - 14, y + 36), (x1, y + 44), (x1 - 12, y + 56)], stroke=THREAD, sw=4)
    for x, t in [(206, "data stories"), (545, "coded stories"), (895, "product stories")]:
        d.text(x, y + 146, t, size=32, color=GREY, weight=500)
    svg = d.svg()
    # the pixels stay crisp on purpose: drawn outside the hand-wobble filter
    cs, ox, oy = 30, bx + (bw - 180) / 2, by + 40 + (bh - 40 - 150) / 2
    px_ = "".join('<rect x="%s" y="%s" width="%d" height="%d" fill="%s"/>' % (ox + j * cs, oy + i * cs, cs, cs, PAL[ROWC[i]] if b == "1" else "#F1EEE8")
                  for i, row in enumerate(GRID) for j, b in enumerate(row))
    svg = svg.replace("</svg>", '<g shape-rendering="crispEdges">%s</g></svg>' % px_)
    html = ('<div class="abs eyebrow">From here on</div><div class="abs h" style="color:%s">I <span class="hl" style="--c:rgba(244,213,72,.75)">weave</span> stories through data,<br>'
            'turn them into <span class="hl" style="--c:rgba(63,155,224,.4)">code</span>,<br>and share <span class="hl" style="--c:rgba(238,124,138,.5)">product</span> stories.</div>' % HEAD)
    return page("#FFFFFF", svg, html)

SLIDES = {"3": ("3-went-quiet", s3), "4": ("4-starting-again", s4), "5": ("5-what-i-do", s5)}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if __name__ == "__main__":
    for k in (sys.argv[1:] or ["3", "4", "5"]):
        name, fn = SLIDES[k]
        html = os.path.join(HERE, "slide-%s.html" % k)
        open(html, "w").write(fn())
        assert "—" not in open(html).read()
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=8000",
                        "--window-size=%d,%d" % (W, H), "--screenshot=" + os.path.join(HERE, name + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
        print("wrote", name + ".png")
