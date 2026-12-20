# Creator

How the posts and reels on [@khushitaunk.design](https://www.instagram.com/khushitaunk.design/) are
made: hand-drawn data, vibe coded into something that moves, written in my own voice.

- **Start with [CONTEXT.md](CONTEXT.md).** It holds the positioning, the rules, the look, how each
  post was built and what is still open. Give it to Claude and say "Read CONTEXT.md and help me make
  the next post the same way."
- **[skill/creator](skill/creator/SKILL.md)** is my Claude skill for scripts, carousels, captions,
  cut-downs, weekly plans, LinkedIn versions and audits. Copy the folder to `~/.claude/skills/creator/`.
- **[skill-shareable/creator.zip](skill-shareable/creator.zip)** is the same skill with nothing of mine
  in it, for anyone to set up for themselves. Install steps are in its README.
- **posts/**, **reels/** and **drawing-kit/** hold the build scripts (Python, Node, Swift and headless
  Chrome, no ffmpeg).
