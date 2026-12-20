# Measuring

Raw views mostly reflect follower count. Judge every post against her own median.

## The log

`~/Documents/Git_files_and_claude_skills/Gently_Quantified/instagram/log.tsv`, tab-separated,
one row per post. Leave a cell empty when unknown; never guess.

| Column | Meaning |
| --- | --- |
| date | YYYY-MM-DD posted |
| post | short name |
| format | reel / carousel / image / cutdown |
| series | series name or - |
| hook | first spoken or on-screen line |
| length_s | seconds (reels) |
| views | Insights views |
| reach | accounts reached |
| nonfollower_pct | % of views from non-followers |
| hold3_pct | % still watching at 3 s |
| avg_watch_s | average watch time |
| likes, comments, shares, saves, follows | counts from Insights |

## What audit.py computes

- **Multiple of median**: views / median views of the same format. Above 3x is a signal; below
  1.5x is a normal day.
- **Sends per 1,000 reached**: shares / reach x 1,000. The strongest signal.
- **Saves per 1,000** and **follows per 1,000 reached**.

## How to read it

- Views but no follows: a profile problem (bio, pins, highlights), not a reel problem.
- No views: a hook problem. Compare hold3_pct across posts first.
- Compare hook pattern, series, length and the opening rung. Check day and time last; it is
  almost never the cause.
- Under 10 posts: say patterns are not yet reliable. After 30: trust them.
- Change one thing at a time.

## Baseline (12 Dec 2026, logged out, about 1 day after posting)

480 followers. Reel 1 (diary) 2,939 views; Reel 2 (website, "PART 2") 1,652; 2021 reels
6,967 / 1,764 / 924.
