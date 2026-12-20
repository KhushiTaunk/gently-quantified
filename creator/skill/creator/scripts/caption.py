#!/usr/bin/env python3
"""Check an Instagram caption against Khushi's rules.

Usage: python3 -I caption.py caption.txt [--keywords "habit tracker,data visualization"]

Shows the ~125 characters visible before "more", then PASS / WARN / FAIL lines.
"""
import argparse, re, textwrap

BANNED = ["whisper", "echoes", "symphony", "tapestry", "magic", "game-changer", "game changer",
          "unlock", "delve", "elevate", "seamless", "in today's video", "stop scrolling",
          "follow for more", "the algorithm loves", "tag someone", "journey"]
ASKS = [r"\bcomment\b", r"\bsave\b", r"\bshare\b", r"\bsend\b", r"\bfollow\b", r"link in bio", r"\bopen\b", r"\bdm\b"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--keywords", default="")
    a = ap.parse_args()
    text = open(a.file, encoding="utf-8").read().strip()
    window = text.replace("\n", " ")[:125]
    print("WHAT THE FEED SHOWS")
    print("+" + "-" * 56 + "+")
    for line in textwrap.wrap(window, 54) or [""]:
        print("| " + line.ljust(54) + " |")
    print("+" + "-" * 45 + " ... more +")
    out = []

    def r(level, name, msg):
        out.append(f"{level:4}  {name:16} {msg}")

    n = len(text)
    r("PASS" if n <= 2200 else "FAIL", "LENGTH", f"{n} / 2200 characters")
    first = text.split("\n", 1)[0]
    r("PASS" if len(first) <= 125 else "WARN", "FIRST LINE", f"{len(first)} characters" + ("" if len(first) <= 125 else ", cut mid-thought in the feed"))
    if re.match(r"\s*(hey|hi|hello|so,|today)", first, re.I):
        r("FAIL", "HOOK", "opens with a greeting or preamble")
    tags = re.findall(r"#\w+", text)
    r("PASS" if len(tags) <= 5 else "FAIL", "HASHTAGS", f"{len(tags)} (cap is 5): {' '.join(tags)}")
    dash = text.count("—") + text.count("–")
    r("PASS" if dash == 0 else "FAIL", "DASHES", "no em or en dashes" if dash == 0 else f"{dash} em/en dash(es): replace with comma or hyphen")
    low = text.lower()
    hits = [b for b in BANNED if b in low]
    r("PASS" if not hits else "FAIL", "BANNED WORDS", ", ".join(hits) if hits else "none")
    asks = sum(1 for p in ASKS if re.search(p, low))
    r("PASS" if asks == 1 else "WARN", "ONE ASK", f"{asks} calls to action found" + ("" if asks == 1 else ", keep exactly one"))
    emoji = len(re.findall(r"[\U0001F300-\U0001FAFF☀-➿]", text))
    r("PASS" if emoji <= 2 else "WARN", "EMOJI", f"{emoji} (keep to 2 or fewer)")
    if a.keywords:
        kws = [k.strip().lower() for k in a.keywords.split(",") if k.strip()]
        miss = [k for k in kws if k not in low]
        r("PASS" if not miss else "WARN", "SEARCH TERMS", f"{len(kws)-len(miss)}/{len(kws)} present" + (f". Missing: {', '.join(miss)}" if miss else ""))
    if re.search(r"\{\{.*?\}\}", text):
        r("FAIL", "PLACEHOLDER", "a {{placeholder}} is still in the text")
    print()
    print("\n".join(out))


if __name__ == "__main__":
    main()
