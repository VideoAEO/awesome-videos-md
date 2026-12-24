# Tools for Cloud Dive

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

One paid extra is optional: ElevenLabs, only if you want a voice. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product, water and cells (3D) | Blender, run through Python | Required | Free |
| Sky, clouds and joining the shots | Python with NumPy, Numba and Pillow | Required | Free |
| Font | Sora (Google Fonts) | Required | Free |
| Music and the splash | Public-domain (CC0) recordings | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product in 3D | A 3D file (GLB, OBJ or FBX) | Optional. Without it: Claude models it from 4 to 6 photos | Free |
| Voice-over | ElevenLabs | Optional. Without it: music only, as in the example, or your own voice | Paid |

Required: the style can't be made without it. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Models the product, builds the shots, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The product, its light, the water, the see-through cells (`kit/product.py`, `kit/film_shots.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, Numba and Pillow | The 3D clouds, the sky printed on the product, backgrounds, the name, joining the shots | Free | Required. `pip install numpy numba pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Sora](https://fonts.google.com/specimen/Sora) font | All the type | Free | Required (Open Font License). In `kit/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Cloud Dive video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 22 second example cost nothing beyond Claude: no images, no clips, no voice. Allow about three hours to render it on four processor cores with no graphics card.
