"""Carousel 1, "Hello again": five 1080 x 1350 slides for Instagram.
Run: python3 -I build_carousel.py [slide numbers]   (needs Google Chrome and a network connection for the fonts)
Writes slide-N.html and N-name.png next to this file.

Person cut-out: ../dp/photo.jpg + ../dp/mask.png (mask made by ../dp/make_mask.swift, Apple Vision subject lifting).
The photo is cropped by the slide edges at x = 1104 (a dark glass hides her elbow beyond that) and y = 1380 (the table)."""
import math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cutout
from cutout import person, person_circle
W, H = 1080, 1350
cutout.setup(W, H, "../dp/")
INK, HONEY, TEAL, CREAM, DARK, WHITE = "#2A2622", "#F3B146", "#00658C", "#FBF6EA", "#1D1A17", "#FFFFFF"
ORANGE, PINK, BLUE, PURPLE, INDIGO, YELLOW = "#F29A2E", "#EE7C8A", "#3F9BE0", "#BF3E98", "#5B4DB3", "#F4D548"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden}
.abs{position:absolute}
.eyebrow{font:600 28px/1 'Sora',sans-serif;letter-spacing:.16em;text-transform:uppercase}
.h{font:600 100px/1.02 'DynaPuff',sans-serif;letter-spacing:-.005em}
.line{font:400 36px/1.38 'Sora',sans-serif}
.note{font:500 40px/1.15 'Shantell Sans',cursive}
.print{position:absolute;background:#fff;padding:14px;box-shadow:0 14px 30px rgba(0,0,0,.30),0 2px 4px rgba(0,0,0,.18)}
.print img{width:100%;height:100%;object-fit:cover;display:block}
.tape{position:absolute;width:132px;height:40px;top:-20px;left:50%;margin-left:-66px;opacity:.9}
svg.dood{position:absolute;left:0;top:0;pointer-events:none}
"""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=DynaPuff:wght@500;600;700&family=Shantell+Sans:wght@500;600&family=Sora:wght@400;500;600&display=block" rel="stylesheet">')
WOB = ('<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="2" seed="7" result="n1"/>'
       '<feDisplacementMap in="SourceGraphic" in2="n1" scale="9" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
       '<feTurbulence type="fractalNoise" baseFrequency="0.3" numOctaves="1" seed="14" result="n2"/>'
       '<feDisplacementMap in="d1" in2="n2" scale="1.6" xChannelSelector="G" yChannelSelector="R"/></filter>')


# ---------- doodles (SVG, drawn inside a wobble filter) ----------
def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)

def arrow(x0, y0, cx, cy, x1, y1, color, sw=6, head=26):
    a = math.atan2(y1 - cy, x1 - cx)
    hx1, hy1 = x1 - head * math.cos(a - .5), y1 - head * math.sin(a - .5)
    hx2, hy2 = x1 - head * math.cos(a + .5), y1 - head * math.sin(a + .5)
    return ('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
            % (x0, y0, cx, cy, x1, y1, hx1, hy1, x1, y1, hx2, hy2, color, sw))

def spark(cx, cy, r, color):
    k = r * .22
    return ('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s"/>'
            % (cx, cy - r, cx + k, cy - k, cx + r, cy, cx + k, cy + k, cx, cy + r, cx - k, cy + k, cx - r, cy, cx - k, cy - k, cx, cy - r, color))

def sun(cx, cy, r, stroke, sw=9, fill="none"):
    out = '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (cx, cy, r, fill, stroke, sw)
    for i, L in enumerate([1.0, .65, .9, .5, .8]):
        d = -90 + i * 72
        x0, y0 = P(cx, cy, r * 1.42, d); x1, y1 = P(cx, cy, r * (1.42 + .95 * L), d)
        out += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (x0, y0, x1, y1, stroke, sw)
    return out

def tick(x, y, s, box, mark, sw=10):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, s, s, box, sw)
            + '<path d="M%.1f,%.1f l%.1f,%.1f l%.1f,%.1f" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
            % (x + s * .23, y + s * .48, s * .23, s * .26, s * .48, -s * .65, mark, sw + 1))

def squig(x, y, color, sw=11, k=1.0, dotted=True):
    d = "M%s,%s q%s,%s %s,0 t%s,0 t%s,%s" % (x, y, 30 * k, -50 * k, 60 * k, 60 * k, 50 * k, -6 * k)
    dash = ' stroke-dasharray="2 %s"' % (sw * 2.1) if dotted else ""
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (d, color, sw, dash)

def dood(body, defs=""):
    return ('<svg class="dood" xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s%s</defs><g filter="url(#wob)">%s</g></svg>'
            % (W, H, W, H, WOB, defs, body))

def print_(src, x, y, w, h, rot, tape=None, pad=14, pos="50% 50%"):
    t = '<i class="tape" style="background:%s;transform:rotate(%sdeg)"></i>' % (tape[0], tape[1]) if tape else ""
    return ('<div class="print" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;padding:%dpx;transform:rotate(%sdeg)"><img src="%s" style="object-position:%s">%s</div>'
            % (x, y, w, h, pad, rot, src, pos, t))

def page(bg, body):
    return ('<!doctype html><html><head><meta charset="utf-8">%s<style>%s</style></head><body><div class="slide" style="background:%s">%s</div></body></html>'
            % (FONTS, CSS, bg, body))


# ---------- the person ----------
# ---------- slides ----------
def s1():
    d = dood(tick(820, 120, 96, WHITE, INK) + sun(930, 356, 40, WHITE, 10) + squig(812, 520, INK)
             + arrow(382, 918, 470, 960, 584, 900, INK, 6, 24))
    b = d + person()
    b += '<div class="abs" style="left:76px;top:78px;font:700 232px/.9 \'DynaPuff\',sans-serif;color:%s;letter-spacing:-.01em">hello<br>again</div>' % INK
    b += '<div class="abs note" style="left:84px;top:836px;color:%s;transform:rotate(-4deg);font-size:46px">Hi, I\'m Khushi.</div>' % INK
    return page(HONEY, b)

def s2():
    A = "../assets/paintings/"
    b = '<div class="abs eyebrow" style="left:84px;top:104px;color:%s">Until 2021</div>' % HONEY
    b += '<div class="abs h" style="left:80px;top:156px;color:#fff">I shared my<br>paintings here.</div>'
    b += print_(A + "turtle.webp", 56, 452, 540, 452, -4, (YELLOW, -5))
    b += print_(A + "whiskey.webp", 662, 420, 348, 508, 5, (PINK, 6))
    b += print_(A + "converse.webp", 40, 946, 440, 326, -6, (PINK, 4))
    b += print_(A + "women.webp", 392, 800, 330, 236, 3, (YELLOW, -3))
    b += print_(A + "octopus.webp", 506, 934, 510, 384, 4, (YELLOW, 5))
    b += dood(spark(1000, 150, 30, HONEY) + spark(946, 214, 15, WHITE) + spark(636, 440, 16, WHITE))
    return page(TEAL, b)

def s_quiet():
    b = '<div class="abs eyebrow" style="left:84px;top:104px;color:%s">Then</div>' % HONEY
    b += '<div class="abs h" style="left:80px;top:156px;color:#fff">I went quiet<br>for 4-5 years.</div>'
    b += '<div class="abs line" style="left:84px;top:420px;color:#fff;opacity:.62">Posts on this page, by year</div>'
    d = ""
    xs = [80, 275, 470, 665, 860]
    for i, x in enumerate(xs):
        if i < 4:
            d += '<rect x="%d" y="600" width="140" height="140" rx="8" fill="none" stroke="#fff" stroke-width="8" opacity=".55"/>' % x
        else:
            d += tick(x, 600, 140, HONEY, HONEY, 10)
    d += arrow(420, 1200, 510, 1240, 640, 1176, HONEY, 6, 26)
    b += dood(d)
    for i, x in enumerate(xs):
        b += '<div class="abs note" style="left:%dpx;top:770px;width:140px;text-align:center;color:%s;opacity:%s">%d</div>' % (x, HONEY if i == 4 else "#fff", 1 if i == 4 else .6, 2022 + i)
    b += '<div class="abs note" style="left:84px;top:1150px;color:%s;font-size:56px;transform:rotate(-4deg)">and then...</div>' % HONEY
    return page("#141210", b)


def s3():
    Pg = "../../dear-data/photo/"
    b = '<div class="abs eyebrow" style="left:84px;top:104px;color:%s">Now</div>' % TEAL
    b += '<div class="abs h" style="left:80px;top:156px;color:%s">I\'m starting<br>again.</div>' % INK
    b += '<div class="abs line" style="left:84px;top:392px;color:%s;opacity:.82">Here is what I will share, the creative way.</div>' % INK
    chips = [("data design", YELLOW, -2), ("product design", PINK, 1.5), ("vibe coding", BLUE, -1)]
    b += '<div class="abs" style="left:80px;top:470px;display:flex;gap:18px">'
    for t, c, r in chips:
        b += ('<span style="font:600 38px/1 \'Shantell Sans\',cursive;color:%s;background:%s;border:4px solid %s;border-radius:40px;padding:17px 26px 19px;transform:rotate(%sdeg);white-space:nowrap">%s</span>'
              % (INK, c, INK, r, t))
    b += '</div>'
    b += print_(Pg + "04-flowers.jpg", 44, 700, 400, 400, -6, (YELLOW, -4), 10)
    b += print_(Pg + "14-hexagons.jpg", 640, 660, 392, 392, 6, (PINK, 5), 10)
    b += print_(Pg + "12-kites.jpg", 90, 1010, 380, 380, 4, (BLUE, -3), 10)
    b += print_(Pg + "15-suns.jpg", 350, 800, 430, 430, -2, (YELLOW, 3), 10)
    b += print_(Pg + "13-jenga.jpg", 690, 1020, 380, 380, -5, (PINK, -4), 10)
    return page(CREAM, b)

def s4():
    b = '<div class="abs eyebrow" style="left:84px;top:104px;color:%s">First up</div>' % HONEY
    b += '<div class="abs h" style="left:80px;top:156px;color:#F4EFE6">Gently<br>Quantified</div>'
    b += '<div class="abs line" style="left:84px;top:392px;color:#F4EFE6;opacity:.82">My days as data.<br>Drawn by hand, then built in code.</div>'
    b += print_("../../dear-data/photo/15-suns.jpg", 56, 560, 470, 470, -5, (YELLOW, -4), 10)
    b += ('<div class="abs" style="left:500px;top:760px;width:520px;height:548px;background:%s;border-radius:22px;transform:rotate(3deg);box-shadow:0 18px 40px rgba(0,0,0,.5);overflow:hidden">'
          '<div style="height:48px;background:#EFE7D6;display:flex;align-items:center;gap:10px;padding-left:20px">'
          '<i style="width:14px;height:14px;border-radius:50%%;background:%s"></i><i style="width:14px;height:14px;border-radius:50%%;background:%s"></i><i style="width:14px;height:14px;border-radius:50%%;background:%s"></i></div>'
          '<img src="../assets/suns-coded.svg" style="width:500px;height:500px;display:block;margin:0 auto"></div>' % (CREAM, PINK, HONEY, BLUE))
    b += '<div class="abs note" style="left:96px;top:1086px;color:%s;transform:rotate(-5deg)">by hand</div>' % HONEY
    b += '<div class="abs note" style="left:770px;top:668px;color:%s;transform:rotate(3deg)">in code</div>' % HONEY
    b += dood(arrow(250, 1150, 330, 1250, 480, 1190, HONEY, 6, 24) + spark(990, 150, 30, HONEY) + spark(936, 214, 15, "#F4EFE6"))
    return page(DARK, b)

SLIDES = [("1-hello-again", s1), ("2-paintings", s2), ("3-went-quiet", s_quiet), ("4-starting-again", s3), ("5-first-up", s4)]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
want = set(sys.argv[1:])
for i, (name, fn) in enumerate(SLIDES, 1):
    if want and str(i) not in want:
        continue
    html = os.path.join(HERE, "slide-%d.html" % i)
    open(html, "w").write(fn())
    assert "—" not in open(html).read()
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--virtual-time-budget=8000", "--window-size=%d,%d" % (W, H),
                    "--screenshot=" + os.path.join(HERE, name + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
    print("wrote", name + ".png")
