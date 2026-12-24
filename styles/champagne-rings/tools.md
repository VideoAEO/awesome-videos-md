# Tools for Champagne Rings

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product, light and camera (3D) | Blender, run through Python | Required | Free |
| The flash, the words and the final join | Python with NumPy and Pillow | Required | Free |
| Font | Manrope (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product in 3D | A 3D file or clear photos | Promos only. Without a file: a simpler model built from photos | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Models the product, writes the light and camera, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | Every shot (`kit/model.py`, `kit/stage.py`, `kit/shots.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy and Pillow | The flash, the words, the grain and the join (`kit/finish.py`) | Free | Required. `pip install numpy pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Manrope](https://fonts.google.com/specimen/Manrope) font | All the type | Free | Required (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make a Champagne Rings video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 22 second example cost nothing beyond Claude: no images, no clips, no voice. It took about an hour and a half to render on four processor cores with no graphics card.
