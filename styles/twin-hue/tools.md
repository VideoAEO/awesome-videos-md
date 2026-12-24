# Tools for Twin Hue

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product, light and camera (3D) | Blender, run through Python | Required | Free |
| End card words and finishing | Python with NumPy and Pillow | Required | Free |
| Font | Manrope (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product in 3D | A 3D file you send, or clear photos from every side | Promos only. Without it: a made-up product in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, models, lights and films the product in Blender, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The product, the lights and every camera move (`kit/product.py`, `kit/rig.py`, `kit/scenes.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy and Pillow | End card words, the lamp glow, light grain, stills | Free | Required. `pip install numpy pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Manrope](https://fonts.google.com/specimen/Manrope) font | The words in the metal and on the end card | Free | Required (Open Font License). `kit/README.md` shows how to make the two weights the code uses |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Twin Hue video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 23 second example cost nothing beyond Claude: no images, no clips, no voice. It took a bit over two hours to render at 1280x720 on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
