"""The pin board pieces again, using the redrawn sketches from the website (dear-data/redraw/svg) instead of the notebook photos.
Run: python3 -I export_board_redraw.py   -> figma-board-redraw/pieces/*.jpg, same names and crops as figma-board/pieces."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_board as BB
C = BB.C
SVG = os.path.normpath(os.path.join(HERE, "..", "..", "dear-data", "redraw", "svg"))
OUT = os.path.join(HERE, "figma-board-redraw", "pieces"); TMP = os.path.join(HERE, "figma-board-redraw", "_tmp")
for d in (OUT, TMP):
    os.makedirs(d, exist_ok=True)
REDRAW = {"clock": "05-radial-clock", "flowers": "04-flowers", "suns": "15-suns", "jenga": "13-jenga", "faces": "08-faces", "pyr": "03-pyramids",
          "closet": "09-closet", "kites": "12-kites", "hex": "14-hexagons", "chem": "10-chemistry", "abacus": "06-abacus"}
# where each piece sits on the board and which part of the photo it showed (from build_board.scene)
PIECES = [("days-1-clock.jpg", "clock", (40, 40, 900, 900), 1), ("days-2-flowers.jpg", "flowers", (30, 40, 900, 900), 1),
          ("days-3-suns.jpg", "suns", (40, 40, 900, 900), 1), ("days-4-jenga.jpg", "jenga", (40, 60, 880, 880), 1),
          ("days-5-faces.jpg", "faces", (30, 40, 920, 920), 1), ("days-6-pyr.jpg", "pyr", (20, 40, 940, 940), 1),
          ("closet.jpg", "closet", (0, 0, 1769, 886), 440 / 220.), ("kites.jpg", "kites", (0, 20, 982, 468), 420 / 200.),
          ("hex.jpg", "hex", (150, 150, 690, 600), 230 / 200.), ("chem.jpg", "chem", (40, 80, 880, 720), 240 / 196.),
          ("abacus.jpg", "abacus", (220, 0, 700, 860), 170 / 210.)]
OVERRIDE = {}   # piece name -> (x, y, w, h) in the redraw's own 1000-unit canvas, when the photo crop does not fit the redraw
CH = [C.B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=4000",
      "--run-all-compositor-stages-before-draw", "--force-device-scale-factor=2"]
for name, key, box, aspect in PIECES:
    src = open(os.path.join(SVG, REDRAW[key] + ".svg")).read()
    vw, vh = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', src).groups()]
    iw, ih = C.IMG[key][1], C.IMG[key][2]
    x, y, w, h = OVERRIDE.get(name) or (box[0] * vw / iw, box[1] * vh / ih, box[2] * vw / iw, box[3] * vh / ih)
    # keep the board's aspect: widen or heighten the crop around its centre
    if w / h < aspect:
        nw = h * aspect; x -= (nw - w) / 2; w = nw
    else:
        nh = w / aspect; y -= (nh - h) / 2; h = nh
    PW = 800; PH = int(round(PW / aspect))
    body = re.sub(r'<svg[^>]*>', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.1f %.1f %.1f %.1f" width="%d" height="%d" preserveAspectRatio="xMidYMid slice">' % (x, y, w, h, PW, PH), src, count=1)
    page = os.path.join(TMP, name + ".html")
    open(page, "w").write('<html><body style="margin:0;background:#fff">%s</body></html>' % body)
    png = os.path.join(TMP, name + ".png")
    subprocess.run(CH + ["--window-size=%d,%d" % (PW, PH), "--screenshot=" + png, "file://" + page], capture_output=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", png, "--out", os.path.join(OUT, name)], capture_output=True)
    print(name, "%.0f %.0f %.0f %.0f" % (x, y, w, h))
