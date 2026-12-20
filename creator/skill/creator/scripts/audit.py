#!/usr/bin/env python3
"""Rank Khushi's posts against her own median.

Usage: python3 -I audit.py log.tsv [--since YYYY-MM-DD]

The log is tab-separated with a header row; columns are listed in references/metrics.md.
Empty cells are allowed and are skipped, never guessed.
"""
import argparse, csv, statistics as st


def num(v):
    try:
        return float(str(v).replace(",", "").replace("%", "").strip())
    except ValueError:
        return None


def per_k(a, b):
    return None if a is None or not b else a / b * 1000


def fmt(v, d=0, suffix=""):
    return "-" if v is None else f"{v:,.{d}f}{suffix}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--since", default="")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.log, encoding="utf-8"), delimiter="\t"))
    if a.since:
        rows = [r for r in rows if r.get("date", "") >= a.since]
    if not rows:
        print("No posts in the log yet."); return
    by_fmt = {}
    for r in rows:
        v = num(r.get("views"))
        if v is not None:
            by_fmt.setdefault(r.get("format", "post"), []).append(v)
    med = {f: st.median(v) for f, v in by_fmt.items()}
    for r in rows:
        v, reach = num(r.get("views")), num(r.get("reach"))
        m = med.get(r.get("format", "post"))
        r["_x"] = v / m if v is not None and m else None
        base = reach or v
        r["_sends"] = per_k(num(r.get("shares")), base)
        r["_saves"] = per_k(num(r.get("saves")), base)
        r["_follows"] = per_k(num(r.get("follows")), base)
    dates = sorted(r.get("date", "") for r in rows if r.get("date"))
    print(f"AUDIT  {len(rows)} posts  {dates[0] if dates else '?'} to {dates[-1] if dates else '?'}")
    print("medians: " + ", ".join(f"{f} {m:,.0f} views" for f, m in med.items()))
    print()
    hdr = f"{'x med':>6} {'views':>8} {'nonfol':>6} {'hold3':>6} {'sends/k':>8} {'saves/k':>8} {'fol/k':>6}  post  [series]  hook"
    ranked = sorted(rows, key=lambda r: (r["_x"] or 0), reverse=True)
    print(hdr); print("-" * len(hdr))
    for r in ranked:
        print(f"{fmt(r['_x'],1,'x'):>6} {fmt(num(r.get('views'))):>8} {fmt(num(r.get('nonfollower_pct')),0,'%'):>6} "
              f"{fmt(num(r.get('hold3_pct')),0,'%'):>6} {fmt(r['_sends'],1):>8} {fmt(r['_saves'],1):>8} {fmt(r['_follows'],1):>6}  "
              f"{r.get('post','')}  [{r.get('series','-')}]  {r.get('hook','')[:50]}")
    print()
    n = len(rows)
    if n < 10:
        print(f"Only {n} posts: read these as hints, not patterns. Patterns start at about 10, trust them at 30.")
    top, bot = ranked[: max(1, n // 3)], ranked[-max(1, n // 3):]

    def avg(rs, k):
        vals = [num(r.get(k)) for r in rs if num(r.get(k)) is not None]
        return st.mean(vals) if vals else None

    for k, label in [("hold3_pct", "stayed past 3s"), ("nonfollower_pct", "non-follower share"), ("length_s", "length (s)")]:
        t, b = avg(top, k), avg(bot, k)
        if t is not None and b is not None:
            print(f"top third vs bottom third, {label}: {t:.0f} vs {b:.0f}")
    reach_no_follow = [r for r in rows if (r["_x"] or 0) >= 2 and (r["_follows"] is not None and r["_follows"] < 2)]
    if reach_no_follow:
        print("Travelled but converted few followers: " + ", ".join(r.get("post", "") for r in reach_no_follow)
              + ". That points at the profile, not the reel.")


if __name__ == "__main__":
    main()
