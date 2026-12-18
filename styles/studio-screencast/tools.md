# Tools for Studio Screencast

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| Your screen recordings | The product, shown full frame with no zoom. Record at 1920x1080 (or 2560x1440, scaled down), light mode, browser zoom 110 to 125% so text reads on a phone. A screenshot of each file the voice names, for the fly-ins | Free | Required for product demo and promo; `generic_app()` / `generic_doc()` in `kit/screencast.py` for an explainer |
| Python 3 with Pillow and NumPy (`kit/screencast.py`) | The cursor spot, the 3D file fly-ins, the cold-open preview mat, the wordmark and the follow strip, frame by frame. Picked because each is a few exact, repeatable moves | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) | The few words added | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) on a dark, warm studio background, speaking the voice-over, for the face share you pick (light about 15% recommended, medium about 25%, heavy 40%+, or none). Picked because a talking presenter is the trusted guide here (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself in a dim room with one warm lamp behind, or leave the face out and open on the wordmark over a dark plate |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, speed-ups of typing and loading, the mix (`kit/mix.py`), encoding | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen for the face share you pick (at the light share, about 80 seconds of face for a 9 minute video); the rest is your recordings and code. A 9 minute tutorial needs about 1,500 words of voice-over.

## A better tool we don't have yet

A screen recorder that logs cursor positions and clicks (such as Screen Studio, or a small logging script while you record) would place the cursor spot and its click pulse with no tracking step. Not connected yet: without it, find the cursor in each frame with template matching.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg` and `pip install pillow numpy`.
3. Install the fonts: Inter (free, Google Fonts).
