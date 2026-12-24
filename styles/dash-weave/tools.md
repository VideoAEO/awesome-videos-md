# Tools for Dash Weave

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The small objects and the two big ones (3D) | Blender, run through Python | Required | Free |
| Paper, words, woven field, orb and glass | A web page filmed in headless Chrome with Playwright | Required | Free |
| Font | Inter Tight (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product screens | Screenshots you send, redrawn as glass panels | Optional. Without it: made-up panels in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the objects and the web page, films and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The small objects (`kit/obj.py`) and the two big ones, frame by frame (`kit/hero.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| [Google Chrome](https://www.google.com/chrome/) with [Playwright](https://playwright.dev/python/) | Draws and films every scene in `kit/film.html` | Free | Required. `pip install playwright` |
| Python 3 with Pillow | Runs the kit and draws the printed receipt | Free | Required. `pip install pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter Tight](https://fonts.google.com/specimen/Inter+Tight) font | All the type | Free | Required (Open Font License). Included in `kit/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Dash Weave video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 34 second example cost nothing beyond Claude: no images, no clips, no voice. On four processor cores with no graphics card, the 18 small objects took about a minute to render, the two big ones about 20 minutes together, and filming and joining the film a few minutes more. A voice-over adds the ElevenLabs cost for the script's length.
