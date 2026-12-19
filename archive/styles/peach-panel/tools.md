# Tools for Peach Panel

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Every board, panel, table, chart, list, tick, chip, bar and section card, drawn by `kit/peach.html` and rendered by `kit/render.py`. Picked because words and figures are exact in code | Free | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Cut-out objects beside the face, and the empty-room plate for the light and no-face plans. Line drawings stay as SVG outlines in code (cleaner than generated line art) | Paid, optional | A flat SVG shape; a dark warm gradient for the plate |
| [rembg](https://github.com/danielgatis/rembg) | Cuts photo objects off their background | Free | Only needed with an image tool |
| [Poppins](https://fonts.google.com/specimen/Poppins) | Every word | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p), rendered only for the face spots of the face plan you pick (light, medium, heavy). The same render fills the face card. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself in a warm, dim room, or pick the no-face plan |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost. Face minutes are the face plan's share times the length: for a 10 minute video, light about 1.5, medium about 4, heavy (like the source) 10. Check HeyGen's current per-minute price for Avatar 6 at 1080p before quoting. Optional OpenArt images (cut-outs, a room plate) cost about 10 to 45 credits each. A 12 minute video needs about 1,900 to 2,000 words of voice-over.

## A better tool we don't have yet

A vector animation tool (such as Rive or Lottie from After Effects) could add hand-made easing to the line drawings; the kit's stroke draw-on is already smooth, so this is a nice-to-have. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install playwright pillow numpy`, then `npx playwright install chromium`.
3. Fonts: Poppins ships in `kit/fonts/` (SIL Open Font License); nothing to install.
