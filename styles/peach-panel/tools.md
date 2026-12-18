# Tools for Peach Panel

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Boards, line-drawing fills, peach panels, tables, pills, bullets and section cards. Picked because words and tables are exact in code | Free | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Clean black outline drawings and product-style photos for cut-outs. Picked as the highest-quality route to both | Paid, optional | SVG line icons (Lucide, Tabler) |
| [rembg](https://github.com/danielgatis/rembg) | Cuts photo objects off their background | Free | Only needed with an image tool |
| [Poppins](https://fonts.google.com/specimen/Poppins) | Every word | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself against a plain wall, or run the graphics full screen with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost and this style uses a lot of face (about 30 percent or more). A few OpenArt images for line drawings and cut-outs. A 12 minute video needs about 1,900 words of voice-over.

## A better tool we don't have yet

A vector animation tool (such as Rive or Lottie from After Effects) would make the line drawings draw on more smoothly than frame-by-frame code. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`, and for the HTML graphics `npm i playwright` then `npx playwright install chromium`.
3. Install the fonts: Poppins (free, Google Fonts).
