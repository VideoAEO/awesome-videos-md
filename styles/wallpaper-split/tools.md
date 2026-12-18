# Tools for Wallpaper Split

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| Code: `kit/wallsplit.py` (Pillow and NumPy), or HTML, CSS and SVG in headless Chrome ([Playwright](https://playwright.dev)) | The wallpaper, white card, slides, icons, tables, lines, sketches, the layout moves and every word. Picked because words and simple line graphics are exact and steady in code | Free | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Only if you want a glossier, more painterly wallpaper than the code one (one image per video) | Paid, optional | `wallpaper()` in the kit, which already matches the reference colours |
| Your screen recordings | The hands-on parts | Free | Generic screens in code for an explainer |
| [Inter](https://fonts.google.com/specimen/Inter) | Every word | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, only for the face minutes of the face amount you pick (Light, Medium, Heavy or Full; see `VIDEO.md`). Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself against a plain wall, or run the graphics full screen with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost, and you control it with the face amount: for a 15 minute video about 1.5 face minutes at Light, 3 at Medium (recommended), 4.5 at Heavy and 15 at Full (the source's look). Check HeyGen's current per-minute price before rendering. Everything else is free apart from the voice-over: a 15 minute video needs about 2,500 words with ElevenLabs.

## A better tool we don't have yet

A screen recorder with auto-zoom (such as Screen Studio) would make the full-screen parts smoother. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg` and `pip install pillow numpy` (enough for the kit); for HTML graphics instead, `npm i playwright` then `npx playwright install chromium`.
3. Install the fonts: Inter (free, Google Fonts).
