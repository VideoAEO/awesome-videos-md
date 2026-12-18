# Tools for Sage Flowchart

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| Python with [Pillow](https://python-pillow.org) and NumPy (`kit/sage.py`) | Flowcharts, title pages, the wavy-line sage stage, code and terminal cards, chart pages, pills, bars and every word, frame by frame. Picked because diagrams and type are exact in code, and the kit already draws every beat. HTML and SVG in headless Chrome ([Playwright](https://playwright.dev)) works equally well if you prefer it | Free | Required |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4), [Inter](https://fonts.google.com/specimen/Inter), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | Titles and pills; diagram labels; code | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself in a warm, softly lit room, or run the graphics full screen with no face (the "No face" plan) |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Reads the HeyGen clips, crossfades, encodes; `kit/mix.py` uses it to mix the sound | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen for the face plan you pick, and only for the face spots: light about 15%, medium about 30%, heavy about 45% of the video's length (check HeyGen's current per-minute price for Avatar video at 1080p). A 6 minute medium video is about 1.8 face minutes. Everything else is code. A 6 minute video needs about 840 words of voice-over (the source runs at about 140 words a minute).

## A better tool we don't have yet

A diagram tool with auto-layout and animation (such as Motion Canvas) would build the flowcharts faster than hand-placed SVG. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`. (Only if you build in HTML instead: `npm i playwright` then `npx playwright install chromium`.)
3. Download the fonts (Source Serif 4, Inter and JetBrains Mono, free on Google Fonts) and put the .ttf files in `kit/fonts/`; the kit falls back to system fonts without them.
4. Smoke test: `cd kit && python3 sage.py` (six stills in /tmp), then `python3 demo.py still 6.5 /tmp/flow.png`.
