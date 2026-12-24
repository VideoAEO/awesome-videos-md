# Tools for Trinket Sky

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one optional paid tool is ElevenLabs, only if you want a voice-over. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Makes the 3D objects and the helper | Blender, driven by Python | Required | Free |
| Draws every frame | A web page filmed in Chrome (Playwright) | Required | Free |
| Fonts | Wix Madefor Display and Wix Madefor Text | Included | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Models the objects, writes the scenes, draws and joins them. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python package | Models and renders the objects (`kit/obj.py`) | Free | Required. `pip install bpy` in its own Python 3.13 environment |
| Chrome and [Playwright](https://playwright.dev/python/) | Films the web page frame by frame (`kit/cap.py`) | Free | Required. `pip install playwright pillow`, plus Google Chrome |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music (`kit/finish.sh`) | Free | Required. `brew install ffmpeg` on a Mac |
| Wix Madefor Display and Text | All the type, in `kit/fonts/` | Free | Included (SIL Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Google Chrome, Python 3.13 and the packages above.
2. Paste the one-line prompt: `Make a Trinket Sky video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 37 second example cost nothing beyond Claude: no images, no clips, no voice. The objects took about 15 minutes to render on four processor cores with no graphics card, and drawing the film took about a minute.
