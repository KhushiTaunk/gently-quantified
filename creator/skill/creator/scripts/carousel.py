#!/usr/bin/env python3
"""Render Instagram carousel slides (1080x1350 PNG) in Khushi's style with headless Chrome.

Usage: python3 -I carousel.py slides.json out_dir

slides.json:
{
  "ground": "#FFFFFF",                       optional default background
  "slides": [
    {"kind": "cover", "eyebrow": "ONE PAGE, READ SLOWLY · 03", "title": "Seven little suns",
     "image": "/abs/path/page.jpg"},
    {"kind": "image", "image": "/abs/path.jpg", "eyebrow": "THE WHOLE PAGE", "note": "handwritten line"},
    {"kind": "line", "text": "I went quiet.", "ground": "#141210", "color": "#FFFFFF"},
    {"kind": "steps", "title": "How to read it", "items": ["Each ray is a habit", "..."],
     "image": "/abs/path/optional.jpg"}
  ]
}
Any slide may set "ground", "color" or "alt". Images are shown whole (contain), never cropped.
Needs network for Google Fonts (DynaPuff, Shantell Sans, Sora).
"""
import html, json, os, subprocess, sys

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1080, 1350
FONTS = ("https://fonts.googleapis.com/css2?family=DynaPuff:wght@500;600&"
         "family=Shantell+Sans:wght@400;500&family=Sora:wght@400;600&display=swap")
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Sora',sans-serif;color:var(--fg)}
.eb{position:absolute;left:80px;top:84px;font:600 28px/1 'Sora',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#F3B146}
.ti{position:absolute;left:80px;right:80px;top:132px;font:600 64px/1.12 'DynaPuff',sans-serif;color:var(--tc)}
.img{position:absolute;left:80px;right:80px;display:flex;align-items:center;justify-content:center}
.img img{max-width:100%;max-height:100%;object-fit:contain}
.note{position:absolute;left:80px;right:80px;bottom:190px;font:500 38px/1.3 'Shantell Sans',cursive;color:var(--fg)}
.line{position:absolute;left:80px;right:80px;top:0;bottom:160px;display:flex;align-items:center;font:600 84px/1.12 'DynaPuff',sans-serif}
.steps{position:absolute;left:80px;right:80px;top:250px;list-style:none;counter-reset:n}
.steps li{counter-increment:n;font:400 36px/1.4 'Sora',sans-serif;margin:0 0 30px 64px;position:relative}
.steps li::before{content:counter(n);position:absolute;left:-64px;top:2px;width:44px;height:44px;border-radius:22px;
 background:#F3B146;color:#141210;font:600 24px/44px 'Sora',sans-serif;text-align:center}
"""


def esc(s):
    return html.escape(str(s or ""))


def img(path, top, bottom):
    if not path:
        return ""
    return f'<div class="img" style="top:{top}px;bottom:{bottom}px"><img src="file://{esc(path)}"></div>'


def slide_html(s, ground):
    g = s.get("ground", ground)
    dark = g.lower() in ("#141210", "#000", "#000000", "#111", "#1a1a1a")
    fg = s.get("color", "#FFFFFF" if dark else "#2B2B2B")
    tc = s.get("color", "#FFFFFF" if dark else "#5E5E5E")
    k = s.get("kind", "image")
    body = ""
    if s.get("eyebrow"):
        body += f'<div class="eb">{esc(s["eyebrow"])}</div>'
    if k == "cover":
        body += f'<div class="ti">{esc(s.get("title"))}</div>' + img(s.get("image"), 330, 170)
    elif k == "image":
        top = 150 if s.get("eyebrow") else 80
        bottom = 300 if s.get("note") else 170
        body += img(s.get("image"), top, bottom)
        if s.get("note"):
            body += f'<div class="note">{esc(s["note"])}</div>'
    elif k == "line":
        body += f'<div class="line">{esc(s.get("text"))}</div>'
    elif k == "steps":
        body += f'<div class="ti">{esc(s.get("title"))}</div>'
        items = "".join(f"<li>{esc(i)}</li>" for i in s.get("items", []))
        body += f'<ol class="steps">{items}</ol>'
        if s.get("image"):
            body += img(s["image"], 250 + 74 * len(s.get("items", [])) + 40, 170)
    else:
        raise SystemExit(f"unknown slide kind: {k}")
    return (f'<!doctype html><html><head><meta charset="utf-8"><link href="{FONTS}" rel="stylesheet">'
            f'<style>{CSS}</style></head><body><div class="s" style="background:{esc(g)};--fg:{fg};--tc:{tc}">'
            f'{body}</div><script>document.fonts.ready.then(()=>document.body.dataset.ready=1)</script></body></html>')


def main():
    if len(sys.argv) != 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); return
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
    ground = spec.get("ground", "#FFFFFF")
    alts = []
    for i, s in enumerate(spec["slides"], 1):
        if s.get("image") and not os.path.exists(s["image"]):
            raise SystemExit(f"slide {i}: image not found: {s['image']}")
        hp = os.path.join(out, f"slide-{i:02d}.html")
        open(hp, "w", encoding="utf-8").write(slide_html(s, ground))
        png = os.path.join(out, f"slide-{i:02d}.png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--virtual-time-budget=9000", "--run-all-compositor-stages-before-draw",
                        f"--window-size={W},{H}", f"--screenshot={png}", "file://" + hp],
                       stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=False)
        print(("ok   " if os.path.exists(png) else "FAIL ") + png)
        alts.append(f"slide {i}: {s.get('alt', '')}")
    open(os.path.join(out, "alt-text.txt"), "w", encoding="utf-8").write("\n".join(alts) + "\n")


if __name__ == "__main__":
    main()
