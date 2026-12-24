# Tools for Silver Macro

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

One optional paid extra: ElevenLabs, for a voice-over. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product, light and beads (3D) | Blender, run through Python | Required | Free |
| Type, ring scan and lines of light | Google Chrome with Playwright | Required | Free |
| Fonts | Outfit and JetBrains Mono (Google Fonts) | Required | Free |
| Music | Public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice-over, if you want one | ElevenLabs | Optional | Free plan to try, paid for commercial use |
| Your product | A 3D file or clear photos | Promos only. Without it: a made-up product in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the shot list, builds the product in Blender, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The product, its parts, the beads and all the light (`kit/dial.py`, `kit/shots.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Google Chrome with [Playwright](https://playwright.dev/python/) | Draws the type, hairlines, ring scan, outline word and lines of light over the 3D frames (`kit/film.html`, `kit/film.py`) | Free | Required. `pip install playwright` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Outfit](https://fonts.google.com/specimen/Outfit) and [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) fonts | All the type, on screen and on the product | Free | Required (Open Font License). The files are in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Google Chrome, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Silver Macro video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 25 second example cost nothing beyond Claude: no images, no clips, no voice. It took about two hours to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
