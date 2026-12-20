"""Exports what the Figma build needs for post 3 and for the asset library. Run: python3 -I export_figma.py
  figma/spec.json      every layer of the two slides: grounds, prints, keepers, labels, with position, size, rotation and its image file
  figma/pieces/*.jpg   the crop each print or ground shows, cut from the source picture
  figma/keepers/*.png  the nine keepers as die-cut stickers (white edge, transparent ground)
  figma/assets.json    the library: every notebook photo, legend, coded redraw, cafe painting, keeper and story capture"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_c3 as C
GQ = C.GQ
OUT = os.path.join(HERE, "figma"); PCS = os.path.join(OUT, "pieces"); KP = os.path.join(OUT, "keepers"); AS = os.path.join(OUT, "assets")
for d in (OUT, PCS, KP, AS):
    os.makedirs(d, exist_ok=True)
CH = [C.B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=6000",
      "--run-all-compositor-stages-before-draw", "--default-background-color=00000000", "--force-device-scale-factor=2"]

def sips_crop(src, crop, out, long_side=1600):
    x, y, w, h = [int(round(v)) for v in crop]
    tmp = out + ".tmp.png"
    subprocess.run(["sips", "-c", str(h), str(w), "--cropOffset", str(y), str(x), src, "--out", tmp], capture_output=True)
    subprocess.run(["sips", "-Z", str(long_side), "-s", "format", "jpeg", "-s", "formatOptions", "86", tmp, "--out", out], capture_output=True)
    os.remove(tmp)

# ---------- 1. record the scene instead of drawing it
spec, n = [], [0]
def rec(kind, **kw):
    n[0] += 1; kw.update(kind=kind, id=n[0]); spec.append(kw)
    return ("", 0, kw.get("cx", 0))
def piece(key, crop):
    name = "%02d-%s.jpg" % (n[0] + 1, key)
    sips_crop(C.IMG[key][0], crop, os.path.join(PCS, name))
    return name
C.ground = lambda x, y, w, h, key, crop, dark=0, tint=None: rec("ground", x=x, y=y, w=w, h=h, file=piece(key, crop), name=key)
C.panel = lambda cx, cy, w, h, key, crop, rot=0, border=12, bc="#FFFFFF": rec("print", cx=cx, cy=cy, w=w, h=h, rot=rot, border=border, file=piece(key, crop), name=key)
def grid4(cx, cy, size, items, rot=0, border=14, gap=8):
    files = [piece(k, c) for k, c in items]
    return rec("grid4", cx=cx, cy=cy, size=size, rot=rot, border=border, gap=gap, files=files, names=[k for k, c in items])
C.grid4 = grid4
FEEL = ["Tense", "Mysterious", "Dark", "Sad", "Romantic", "Hopeful", "Adventurous", "Reflective", "Inspiring"]
C.keeper = lambda cx, cy, i, size=150, rot=0: rec("keeper", cx=cx, cy=cy, size=size, rot=rot, file="%d-%s.png" % (i + 1, FEEL[i].lower()), name=FEEL[i])
C.pill = lambda cx, cy, text, rot=0, fill=C.PINK, ink="#FFFFFF", size=24: rec("pill", cx=cx, cy=cy, text=text, rot=rot, fill=fill, ink=ink, size=size)
scene = C.scene()
json.dump(spec, open(os.path.join(OUT, "spec.json"), "w"), indent=1)
print(len(spec), "layers;", len(os.listdir(PCS)), "pieces")

# ---------- 2. the nine keepers as die-cut stickers
import importlib
importlib.reload(C)
for i, name in enumerate(FEEL):
    C._dies.clear()
    s, r, cx = C.keeper(130, 135, i, 200, rot=0)
    html = ('<!doctype html><style>html,body{margin:0;background:transparent}</style><svg xmlns="http://www.w3.org/2000/svg" width="260" height="270" viewBox="0 0 260 270">'
            '<defs>%s</defs>%s</svg>' % (C.defs(), s))
    hp = os.path.join(KP, "k.html"); open(hp, "w").write(html)
    subprocess.run(CH + ["--window-size=260,270", "--screenshot=" + os.path.join(KP, "%d-%s.png" % (i + 1, name.lower())), "file://" + hp], stderr=subprocess.DEVNULL)
os.remove(os.path.join(KP, "k.html"))

# ---------- 3. the library
import wardrobe as WR
def render(name, body, w, h):
    html = ('<!doctype html><style>html,body{margin:0;background:transparent}</style><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s</defs>%s</svg>'
            % (w, h, w, h, WR.FILTERS, body))
    hp = os.path.join(AS, name + ".html"); open(hp, "w").write(html)
    subprocess.run(CH + ["--window-size=%d,%d" % (w, h), "--screenshot=" + os.path.join(AS, name + ".png"), "file://" + hp], stderr=subprocess.DEVNULL)
    os.remove(hp)
render("wardrobe-watercolour", WR.wardrobe(70, 60, 956, 852, wall=False), 1100, 960)
render("evening-gown", WR.evening_gown(210, 100, 62, s=1.0), 420, 700)
for src, name in [("cafes.png", "map-my-other-desks"), ("shelf-a.png", "library-shelf-1"), ("shelf-b.png", "library-shelf-2"), ("october.png", "october-ride-page"),
                  ("nov-snakes.png", "november-snakes-and-ladders"), ("nov-stars.png", "november-constellations")]:
    subprocess.run(["sips", "-Z", "2400", "-s", "format", "jpeg", "-s", "formatOptions", "86", os.path.join(HERE, "shots", src), "--out", os.path.join(AS, name + ".jpg")], capture_output=True)
sips_crop(os.path.join(HERE, "shots", "october.png"), C.RIDE, os.path.join(AS, "october-ride-track.jpg"), 2400)

def title(stem):
    return stem.split("-", 1)[1].replace("-", " ")
PH, LG, RD = GQ + "/dear-data/photo/", GQ + "/dear-data/legend/", GQ + "/dear-data/redraw/qa/"
rows = [
 ("Notebook pages · photos", 260, [(PH + f, title(f[:-4])) for f in sorted(os.listdir(PH)) if f.endswith(".jpg")]),
 ("Notebook pages · coded redraws", 260, [(RD + f, title(f[:-4])) for f in sorted(os.listdir(RD)) if f[:2].isdigit() and f.endswith(".png")]),
 ("How to read · legend pages", 260, [(LG + f, title(f[:-4])) for f in sorted(os.listdir(LG)) if f.endswith(".jpg")]),
 ("Feelings · the keepers", 150, [(os.path.join(KP, "%d-%s.png" % (i + 1, nm.lower())), nm) for i, nm in enumerate(FEEL)]),
 ("Cafes · paintings", 320, [(GQ + "/work-cafes/drawings/" + f, f[:-4]) for f in sorted(os.listdir(GQ + "/work-cafes/drawings")) if f.endswith(".png")]),
 ("Stories · as built", 420, [(os.path.join(AS, f), f.rsplit(".", 1)[0].replace("-", " ")) for f in
     ["map-my-other-desks.jpg", "library-shelf-1.jpg", "library-shelf-2.jpg", "october-ride-track.jpg", "october-ride-page.jpg",
      "november-snakes-and-ladders.jpg", "november-constellations.jpg", "wardrobe-watercolour.png", "evening-gown.png"]])]
lib = []
for label, w, items in rows:
    out = []
    for path, nm in items:
        wh = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout.split()
        pw, phh = int(wh[-3]), int(wh[-1])
        out.append(dict(path=path, name=nm, w=pw, h=phh, bytes=os.path.getsize(path)))
    lib.append(dict(label=label, width=w, items=out))
json.dump(lib, open(os.path.join(OUT, "assets.json"), "w"), indent=1)
print("library:", sum(len(r["items"]) for r in lib), "items; largest", max(i["bytes"] for r in lib for i in r["items"]) // 1024, "KB")
