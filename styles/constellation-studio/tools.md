# Tools for Constellation Studio

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML, CSS and canvas in headless Chrome ([Playwright](https://playwright.dev)) | The violet stage, the glowing sphere, grids, panels and every word, rendered as frames. Picked because words and simple glowing shapes are exact in code (top-level `tools.md`, "Code: HTML, CSS and JavaScript") | Free | Required |
| Python 3 with Pillow and NumPy | Bloom on the sphere, the picture-in-picture face card, the title behind the presenter | Free | Required. `pip install pillow numpy` |
| [Poppins](https://fonts.google.com/specimen/Poppins) and [Inter](https://fonts.google.com/specimen/Inter) | Hook titles and headings; labels and body lines | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself against a plain wall, or run the graphics full screen with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost: price it per minute of face at the share you pick (about 20% recommended). The voice-over is a few thousand ElevenLabs characters for a 10 minute video. Every graphic is code, so there are no image credits.

## A better tool we don't have yet

A real-time particle tool (such as a WebGL shader setup or After Effects with Trapcode) would make the star points and bloom inside the sphere richer than canvas drawing. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`, and for the HTML graphics `npm i playwright` then `npx playwright install chromium`.
3. Install the fonts: Poppins and Inter (free, Google Fonts).
