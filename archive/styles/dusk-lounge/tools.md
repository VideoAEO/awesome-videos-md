# Tools for Dusk Lounge

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Every graphic beat, ready in `kit/dusk.html` and rendered frame by frame by `kit/dusk.py`: gradients, frosted cards with a real `backdrop-filter` blur, teal icons, letter tiles, prompt boxes, networks, the 3D chapter stack and every caption. Picked because type and glass UI are exact in code | Free | Required |
| [Blender](https://www.blender.org) | Optional: the 3D chapter stack as real thick glass with refraction (a model-based 3D object, Blender's job in the top-level `tools.md`) | Free (render time) | The `stack` beat in `kit/` (CSS 3D), which is the default |
| [OpenArt](https://openart.ai) (or a similar image tool) | The rare soft, glossy 3D illustrations (a robot, a glowing head, gears), at most one per chapter | Paid, optional | Teal icon tiles from `kit/` |
| [Pexels](https://www.pexels.com/videos/) or [Pixabay](https://pixabay.com/videos/) | Stock clips of people at work, cities, nature, archive film | Free | Skip them and use more graphic beats |
| [Manrope](https://fonts.google.com/specimen/Manrope) | Every word. Shipped in `kit/fonts/` (SIL Open Font License) | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself in a warm room with a violet lamp behind, or choose a graphics-led style. Never a still photo as the face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, lays the alpha overlays over the face and stock clips, decodes sounds for `kit/mix.py`, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost: it is the face minutes you pick in stage 1 (Light about 20%, Medium about 35%, Heavy about 55%) times HeyGen's current price per minute. A 10 minute video at Medium is about 3.5 face minutes. Everything else is free or small: the graphics are code, the stock clips are free, OpenArt is a few illustrations, and the voice-over is about 1,500 to 1,600 words for 10 minutes.

## A better tool we don't have yet

A real camera rig or a HeyGen option for two angles in one render would make the two-angle edit truer than cropping. Not available yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install playwright numpy`, then `playwright install chromium` (or pass `--chrome` with the path to an installed Chrome).
3. The font is already in `kit/fonts/`. Test the kit with `python3 kit/dusk.py demo out/`: it writes one still per beat.
