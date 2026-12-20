"""Builds hello-again-v2.html (the published prototype page) from prototype.template.html, inlining the five slides.
Run: python3 -I build_prototype.py   (after build_v2.py and the sips step that writes jpg/)"""
import base64, os
H = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(H, "prototype.template.html")).read()
for k, f in (("S1", "1-hello-again"), ("S2", "2-artworks"), ("S3", "3-went-quiet"), ("S4", "4-starting-again"), ("S5", "5-what-i-do")):
    t = t.replace("{{%s}}" % k, "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(H, "jpg", f + ".jpg"), "rb").read()).decode())
assert "{{" not in t and "—" not in t
open(os.path.join(H, "hello-again-v2.html"), "w").write(t)
print("ok", len(t) // 1024, "KB")
