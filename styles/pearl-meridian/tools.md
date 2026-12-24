# Tools for Pearl Meridian

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. A voice-over is optional (ElevenLabs, from $6 a month for commercial use).

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Gradients, dots, cards, chat and type | HTML, CSS and WebGL in Chrome | Required | Free |
| The night landscape and the photos | Blender, run through Python | Required. Your own photos can replace the small ones | Free |
| Fonts | Host Grotesk, Instrument Serif and Spline Sans Mono (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product screens | Screenshots you send, redrawn as clean cards | Promos only. Without it: made-up cards in the same style | Free |
| Voice-over | ElevenLabs | Optional. Without it: music only, as in the example | Free or paid (10k free credits for personal use, $6 a month for commercial use) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the scenes, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| Google Chrome with [Playwright](https://playwright.dev/python/) | Draws every frame: gradients (WebGL), cards, chat and type (`kit/moves/`, `kit/cap.py`) | Free | Required. `pip install playwright` |
| [Blender](https://www.blender.org) as a Python module | The salt works at 13 moments of one night, the salt heaps, the windmill, the pans from above, the salt crystals (`kit/blender/`) | Free | Your own photos, and a timelapse from a still camera for the night. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Host Grotesk](https://fonts.google.com/specimen/Host+Grotesk), [Instrument Serif](https://fonts.google.com/specimen/Instrument+Serif), [Spline Sans Mono](https://fonts.google.com/specimen/Spline+Sans+Mono) | All the type | Free | Required (Open Font License). Copies are in `kit/moves/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Google Chrome, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Pearl Meridian video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 36 second example cost nothing beyond Claude: no image model, no video model, no voice. It took about half an hour to render on four processor cores with no graphics card, most of it the Blender landscape. A voice-over adds the ElevenLabs cost for the script's length.
