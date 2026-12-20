"""Builds capture-develop-frame.html (the published prototype page) from prototype.template.html, inlining the five slides.
Run: python3 -I build_prototype.py   (after build_c2.py and the sips step that writes jpg/)"""
import base64, os
H = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(H, "prototype.template.html")).read()
for k, f in (("S1", "1-wardrobe"), ("S2", "2-by-hand"), ("S3", "3-how-to-read"), ("S4", "4-vibe-code"), ("S5", "5-for-fun")):
    t = t.replace("{{%s}}" % k, "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(H, "jpg", f + ".jpg"), "rb").read()).decode())
assert "{{" not in t and "—" not in t
open(os.path.join(H, "capture-develop-frame.html"), "w").write(t)
print("ok", len(t) // 1024, "KB")
