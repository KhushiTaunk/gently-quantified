"""What the Figma build needs for the standalone wardrobe post: per slide a transparent drawing at 2x (no heading, no handwritten notes)
and labels.json with the handwritten notes and their positions. Run: python3 -I export_figma.py [4 5 6 7 8]   (7 = correction + side-eye, 8 = receipt; 13 Dec)
Slides 1 to 3 reuse the drawings already in Figma (post 2, section 3155:2372)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_w as BW
B = BW.B
OUT = os.path.join(HERE, "figma"); os.makedirs(OUT, exist_ok=True)
TXT = re.compile(r'<text x="([\d.]+)" y="([\d.]+)" font-size="([\d.]+)" text-anchor="(\w+)" fill="(#\w+)" font-weight="(\d+)"[^>]*>(.*?)</text>')
def shot(html_path, png):
    subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--default-background-color=00000000",
                    "--force-device-scale-factor=2", "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw", "--window-size=1080,1350",
                    "--screenshot=" + png, "file://" + html_path], stderr=subprocess.DEVNULL)
cap = {}
orig = B.page
B.page = lambda bg, layers, html: (bg, layers, html)
want = sys.argv[1:] or ["4", "5", "6", "7", "8"]
for k in [w for w in want if w in ("5", "6", "7", "8")]:
    name, fn = BW.SLIDES[k]
    bg, layers, html = fn()
    texts, clean = [], []
    for svg in layers:
        for m in list(re.finditer(r'<g font-family="[^>]*>(.*?)</g>', svg, re.S)):
            for t in TXT.finditer(m.group(1)):
                texts.append(dict(x=float(t.group(1)), y=float(t.group(2)), size=float(t.group(3)), anchor=t.group(4), fill=t.group(5), weight=int(t.group(6)), text=t.group(7).replace("&amp;", "&")))
            svg = svg.replace(m.group(0), "")
        clean.append(svg)
    keep = html[html.index("<div class=\"abs\" style=\"left:190px"):] if k == "8" else ""          # 8: the receipt itself is the drawing
    page = orig("transparent", clean, keep).replace("html,body{", "html,body{background:transparent;")
    hp = os.path.join(OUT, "drawing-%s.html" % k); open(hp, "w").write(page)
    shot(hp, os.path.join(OUT, "drawing-%s.png" % k)); os.remove(hp)
    cap[k] = dict(name=name, bg=bg, texts=texts, html=html)
    print(k, name, bg, len(texts), "notes")
B.page = orig
if "4" in want:                                                # the sorted wardrobe, as it rests in the video (t = 5 s), without its words
    s = open(os.path.join(HERE, "video", "slide4.html")).read()
    s = s.replace("html,body{margin:0;background:#fff}", "html,body{margin:0;background:transparent}").replace('<rect width="1080" height="1350" fill="#fff"/>', "")
    s = re.sub(r'<text class="eb".*?</text><text class="hd".*?</text><text class="sb".*?</text>', "", s)
    s = s.replace('src="../prototype/data.js"', 'src="../prototype/data.js"').replace("render(0);", "render(5);gL.setAttribute('opacity',0);")
    hp = os.path.join(HERE, "video", "_still.html"); open(hp, "w").write(s)
    shot(hp, os.path.join(OUT, "drawing-4.png")); os.remove(hp)
    D = json.loads(open(os.path.join(HERE, "prototype", "data.js")).read()[len("window.WARDROBE="):-1])
    texts = []
    for l in D["states"]["wear"]["labels"]:
        texts.append(dict(x=l["x"], y=368, size=40, anchor="middle", fill="#3F3B37", weight=600, text=str(l["n"]), font="Sora"))
        texts.append(dict(x=l["x"], y=406, size=27, anchor="middle", fill="#5E5E5E", weight=500, text=l["label"]))
    cap["4"] = dict(name="4-vibe-coded", bg="#FFFFFF", texts=texts, html="")
    print("4 4-vibe-coded", len(texts), "labels")
old = {}
lp = os.path.join(OUT, "labels.json")
if os.path.exists(lp): old = json.load(open(lp))
old.update(cap); json.dump(old, open(lp, "w"), indent=1)
