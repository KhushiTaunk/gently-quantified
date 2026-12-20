"""Exports what the Figma build needs: for each slide a transparent drawing (no heading, no handwritten notes) at 2x,
and a JSON list of the handwritten notes with their positions. Run: python3 -I export_figma.py"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_c2 as B
OUT = os.path.join(HERE, "figma"); os.makedirs(OUT, exist_ok=True)
cap = {}
orig = B.page
B.page = lambda bg, layers, html: (bg, layers, html)
TXT = re.compile(r'<text x="([\d.]+)" y="([\d.]+)" font-size="([\d.]+)" text-anchor="(\w+)" fill="(#\w+)" font-weight="(\d+)"[^>]*>(.*?)</text>')
for k in sorted(B.SLIDES):
    name, fn = B.SLIDES[k]
    bg, layers, html = fn()
    texts, clean = [], []
    for svg in layers:
        for m in list(re.finditer(r'<g font-family="[^>]*>(.*?)</g>', svg, re.S)):
            for t in TXT.finditer(m.group(1)):
                texts.append(dict(x=float(t.group(1)), y=float(t.group(2)), size=float(t.group(3)), anchor=t.group(4), fill=t.group(5), weight=int(t.group(6)),
                                  text=t.group(7).replace("&amp;", "&")))
            svg = svg.replace(m.group(0), "")
        clean.append(svg)
    page = orig("transparent", clean, "").replace("html,body{", "html,body{background:transparent;")
    hp = os.path.join(OUT, "drawing-%s.html" % k); open(hp, "w").write(page)
    subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--default-background-color=00000000",
                    "--force-device-scale-factor=2", "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw", "--window-size=1080,1350",
                    "--screenshot=" + os.path.join(OUT, "drawing-%s.png" % k), "file://" + hp], stderr=subprocess.DEVNULL)
    os.remove(hp)
    heads = re.findall(r'<div class="abs (eyebrow|h|sub)"[^>]*>(.*?)</div>', html, re.S)
    cap[k] = dict(name=name, bg=bg, texts=texts, html=html)
    print(k, name, bg, len(texts), "notes")
json.dump(cap, open(os.path.join(OUT, "labels.json"), "w"), indent=1)
