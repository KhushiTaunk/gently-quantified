"""Exports what the Figma build of the pin board needs. Run: python3 -I export_board_figma.py
  figma-board/spec.json   prints, grid, cards, keepers, pins and threads with position, size, rotation and image file
  figma-board/pieces/     the crop each print shows; figma-board/keepers/ the keepers as flat stickers with an inked rim
  figma-board/board-N.png the sketched cork and frame for each slide, without anything pinned on it"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_board as BB
C = BB.C
OUT = os.path.join(HERE, "figma-board"); PCS = os.path.join(OUT, "pieces"); KP = os.path.join(OUT, "keepers")
for d in (OUT, PCS, KP):
    os.makedirs(d, exist_ok=True)
CH = [C.B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=6000",
      "--run-all-compositor-stages-before-draw", "--default-background-color=00000000", "--force-device-scale-factor=2"]

def crop(key, box, name):
    x, y, w, h = [int(round(v)) for v in box]
    out = os.path.join(PCS, name); tmp = out + ".png"
    subprocess.run(["sips", "-c", str(h), str(w), "--cropOffset", str(y), str(x), C.IMG[key][0], "--out", tmp], capture_output=True)
    subprocess.run(["sips", "-Z", "1600", "-s", "format", "jpeg", "-s", "formatOptions", "86", tmp, "--out", out], capture_output=True)
    os.remove(tmp)
    return name

spec = []
K = BB.Board
o_print, o_grid, o_card, o_keeper = K.print_, K.grid4, K.card, K.keeper
def print_(self, name, cx, cy, w, h, key, crop_, rot=0, border=18, pins=1, color=None):
    spec.append(dict(kind="print", name=name, cx=cx, cy=cy, w=w, h=h, rot=rot, border=border, file=crop(key, crop_, "%s.jpg" % name)))
    return o_print(self, name, cx, cy, w, h, key, crop_, rot, border, pins, color)
def grid4(self, name, cx, cy, size, items, rot=0, border=18, gap=10):
    spec.append(dict(kind="grid", name=name, cx=cx, cy=cy, size=size, rot=rot, border=border, gap=gap,
                     files=[crop(k, c, "%s-%d-%s.jpg" % (name, i + 1, k)) for i, (k, c) in enumerate(items)], names=[k for k, c in items]))
    return o_grid(self, name, cx, cy, size, items, rot, border, gap)
def card(self, name, cx, cy, lines, rot=0, size=30, w=None, color=BB.CREAM, ink=BB.INK, rule=True):
    lw = max(len(l) for l in lines) * size * .5 + 56
    spec.append(dict(kind="card", name=name, cx=cx, cy=cy, lines=lines, rot=rot, size=size, w=w or lw, h=len(lines) * size * 1.25 + 44))
    return o_card(self, name, cx, cy, lines, rot, size, w, color, ink, rule)
FEEL = ["Tense", "Mysterious", "Dark", "Sad", "Romantic", "Hopeful", "Adventurous", "Reflective", "Inspiring"]
def keeper(self, cx, cy, i, size=130, rot=0):
    spec.append(dict(kind="keeper", name=FEEL[i], cx=cx, cy=cy, size=size, rot=rot, file="%d-%s.png" % (i + 1, FEEL[i].lower())))
    return o_keeper(self, cx, cy, i, size, rot)
K.print_, K.grid4, K.card, K.keeper = print_, grid4, card, keeper
C._dies.clear()
b = BB.scene()
spec.append(dict(kind="title", name="On this page", cx=345, cy=222, w=650, h=300, rot=-2))
spec.append(dict(kind="title", name="Coming up", cx=1380, cy=200, w=490, h=260, rot=2))
pins = [dict(x=x, y=y, color=c, r=r) for (x, y, c, r) in b.pins]
json.dump(dict(items=spec, pins=pins, threads=b.threads), open(os.path.join(OUT, "spec.json"), "w"), indent=1)
print(len(spec), "items,", len(pins), "pins,", len(b.threads), "threads,", len(os.listdir(PCS)), "pieces")

# the keepers as flat stickers with an inked rim, no shadow
for i, nm in enumerate(FEEL):
    C._dies.clear()
    s, r, cx = C.keeper(130, 135, i, 200, rot=0)
    s = s.replace('filter="url(#die8_7)"', 'filter="url(#dieflat)"')
    html = ('<!doctype html><style>html,body{margin:0;background:transparent}</style><svg xmlns="http://www.w3.org/2000/svg" width="260" height="270" viewBox="0 0 260 270">'
            '<defs>%s%s</defs>%s</svg>' % (C.defs(), BB.BOARD_DEFS, s))
    hp = os.path.join(KP, "k.html"); open(hp, "w").write(html)
    subprocess.run(CH + ["--window-size=260,270", "--screenshot=" + os.path.join(KP, "%d-%s.png" % (i + 1, nm.lower())), "file://" + hp], stderr=subprocess.DEVNULL)
os.remove(os.path.join(KP, "k.html"))

# the empty board for each slide: cork, hatch, grain and the drawn frame
board_layer = b.items[0][0] + b.frame
for i in range(2):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>%s</defs><g transform="translate(%d 0)">%s</g></svg>'
           % (BB.BOARD_DEFS, -i * 1080, board_layer))
    hp = os.path.join(OUT, "b.html"); open(hp, "w").write('<!doctype html><style>html,body{margin:0}</style>' + svg)
    subprocess.run(CH + ["--window-size=1080,1350", "--screenshot=" + os.path.join(OUT, "board-%d.png" % (i + 1)), "file://" + hp], stderr=subprocess.DEVNULL)
    os.remove(hp)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", os.path.join(OUT, "board-%d.png" % (i + 1)), "--out", os.path.join(OUT, "board-%d.jpg" % (i + 1))], capture_output=True)
print("done")
