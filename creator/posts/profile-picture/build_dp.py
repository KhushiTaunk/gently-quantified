"""Profile picture options for Instagram. Run: python3 -I build_dp.py  (needs Google Chrome for rendering)
Canvas 1080 x 1080, designed for a circle crop. The cut-out comes from ../cutout.py (photo.jpg + mask.png in this folder).
Crop: photo square 960 px, x 140 to 1100 and y 420 to 1380. The smoothie stays in (she is raising it), and the frame edge
does the cropping, so no arm ends in a cut. Head = about 44% of the circle."""
import math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cutout
cutout.setup(1080, 1080, "")
INK = "#2A2622"
PAL = {"work": "#F29A2E", "self": "#EE7C8A", "clean": "#3F9BE0", "workout": "#BF3E98", "misc": "#5B4DB3", "joy": "#F4D548"}
SCALE, RIGHT, BOTTOM = 1080 / 960.0, 1100, 1380

WOB = ('<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="2" seed="7" result="n1"/>'
       '<feDisplacementMap in="SourceGraphic" in2="n1" scale="9" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
       '<feTurbulence type="fractalNoise" baseFrequency="0.3" numOctaves="1" seed="14" result="n2"/>'
       '<feDisplacementMap in="d1" in2="n2" scale="1.6" xChannelSelector="G" yChannelSelector="R"/></filter>')

def pat(pid, c, rot=38, gap=9, w=5.2, base=.5):
    return ('<pattern id="%s" width="%d" height="%d" patternUnits="userSpaceOnUse" patternTransform="rotate(%d)">'
            '<rect width="%d" height="%d" fill="%s" opacity="%s"/><line x1="0" y1="%s" x2="%d" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/></pattern>'
            % (pid, gap, gap, rot, gap, gap, c, base, gap / 2, gap, gap / 2, c, w))

def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)

def ray(cx, cy, deg, r0, r_full, r_act, color_id, half=24):
    """Her sun grammar: dashed outline = what she aimed for, filled = what happened."""
    def bar(r1):
        a = math.radians(deg); nx, ny = -math.sin(a), math.cos(a)
        x0, y0 = P(cx, cy, r0, deg); x1, y1 = P(cx, cy, r1, deg)
        tipx, tipy = P(cx, cy, r1 + half * .9, deg)
        return "M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" % (
            x0 + nx * half, y0 + ny * half, x1 + nx * half, y1 + ny * half, tipx, tipy,
            x1 - nx * half, y1 - ny * half, x0 - nx * half, y0 - ny * half)
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="13 11" stroke-linecap="round"/>' % (bar(r_full), INK)
            + '<path d="%s" fill="url(#%s)" stroke="%s" stroke-width="5" stroke-linejoin="round"/>' % (bar(r_act), color_id, INK))

def sun_small(cx, cy, r, stroke, sw=7, fill="none"):
    out = '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (cx, cy, r, fill, stroke, sw)
    for i, L in enumerate([1.0, .65, .9, .5, .8]):
        d = -90 + i * 72
        x0, y0 = P(cx, cy, r * 1.4, d); x1, y1 = P(cx, cy, r * (1.4 + .95 * L), d)
        out += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (x0, y0, x1, y1, stroke, sw)
    return out

def page(marks, ground, pats=""):
    back = ('<svg style="position:absolute;left:0;top:0" xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080"><defs>%s%s</defs>'
            '<rect width="1080" height="1080" fill="%s"/><g filter="url(#wob)">%s</g></svg>' % (WOB, pats, ground, marks))
    who = cutout.person(scale=SCALE, right=RIGHT, bottom=BOTTOM, ground=ground, rim=11).replace('class="abs" style="left:0;top:0"', 'style="position:absolute;left:0;top:0"')
    return ('<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0}html,body{width:1080px;height:1080px;overflow:hidden}</style></head>'
            '<body><div style="position:relative;width:1080px;height:1080px;overflow:hidden">%s%s</div></body></html>' % (back, who))

def opt_a():   # one of her little suns rising beside her, on notebook paper
    cx, cy = 292, 372
    pats = "".join(pat("p_" + k, v) for k, v in PAL.items()) + pat("p_sun", PAL["joy"], rot=32, gap=11, w=7, base=.62)
    rays = [(-196, .6, "work"), (-150, 1.0, "self"), (-104, .7, "clean"), (-58, .92, "workout"), (-12, .55, "misc")]
    b = ""
    for deg, act, k in rays:
        b += ray(cx, cy, deg, 150, 226, 150 + 76 * act, "p_" + k, half=19)
    b += '<circle cx="%d" cy="%d" r="130" fill="url(#p_sun)" stroke="%s" stroke-width="6"/>' % (cx, cy, INK)
    return page(b, "#FBF6EA", pats)

def opt_b():   # honey ground, three marks from the story title: squares, suns and whatever comes next
    b = '<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
    b += '<rect x="262" y="158" width="100" height="100" rx="6" stroke="#fff" stroke-width="10"/><path d="M285,206 l23,26 l48,-65" stroke="%s" stroke-width="11"/>' % INK
    b += sun_small(214, 400, 42, "#fff", 10)
    b += '<path d="M118,566 q30,-50 60,0 t60,0 t50,-6" stroke="%s" stroke-width="11" stroke-dasharray="2 23"/>' % INK
    return page(b + '</g>', "#F3B146")

def opt_c():   # teal ground, running stitch (the thread from the story site)
    b = '<circle cx="540" cy="540" r="468" fill="none" stroke="#F3B146" stroke-width="10" stroke-dasharray="36 28" stroke-linecap="round"/>'
    return page(b, "#00658C")

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for name, fn in (("dp-a-little-sun", opt_a), ("dp-b-honey", opt_b), ("dp-c-thread", opt_c)):
    html = os.path.join(HERE, name + ".html")
    open(html, "w").write(fn())
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--window-size=1080,1080",
                    "--screenshot=" + os.path.join(HERE, name + ".png"), "file://" + html], stderr=subprocess.DEVNULL)
    print("wrote", name + ".png")
