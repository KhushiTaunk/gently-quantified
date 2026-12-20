# Video pipeline

Her Mac has **no ffmpeg, no PIL, no numpy**. Do not install anything without asking. What works:

| Need | Tool | Where |
| --- | --- | --- |
| Frames from a video | Swift + AVFoundation (`AVAssetImageGenerator`) | write a small grab.swift; see the mac-video-frame-extraction memory |
| Screen recordings from the Desktop | Filenames have a narrow no-break space (U+202F) before "PM" | build the path with `printf '...\342\200\257PM.mov'` |
| Transcript of her voice | On-device or Apple server speech recognition in a signed .app | transcriber9.app in `Gently_Quantified/video/instagram-v2/`; server mode only with her OK |
| Capture a site, timed | Node + Chrome DevTools Protocol, virtual time, scripted scroll and clicks | `Gently_Quantified/video/cdp.mjs`, `capture*.mjs` |
| Compose the reel | Swift + AVFoundation (H.264, audio mux) | `Gently_Quantified/video/compose*.swift`, `video/reel-1/build5.sh` |
| Covers | HTML + headless Chrome | `Gently_Quantified/video/covers/` |
| Animated walkthrough, no camera | Claude Motion artifact (exports MP4) | create from the Motion artifact type |
| HTML to video | HyperFrames (heygen-com/hyperframes, Apache-2.0) | not installed; ask first |

## Her pace

114 words a minute overall, 128 while speaking, with 1 to 4 s pauses. A 60 s reel holds about
110 to 125 words.

## Lessons from past reels

- Her friends found the first cut too long and over-explained. Trim the dead start; do not
  speed up her voice.
- Keep the site fully visible; never crop it to fill the frame.
- Long captures stall: run under `caffeinate`, guard each CDP call, re-shoot click-state
  stretches in one unbroken run after any restart.
- Load web fonts (`document.fonts.load`) before screenshotting text.
- Instagram reels: 1080 x 1920 for full screen, or 1080 x 1350 if it doubles as a feed post.
