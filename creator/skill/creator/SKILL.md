---
name: creator
description: Khushi's content-creation skill for her Instagram (@khushitaunk.design) and LinkedIn. Use it EVERY time she asks for a reel script, hook, caption, carousel, post idea, cover text, weekly content plan, a "cut-down" short reel, a LinkedIn version of a post, or an audit of how her posts performed (Insights screenshots, views, "what's working", "why did this flop"). Also use it when she says "creator", "next post", "this week's reel", "One page, read slowly", "Dear follower" or "Notebook to screen". It knows her voice, pace (128 words a minute when speaking), colours, fonts, series formats and the measuring method, so drafts come out in her style the first time. Not for day-job product work.
---

# Creator

Khushi is a product designer in Bangalore who draws her life as data by hand, then builds it
with AI so people can play with it. Her strategy doc is "Khushi's creator strategy"
(https://claude.ai/artifact/AsmkaF8RQNfEbFWBSpX5qK). This skill turns that strategy into
repeatable jobs.

**The one test every post must pass:** did she take something ordinary from her life, draw
it, and make it move? If a draft does not, say so before polishing it.

## Before any job

1. Read `references/voice.md`. Always. Her voice is the product.
2. Read the reference the job needs (listed per job below).
3. Check the log at `~/Documents/Git_files_and_claude_skills/Gently_Quantified/instagram/log.tsv`
   so you do not repeat a hook or theme from the last two weeks.

## Hard rules

- **No em dashes anywhere.** Hyphens or commas. `scripts/caption.py` checks this.
- **Never invent data.** No made-up counts, views, dates or encodings. A missing number becomes
  `{{number}}` and gets flagged to her.
- **Never name a work task, feature, customer or colleague.** Day-job work appears only with her
  manager's OK, and only what she has cleared.
- **Professional altitude** for anything public (see voice.md): a recruiter may read it.
- **You write, she posts.** Never post, comment, like, follow or DM on her behalf, never log in to
  Instagram as her, never automate any of it.
- **Show the hand.** Every post includes something hand-made: a pencil line, a scan, her
  handwriting, her face. It is her edge and it keeps her clear of Instagram's originality rules.

## The jobs

### 1. Script (a face reel)
Read `references/formats.md` (hooks, structures, series).
1. Ask for or pick the idea; name its series and the audience rung the first 3 seconds speak to.
2. Write **three hooks** in different patterns from formats.md. Recommend one and say why.
3. Write the script in her spoken voice: short lines, one beat each, the payoff visual named in
   brackets, e.g. `[cut to the roller coaster]`.
4. Time it: save as a .txt and run `python3 -I scripts/beats.py script.txt --target 60`.
   Her pace is 128 wpm while speaking. Fix every flag it raises.
5. Add the on-screen text for the first frame (max 8 words), a cover line (max 7 words), the
   caption (job 3) and one pinned comment.
6. End with the ask (comment keyword, open the site, or "next Sunday: ...").

### 2. Carousel (no camera)
Read `references/brand.md`.
1. Plan the slides as a list first (cover, 3 to 8 content slides, close). One idea per slide.
2. Write a slides JSON (format in `scripts/carousel.py --help`) and run
   `python3 -I scripts/carousel.py slides.json out_dir`. It renders 1080x1350 PNGs with
   headless Chrome (needs network for Google Fonts).
3. Look at every PNG before showing her. Check text never covers a drawing, and that the cover
   reads at thumbnail size.
4. Write the caption with job 3. Add alt text per slide (it is indexed by Google).

### 3. Caption
1. First line = the hook, under 125 characters, so it is fully visible before "more".
2. Body: 2 to 6 short lines that ADD to the post (a new angle, the why, the how), never a recap
   of what she says in the reel.
3. One ask. Up to 5 hashtags. Two or three search phrases people actually type
   ("habit tracker", "data visualization", "journal ideas").
4. Run `python3 -I scripts/caption.py caption.txt --keywords "habit tracker,data visualization"`
   and fix every FAIL.

### 4. Cut-down (a short no-face reel, 15 to 30 s)
Read `references/pipeline.md`. Pick the source: a site scroll, a page being drawn, or a UI
walkthrough. For a walkthrough, prefer a Claude Motion artifact (exports MP4). For a site
capture, reuse her CDP + Swift pipeline. There is no ffmpeg on her Mac; do not install it
without asking. Give it its own new hook: it is a new post, not a trailer.

### 5. Sunday audit
Read `references/metrics.md`.
1. Ask for Insights screenshots (or numbers) of every post since the last audit; add rows to
   log.tsv.
2. Run `python3 -I scripts/audit.py <log.tsv>`.
3. Report: the top and bottom posts by multiple of her median, what separates them, one thing
   to do more of, one thing to stop, and how confident you are (below 10 posts, say patterns
   are not yet reliable).

### 6. Weekly plan
Read `references/formats.md` and the latest audit. Output the week: Sunday face reel, Wednesday
carousel, Friday cut-down, daily stories, plus 10 accounts for the 20-minute engagement round
(5 bigger, 3 peers, 2 who could hire or book her). Save it to
`Gently_Quantified/instagram/plans/<YYYY-MM-DD>.md`.

### 7. LinkedIn version
Same story, professional framing: open with a first-person line under 40 characters, short
paragraphs, the video attached, link in the body as a plain URL, 0 to 2 hashtags. Bold or
italic only through Unicode letters (LinkedIn has no formatting); keep hashtags and links plain.

## Output

Return copy in fenced blocks she can paste. Put files in
`Gently_Quantified/instagram/<post-slug>/`. Name what she must check or supply
(a number, a photo, her manager's OK) at the top, not buried at the end.
