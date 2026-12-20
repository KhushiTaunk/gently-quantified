#!/usr/bin/env python3
"""Time a reel script at Khushi's speaking pace and flag what loses viewers.

Usage: python3 -I beats.py script.txt [--target 60] [--wpm 128] [--pause 0.6]

One line = one beat. Lines in [brackets] are visual notes and take no speaking time,
but a line like "[hold 2s]" adds that many seconds. Blank lines are ignored.
"""
import argparse, re, sys

NUM_WORDS = r"\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|first|second|half)\b"


def words(s):
    return re.findall(r"[A-Za-z0-9']+", s)


NOUNS = r"\b(flower|bud|page|pages|box|boxes|tick|notebook|diary|site|website|sun|suns|book|books|cafe|cafes|pen|pencil|sketch|roller|coaster|month|week|day|days|list|claude|screen|drawing|habit|habits|garden|kite|jenga|map|shelf|gift|office|goal|goals)\b"


def concrete(s):
    return bool(re.search(r"\d", s) or re.search(NUM_WORDS, s, re.I) or re.search(NOUNS, s, re.I))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--target", type=float, default=60)
    ap.add_argument("--wpm", type=float, default=128, help="her speaking rate; 128 measured Dec 2026")
    ap.add_argument("--pause", type=float, default=0.6, help="seconds of pause between beats")
    a = ap.parse_args()
    lines = [l.strip() for l in open(a.file, encoding="utf-8") if l.strip()]
    t, rows, spoken = 0.0, [], []
    for l in lines:
        hold = re.fullmatch(r"\[hold\s*([\d.]+)\s*s?\]", l, re.I)
        if hold:
            d = float(hold.group(1)); rows.append((t, d, "HOLD", l)); t += d; continue
        if l.startswith("[") and l.endswith("]"):
            rows.append((t, 0.0, "VISUAL", l)); continue
        text = re.sub(r"\[[^\]]*\]", "", l)
        n = len(words(text))
        d = n / a.wpm * 60 + a.pause
        rows.append((t, d, "", l)); spoken.append((t, d - a.pause, text)); t += d
    total_words = sum(len(words(s)) for _, _, s in spoken)
    print(f"BEAT SHEET  {total_words} words  ~{t:.1f}s at {a.wpm:.0f} wpm  target {a.target:.0f}s")
    print("=" * 78)
    first = True
    for st, d, kind, l in rows:
        tag = kind
        if not kind and first:
            tag, first = "HOOK", False
        mark = "  <- over 4s" if d - a.pause > 4 and kind not in ("HOLD", "VISUAL") else ""
        print(f"{int(st//60)}:{st%60:04.1f}  {d:4.1f}s  {tag:6} {l[:58]}{mark}")
    print("-" * 78)
    flags = []
    if spoken:
        h = spoken[0]
        if h[1] > 3.8:
            flags.append(f"Hook takes {h[1]:.1f}s to say. At your pace 8 words is about 3.75s; cut it so the on-screen text and the line land together.")
        if re.match(r"\s*(hey|hi|hello|so|today|in this)", h[2], re.I):
            flags.append("Hook opens with a greeting or preamble. Open on the object or the feeling.")
        if not concrete(h[2]):
            flags.append("Hook has no number, name or concrete noun. Add the thing the viewer will see.")
    long = [l for st, d, k, l in rows if d - a.pause > 4 and k not in ("HOLD", "VISUAL")]
    if long:
        flags.append(f"{len(long)} beat(s) run past 4s. Split them or change what is on screen inside them.")
    run = 0
    for _, _, s in spoken:
        run = 0 if concrete(s) else run + 1
        if run >= 4:
            flags.append("Four lines in a row with nothing concrete. Name a thing, a number or a place."); break
    if len(spoken) > 2:
        a0 = set(w.lower() for w in words(spoken[0][2]) if len(w) > 3)
        a1 = set(w.lower() for w in words(spoken[-1][2]) if len(w) > 3)
        if a0 & a1:
            flags.append("Loop: the last line echoes the hook. Good, rewatches are free reach.")
    if "—" in open(a.file, encoding="utf-8").read():
        flags.append("Em dash found. Replace it with a comma or a full stop.")
    diff = t - a.target
    if diff > 5:
        flags.append(f"{diff:.0f}s over target. Cut about {diff/60*a.wpm:.0f} words. Shorter is usually right.")
    elif diff < -10:
        flags.append(f"{-diff:.0f}s under target. Fine if it says everything; do not pad.")
    if t > 180:
        flags.append("Over 3 minutes: Instagram will not show it to non-followers.")
    for f in flags or ["No flags."]:
        print("- " + f)


if __name__ == "__main__":
    sys.exit(main())
