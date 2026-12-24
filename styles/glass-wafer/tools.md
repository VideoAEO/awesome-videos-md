# Tools for Glass Wafer

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The chip and the product (3D) | Blender, run through Python | Required | Free |
| Light, growing edges and words | Python with NumPy, SciPy and OpenCV | Required | Free |
| Font | Barlow (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product | Photos, drawings or a 3D model you send | Promos only | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the 3D scenes in Blender and Python, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The chip, the clear body and the finished product (`kit/lib.py`, `kit/scenes.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, SciPy, OpenCV and Pillow | The chip surface, all the light, the frost edges, the words | Free | Required. `pip install numpy scipy opencv-python-headless pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Barlow](https://fonts.google.com/specimen/Barlow) font | All the type | Free | Required (Open Font License). Download it from Google Fonts into `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and sound effects if you ask for them | Paid, optional | Music only, as in the example, or your own voice. Music is in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Glass Wafer video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 35 second example cost nothing beyond Claude: no images, no clips, no voice. It took about two hours to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
