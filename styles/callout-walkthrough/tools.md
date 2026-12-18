# Tools for Callout Walkthrough

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Callout boxes, lines, captions, pills, title cards and the split-screen panel, as transparent overlays. Picked because words and UI are exact in code (top-level `tools.md`, "Code: HTML, CSS and JavaScript") | Free | Required |
| Your screen recordings | The real product steps. Record at 1920x1080 or larger with the cursor visible (QuickTime, OBS or Loom) | Free | Required for a product demo or promo; generic screens in code for an explainer |
| [Inter](https://fonts.google.com/specimen/Inter), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | Captions and pills; chapter titles and counters | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself against a plain wall, or run the graphics full screen with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost (the face share you pick). The rest is your own recordings and code. A 15 minute tutorial needs about 2,300 words of voice-over.

## A better tool we don't have yet

A screen recorder that logs clicks and cursor positions (such as Screen Studio) would let the callouts and zooms follow the cursor automatically. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`, and for the HTML graphics `npm i playwright` then `npx playwright install chromium`.
3. Install the fonts: Inter and JetBrains Mono (free, Google Fonts).
