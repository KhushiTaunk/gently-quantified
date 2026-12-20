"""Exports what the Figma build needs: for slides 3, 4, 5 a transparent drawing (no lettering) at 2x and a JSON list of the
handwritten labels with their positions. Run: python3 -I export_figma.py"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_v2 as B
OUT = os.path.join(HERE, "figma"); os.makedirs(OUT, exist_ok=True)
cap = {}
orig = B.page
B.page = lambda bg, svg, html: (bg, svg, html)
for k, (name, fn) in B.SLIDES.items():
    bg, svg, html = fn()
    m = re.search(r'<g font-family="[^>]*>(.*?)</g>', svg, re.S)
    texts = []
    for t in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)" font-size="([\d.]+)" text-anchor="(\w+)" fill="(#\w+)" font-weight="(\d+)"[^>]*>(.*?)</text>', m.group(1)):
        texts.append(dict(x=float(t.group(1)), y=float(t.group(2)) + B.DY, size=float(t.group(3)), anchor=t.group(4), fill=t.group(5), weight=int(t.group(6)), text=t.group(7).replace("&amp;", "&")))
    svg = svg.replace(m.group(0), "")
    page = orig("transparent", svg, "").replace("html,body{", "html,body{background:transparent;")
    hp = os.path.join(OUT, "drawing-%s.html" % k); open(hp, "w").write(page)
    subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--default-background-color=00000000",
                    "--force-device-scale-factor=2", "--virtual-time-budget=4000", "--window-size=1080,1350",
                    "--screenshot=" + os.path.join(OUT, "drawing-%s.png" % k), "file://" + hp], stderr=subprocess.DEVNULL)
    os.remove(hp)
    cap[k] = dict(bg=bg, texts=texts)
    print(k, bg, len(texts), "labels")
json.dump(cap, open(os.path.join(OUT, "labels.json"), "w"), indent=1)
