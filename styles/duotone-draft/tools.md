# Tools for Duotone Draft

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The 3D scenes and lifelike frames | Blender, run through Python | Required | Free |
| Drawings, words and the change between them | Python with NumPy, OpenCV, OpenEXR, Numba and skia-python | Required | Free |
| Font | Albert Sans (Google Fonts) | Required | Free |
| Music | Public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product's shape | Photos or a 3D file you send | Optional. Without it: made-up objects in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the 3D scenes in Blender and Python, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | Every scene, once as a lifelike picture and once as data for the drawing | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, OpenCV, OpenEXR, Numba, mathutils and skia-python | The drawings, the changes between drawn and real, mist, words | Free | Required. `pip install numpy opencv-python-headless OpenEXR numba mathutils skia-python` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Albert Sans](https://fonts.google.com/specimen/Albert+Sans) font | All the type on screen | Free | Required (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Duotone Draft video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 38 second example cost nothing beyond Claude: no images, no clips, no voice. It took about three hours to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
