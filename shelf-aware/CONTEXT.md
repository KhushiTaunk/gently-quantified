# Shelf Aware: full context for picking up where we left off

Last updated: 20 Dec 2026. Covers everything from the first build (24 Nov 2026) to the Instagram and LinkedIn plan (14 Dec 2026).

**How to use this file:** start a new chat with Claude, attach or paste this file and say
"Read CONTEXT.md and continue Shelf Aware from where we left off." Everything Claude needs is here:
what the piece is, every decision Khushi made, how the page works, how to change it, how to publish it,
and what is still open.

---

## 1. What it is

**Shelf Aware, "my reading, inside out".** A personal data piece in the Gently Quantified family.
Khushi's 25 recent reads are drawn as a doodle library. Every spine is coloured by the feelings the book left
her with, in the order they arrived. You walk sideways along one aisle, tap a keeper to follow a feeling, and
tap a book to watch its feelings roll into a tube as marbles. The idea comes from Pixar's film Inside Out
(credited in the footer, not affiliated); the little keepers are original characters.

| What | Where |
| - | - |
| Public page | https://khushitaunk.github.io/gently-quantified/shelf-aware/ |
| claude.ai artifact (private, Version 11) | https://claude.ai/artifact/S8xr4bnn8S58ZQC6PnPKES (slug `cb9116d2-56a6-4258-90aa-4a6906190c53`) |
| Gently Quantified home hub (lists it, card links to the public page) | https://claude.ai/artifact/DsBx6JV15uSMo6Jfq673bn |
| Source of truth on disk | `Gently_Quantified/shelf-aware/index.html` |
| Link-preview image | `Gently_Quantified/shelf-aware/share.jpg` (1200x630) |
| Preview image script | `Gently_Quantified/shelf-aware/tools/shot.mjs` |
| GitHub repo (GitHub Pages) | `git@github.com:KhushiTaunk/gently-quantified.git`, local clone `Gently_Quantified/site/` |
| Reel and LinkedIn drafts | `Gently_Quantified/instagram/reel-3-shelf-aware/` |

## 2. Where it stands now

- Version 11 is live as the artifact and as the public page; the two are the same page.
- Public on GitHub Pages since 14 Dec 2026, published the same way as My Other Desks (the work cafes map).
- The hub's Shelf Aware card links to the public page.
- Reel 3 script, caption, cover line, pinned comment and LinkedIn post are written and checked (section 9).
  Not recorded or posted yet.

## 3. Khushi's standing rules (never break these)

1. **No spoilers.** Never show stretch names or plot beats ("Lanka, War and fire, Banished" was her example of what not to do). The page shows feelings only.
2. **Original keepers only.** The keepers are original doodle blobs. Never draw or embed Inside Out's characters (not even near-copies, which are still Disney's designs), film stills or the soundtrack.
3. **Credit Inside Out in the footer**, with "not affiliated".
4. **No em dashes or en dashes anywhere** (page, captions, docs). Use a hyphen or a comma.
5. **Light mode only.** The page ignores the device theme.
6. **No analysis sections.** She removed "every journey side by side", how books open and end, one feeling or all, and authors I went back to: "I want a reason for users to open my artifact rather than just giving my own analysis."
7. **Keep it clean:** "don't clutter anything, it looks very clean and neat now."
8. **Feelings are reader-mood words, not Inside Out's emotions.** A thriller is Tense, a whodunit is Mysterious, never "fear".
9. **Her read beats genre labels.** When she corrects a book, change that book's stretches.
10. **Real book covers need her explicit OK before downloading.** Asked, never answered. Do not download.
11. **First-person, warm, professional copy** (a recruiter may read it).

## 4. The look

- Gently Quantified palette and doodle hand: GQ white paper, pencil-hatch fills, wobble filter, ink outlines.
- Fonts: DynaPuff (title only), Shantell Sans (handwritten roles), Sora (body). Google Fonts.
- **The nine feelings and their colours** (never put two near-identical hues side by side; indigo next to blue confused her):

| Feeling | Colour |
| - | - |
| Tense | red |
| Mysterious | violet `#8A6FE0` |
| Dark | graphite |
| Sad | blue |
| Romantic | pink |
| Hopeful | yellow |
| Adventurous | green |
| Reflective | plum `#BF3E98` |
| Inspiring | orange |

Ink `#2A2622`, surface `#F7F5F1`, line `#E6E3DE`, paper `#FFF8EA`, wood `#D9A05B`.

## 5. Page anatomy (Version 11)

Top to bottom:

1. **Masthead** "Shelf Aware", tagline "my reading, inside out".
2. **How to read**.
3. **The library** (pinned to the screen while you scroll; scrolling walks sideways):
   - Head row: a status line ("Romantic, the swooner. 'Four love stories...' It leads four and turns up in 10 of 25. Show all") and the nine **keepers sitting on their pills**, each with its share of everything read. The pills are the only place to pick a feeling.
   - A thin hand-drawn **ceiling line** under the keepers. The lamps hang from it on small roses. (No brown wood: she asked to remove it.)
   - The **room**: three bookcases (9 / 8 / 8 books, list order), pendant lamps, a ladder, a plant, an armchair and floor lamp at "end of the aisle, for now".
   - Foot row: "book 1", a mini-map with one tick per book and a book cart that rolls as you walk, "book 25".
4. **Footer** with the Inside Out credit.

**Following a feeling (decided, she chose "Option 2"):**
- The room below the ceiling washes in the feeling's colour. Deep at the top, easing toward the floor:
  `linear-gradient(to bottom, fc 92%, fc 70% @35%, fc 48% @70%, fc 32% @100%)` mixed with white, drawn by `.lib-view::before`.
  She found a fade to 10% too weak.
- The keepers and status text stay on white above the ceiling, so the colour never hides text.
- The picked pill keeps its own feeling colour, plus an ink outline, an offset shadow and a 3px lift.
- Books without that feeling fade; matching books show a percentage tag.
- The bookcases stay lit; the floor and map stay paper.

**Opening a book:** the popup grows out of the pulled spine and slips back on close. Wide (max 1120px), two columns:
the cover on the left (a drawn stand-in cover until real covers ship), the "analysis board" on the right: a tube of marbles,
the journey chart uncovered stretch by stretch as marbles land, and the keepers at a curved console. One marble per notch of grip.
Round chevrons left and right, round X top right, a faint "Book n of N" pill. Popup meta shows Goodreads genres.

**Other details:** doodle-hand cursor (open hand over a book, fist while pressing, pointing finger on keepers).
Books scale with window height. With reduced motion the library becomes a plain sideways-scrolling strip.

## 6. Data

Each book is six equal stretches of story. Each stretch has 100 points spread over the nine feelings and a grip score 1 to 5.
A book's overall mix is the grip-weighted average. Spine = top block (leading feeling) plus six bands.
All data is embedded in `index.html` in the `BOOKS` array: `t` title, `a` author, `p` pages, `y` year, `k` genres,
`n` one-line note, `s` the six stretches (`g` grip, `m` feeling points).

**Where the feelings came from:** five research passes over plot summaries, chapter guides and reader reviews, mapped into the
reader-mood words (StoryGraph's mood vocabulary plus Romantic), then Khushi's corrections. It is Claude's reading plus her
corrections, not her own page-by-page ratings. Thinnest sourcing: The Silent Widow, Chase the Change.

**Her corrections so far:**
- The Seven Husbands of Evelyn Hugo felt like suspense ending in a big revelation, so it is led by Mysterious (33), Romantic second, the reveal near the end.
- The Fifth Mountain, Norwegian Wood and It Starts with Us were re-weighted (Reflective, Romantic, Romantic) to match how readers shelve them.

**Headline numbers used in the reel:** Hopeful leads 0 of 25 books but turns up in 20. Sad leads 3 and turns up in 20.
Romantic leads 4 and turns up in 10. Mysterious leads 2. Shares of everything read: Tense 16%, Sad 16%, Reflective 14%,
Dark 11%, Inspiring 11%, Mysterious 9%, Romantic 9%, Hopeful 9%, Adventurous 5%.

**The 25 books (list order = shelf order), top three feelings:**

| Book | Author | Top feelings |
| - | - | - |
| It Ends with Us | Colleen Hoover | romantic 41, dark 31, sad 21 |
| It Starts with Us | Colleen Hoover | romantic 34, tense 20, hopeful 20 |
| Atomic Habits | James Clear | inspiring 60, reflective 23, hopeful 17 |
| False Impression | Jeffrey Archer | tense 41, mysterious 21, adventurous 14 |
| The Seven Husbands of Evelyn Hugo | Taylor Jenkins Reid | mysterious 33, romantic 22, sad 17 |
| The Forest of Enchantments | Chitra Banerjee Divakaruni | sad 23, dark 18, tense 17 |
| The Forty Rules of Love | Elif Shafak | reflective 32, romantic 25, sad 19 |
| Three Daughters of Eve | Elif Shafak | reflective 33, tense 20, sad 17 |
| Before the Coffee Gets Cold | Toshikazu Kawaguchi | sad 35, reflective 31, hopeful 26 |
| The Silent Patient | Alex Michaelides | tense 38, mysterious 35, dark 14 |
| The Compound Effect | Darren Hardy | inspiring 60, reflective 27, hopeful 12 |
| Chase the Change | Sandeep Jain | inspiring 52, reflective 36, hopeful 12 |
| The Palace of Illusions | Chitra Banerjee Divakaruni | romantic 22, dark 20, sad 20 |
| Norwegian Wood | Haruki Murakami | romantic 37, sad 34, reflective 14 |
| The Silent Widow | Sidney Sheldon and Tilly Bagshawe | tense 38, mysterious 27, dark 19 |
| The Immortals of Meluha | Amish Tripathi | adventurous 39, tense 30, romantic 11 |
| The Secret of the Nagas | Amish Tripathi | tense 38, adventurous 23, mysterious 14 |
| The Oath of the Vayuputras | Amish Tripathi | tense 26, sad 23, dark 18 |
| The Metamorphosis | Franz Kafka | dark 51, sad 31, reflective 13 |
| Rich Dad Poor Dad | Robert Kiyosaki and Sharon Lechter | inspiring 53, reflective 40, hopeful 8 |
| The Unexpected Guest | Agatha Christie | mysterious 42, tense 26, sad 21 |
| When Breath Becomes Air | Paul Kalanithi | sad 47, reflective 38, hopeful 8 |
| The Family Upstairs | Lisa Jewell | tense 32, dark 28, mysterious 22 |
| The Alchemist | Paulo Coelho | inspiring 21, reflective 18, adventurous 18 |
| The Fifth Mountain | Paulo Coelho | reflective 28, sad 18, tense 14 |

Source list: her Google Sheet "Recent Book Reads", plus The Alchemist and The Fifth Mountain.

## 7. How it was built (version history and her feedback)

All versions up to 11 were built on 24 and 25 Nov 2026.

| Version | What changed, and why |
| - | - |
| v1 to v3 | One doodle shelf, keepers as bookends. Tapping a spine opens a centred popup (she rejected a bottom drawer), built from her own notebook sketch "Analysis board": marble tube on top, chart in the middle, keepers at a console. |
| v4 | Feelings switched to reader-mood words; new colours; keepers sit on their pills; Goodreads genres in the popup. |
| v6 | Light mode only. Wide two-column popup with a drawn stand-in cover. |
| v7 | All analysis sections removed. The pinned walk-through aisle, bigger books, hand cursor, slower marbles (270ms each, 620ms between stretches; she found 130/330 too quick), popup grows from the spine. |
| v8 | Her idea: following a feeling colours the room. Built as "Option 1 (white) / Option 2 (colour)" with a review switch. |
| v9 | The colour behind the status text hid it, so the gradient was flipped pale at the top. |
| v10 | Her idea: a ceiling under the keepers so the lamps don't look like they hang from the pills, and the colour stays in the room ("a mix of one and two"). |
| v11 | She picked Option 2 (switch removed), asked to drop the brown wood from the ceiling, flipped the gradient back to deep at the top, and asked for less fading. |
| Public (14 Dec) | Published to GitHub Pages like the cafes map; hub card relinked. |

The original builder scripts (mk7.py, build2.py, research JSON) lived in a temporary scratchpad and are gone. Everything that
matters is inside `index.html` (data, styles, code), so edit that file directly from now on.

## 8. How to change and publish it

**Edit:** change `Gently_Quantified/shelf-aware/index.html`. It is the page body without a doctype or head (the claude.ai
viewer and `make_site.sh` add those). It starts with a small base style (`body{margin:0}`) that the viewer used to supply.

Key places in the code:
- `BOOKS` array: the data. Edit a book's stretches when she corrects it; the page recomputes everything.
- `GAP=270, REST=620`: marble timing.
- `PF=.07`: lamp parallax.
- `.lib-view::before`: the follow gradient.
- `.ceiling`: the ceiling line SVG (in the `#view` markup); the lamp rose is in `pendant()`.
- `buildRoom()`: builds the aisle; `applyFollow()`: following a feeling; `openBook()` / `closeBook()`: the popup; `play()`: the marbles.

**Update the claude.ai artifact:** publish `index.html` to slug `cb9116d2-56a6-4258-90aa-4a6906190c53`
(read the live version first and pass it as the base version).

**Update the public page:**
1. Run `./make_site.sh` in `Gently_Quantified/` (rebuilds `site/`; it wraps the page in the head and link-preview tags).
2. In `site/`, commit only `shelf-aware/` and anything you meant to change. The story build redraws a pencil texture at a random angle on every run, so `site/index.html` shows a one-line change each time: do not commit that noise (`git checkout -- index.html`).
3. Push to `origin main`. GitHub Pages is live in about 30 seconds.
4. Other pieces share this repo and script (My Other Desks, The hand 2026 dealt me, Santa's Pipeline). If another chat is publishing at the same time, wait for its push first.

**If you copy the page out of the artifact instead** (for example after editing it on claude.ai), the served file arrives
wrapped in the viewer's own `<html><head>...<body>`. Keep only what is between `<body>` and `</body>`, and keep the base style line.

**Remake the link-preview image:** `node shelf-aware/tools/shot.mjs <page url> share2x.jpg`, then
`sips -z 630 1200 share2x.jpg --out shelf-aware/share.jpg`. It loads the page at 1200x630 (2x), scrolls into the library,
follows Romantic and grabs the screen. Plain headless Chrome screenshots come out blank for the pinned library; this script
uses the project's CDP helper with real waits.

**Testing notes:** in the Claude browser preview the first load can report a 0x0 window, so reload once. Animations and
fades only advance while the pane is rendering, so take two screenshots before judging marbles or the colour wash.

## 9. Instagram reel and LinkedIn post (written 14 Dec, not posted)

Files: `Gently_Quantified/instagram/reel-3-shelf-aware/` (`plan.md` shot list, `script.txt`, `caption.txt`, `linkedin.txt`).
Written with her Creator skill (`~/.claude/skills/creator/`); script timed at her 128 words a minute with `beats.py`
(about 57 s, no flags); caption passed `caption.py`.

**Check before recording:** (1) are these really her last 25 books, else say "25 books I read recently"; (2) the Evelyn Hugo
line ("It called Evelyn Hugo a love story") must match how she remembers the correction; (3) a photo or clip of her notebook
sketch for the hand-made beat; (4) no Inside Out soundtrack.

Chosen hook (number with a feeling): "None of my last 25 books was hopeful. Hope still showed up in 20."
Alternatives: "Every colour on this spine is a feeling a book gave me." / "I gave Claude my reading list. It gave me back a library of feelings."

```
[the library with Hopeful followed, twenty spines lit yellow]
None of my last 25 books was hopeful.
Hope still showed up in 20.
[you, holding the notebook sketch]
So I drew my books as feelings.
[the whole shelf]
One spine, one book.
[close on one spine, six bands]
Each band, a part of the story.
[tap Sad: the room turns blue]
Pick a feeling, the room turns blue.
[a book slides out and opens]
Open a book.
[marbles rolling into the tube]
Its feelings roll in, in story order.
[you]
Claude read every story with me.
It called Evelyn Hugo a love story.
To me, it was a mystery.
[tap Evelyn Hugo: violet leads]
So I changed it.
[walking sideways down the aisle]
Then the shelf became a library.
[lamps light as the aisle slides past]
Three bookcases you can walk along.
[back to the yellow room]
Hope never led a single book.
It just kept turning up.
Comment SHELF for the library.
```

On-screen text: "Hope led 0 of my 25 books", then "It still showed up in 20". Cover: "My books, sorted by feelings".
Pinned comment: "Which feeling would your last book be? Tense, mysterious, dark, sad, romantic, hopeful, adventurous, reflective or inspiring?"
Reply to SHELF comments with the public link, by hand or a Meta-approved auto-reply tool. Slot: Sunday 7 to 9 pm IST.

LinkedIn: no separate script. Upload the same reel natively with captions burned in (LinkedIn plays muted) plus the text in
`linkedin.txt` (opens "I sorted 25 books by how they felt.", design calls as hyphen bullets, plain link, two hashtags).
Post a day or two after Instagram. Log the post in `Gently_Quantified/instagram/log.tsv` once it is up.

## 10. Still open

- Real book covers: waiting for her OK to download (Open Library, about 25 JPEGs, about 2 MB). The page loads `covers/<slug>.jpg` files published beside it (the `COVERS` list in the page names which exist); until then it draws a stand-in cover. `make_site.sh` would also need to copy a covers folder.
- The two script facts above, and the notebook sketch photo.
- The hub's My Other Desks card still points to its private artifact, though that page is public too (her call).
- The feeling data is Claude's reading plus her corrections; she may want to re-rate books by her own feel.
