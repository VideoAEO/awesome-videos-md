# Tools for Rim Atlas

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

One optional paid tool, only if you want a voice: ElevenLabs. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The 3D worlds | Blender, run through Python | Required | Free |
| Flat worlds, the word and the cuts | Python with NumPy, SciPy, OpenCV and Pillow | Required | Free |
| Font | Source Serif 4 (Google Fonts) | Required | Free |
| Music | One public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Close-ups of your own product | Photos you send | Optional. Without them: made-up worlds only | Free |
| Voice-over | ElevenLabs | Optional. Without it: music only | Paid (from $6 a month for commercial use) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the line, builds the worlds in Blender and Python, cuts and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | Thirteen of the worlds (`kit/plates3d.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, SciPy, OpenCV and Pillow | The planet, the flat worlds, the word and the cut | Free | Required. `pip install numpy scipy opencv-python-headless pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) font | All the type | Free | Required (Open Font License). Download it from Google Fonts |
| [ElevenLabs](https://elevenlabs.io) | A short voice line, if you want one | Paid, optional | Music only, as in the example |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make a Rim Atlas video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 21 second example cost nothing beyond Claude: no images, no clips, no voice. The thirteen 3D worlds took about two minutes each to render on four processor cores with no graphics card.
