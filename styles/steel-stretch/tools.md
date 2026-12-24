# Tools for Steel Stretch

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product in metal (3D) | Blender, run through Python | Required | Free |
| Words, light, drawing and tunnel | Python with Skia | Required | Free |
| Fonts | Roboto Flex and Roboto Mono (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) drum track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product | Photos or a 3D file you send | Optional. Without it: a made-up product | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the product in Blender, draws the words and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The product: a full turn, the close-up flight and the top-to-front move (`kit/grinder.py`) | Free | Required. `pip install bpy numpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with skia-python, fontTools and NumPy | The stretching words, the steel light, the lit drawing, the tunnel, the dial (`kit/steel.py`) | Free | Required. `pip install skia-python fonttools brotli numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Roboto Flex](https://fonts.google.com/specimen/Roboto+Flex) and [Roboto Mono](https://fonts.google.com/specimen/Roboto+Mono) fonts | All the type | Free | Required (Open Font License for Roboto Flex and Roboto Mono). Both are in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over or sound effects, if you want them (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Steel Stretch video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 26 second example cost nothing beyond Claude: no images, no clips, no voice. The product took about an hour and a half to render on four processor cores with no graphics card. The words take about two minutes. A voice-over adds the ElevenLabs cost for the script's length.
