"""Builds what-i-do-here.html (the review page) from prototype.template.html, inlining the two slides and the two earlier covers.
Run: python3 -I build_prototype.py   (after build_c3.py and the sips step that writes jpg/)"""
import base64, os
H = os.path.dirname(os.path.abspath(__file__))
import sys
BOARD = "board" in sys.argv[1:]
TEMPLATE = "board.template.html" if BOARD else "prototype.template.html"
OUTFILE = "pin-board.html" if BOARD else "what-i-do-here.html"
t = open(os.path.join(H, TEMPLATE)).read()
SRC = {"S1": "jpg/board-1-what-i-do.jpg" if BOARD else "jpg/1-what-i-do.jpg", "S2": "jpg/board-2-coming-up.jpg" if BOARD else "jpg/2-coming-up.jpg",
       "P2": "../carousel-2-capture-develop-frame/jpg/1-wardrobe.jpg", "P1": "../carousel-1-hello-again/v2/jpg/1-hello-again.jpg"}
for k, f in SRC.items():
    t = t.replace("{{%s}}" % k, "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(H, f), "rb").read()).decode())
assert "{{" not in t and "\u2014" not in t
open(os.path.join(H, OUTFILE), "w").write(t)
print("ok", len(t) // 1024, "KB")
