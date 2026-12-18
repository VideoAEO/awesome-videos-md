# Tools for Constellation Studio

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| Python 3 with Pillow and NumPy, and `kit/constellation.py` | Every graphic and word: the violet stage, the sphere with its star mesh and bloom, brackets, label chips, dashed zones, grids, step panels, block lists, tip cards, chapter cards, recap menu, question card, name pill, the face card and the title behind the presenter. Picked because exact text and soft glows are what code does best (top-level `tools.md`, "Code"). The kit scales to any frame size | Free | Required. `pip install pillow numpy` |
| [Poppins](https://fonts.google.com/specimen/Poppins) and [Inter](https://fonts.google.com/specimen/Inter) | Hook titles and headings; labels and body lines | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face amount you pick (Light about 20%, Medium about 35%, Heavy about 55%, All). Hook spots on a green background so the title can sit behind you. Picked because this is a face-led style (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself in a dark room, or run the graphic beats back to back with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, keys the green hook spots, mixes the sound (`kit/mix.py`), encodes | Free | Required. `brew install ffmpeg` on a Mac |
| [rembg](https://github.com/danielgatis/rembg) | Cuts the presenter out for the hook title if the face was not rendered on green | Free | Optional |

## What it costs

HeyGen is the main cost: price it per minute of face. For a 12 minute video that is about 2.5 minutes of face at Light (recommended), 4 at Medium, 6.5 at Heavy and 12 at All; check the current per-minute price with HeyGen before you pick. The voice-over is about 2,000 ElevenLabs characters a minute of video. Every graphic is code, so there are no image credits.

## A better tool we don't have yet

A real-time particle or shader tool (a WebGL shader setup, or After Effects with Trapcode) would give the sphere real depth: star points moving in 3D and a bloom that reacts to them, richer than the kit's 2D drawing. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`.
3. Install the fonts: Poppins (Bold, Medium) and Inter (Regular, Medium, SemiBold, Bold), free from Google Fonts, or put the files in `kit/fonts/`.
4. Run `python3 kit/constellation.py`: it writes one still per move to `/tmp/cs-smoke/`. Compare them with `kit/stills/`.
