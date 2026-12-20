# Creator, a Claude skill for solo creators

Scripts, hooks, captions, carousels, cut-downs, weekly plans, LinkedIn versions and honest
post audits, written in your own voice. Made by @khushitaunk.design.

## Install

**Claude app (claude.ai or desktop):** Settings > Capabilities > Skills > Upload skill, and
choose `creator.zip`.

**Claude Code:** unzip so the folder sits at `~/.claude/skills/creator/` (SKILL.md inside it).

## First use

Say "creator, set me up". Claude asks about nine questions (what you make, your voice, what
stays private, your pace, your rhythm, your look) and writes the answers into
`references/profile.md`. After that, ask for "a reel script about ...", "a carousel for ...",
"a caption", "this week's plan" or "audit my last posts".

## What is inside

- `SKILL.md`: the seven jobs and the hard rules (never invent numbers, you write and the
  person posts, nothing is automated on Instagram).
- `references/`: your profile, voice rules, hook patterns and series, slide layout, how to
  measure, and video tooling notes.
- `scripts/`: `beats.py` times a script at your pace, `caption.py` checks a caption,
  `carousel.py` renders 1080x1350 slides with headless Chrome, `audit.py` ranks posts against
  your own median. Python 3, no extra packages.
- `templates/log.tsv`: the post log header.
