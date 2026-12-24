# Tools for Pixel Porthole

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one paid extra is a voice-over from ElevenLabs, and the style works without it.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The product and all its shots (3D) | Blender, run through Python | Required | Free |
| Captions, pixel pictures and end card | Python with NumPy and Pillow | Required | Free |
| Fonts | Cutive Mono, Doto, Besley (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product | Photos from several sides, or a 3D file | Promos only. Without it: a made-up product in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the captions, models the product, renders and joins the film. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The product, its light and every shot (`kit/recorder.py`, `kit/shots.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy and Pillow | The pixel pictures, glow, captions and end card | Free | Required. `pip install numpy pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Cutive Mono](https://fonts.google.com/specimen/Cutive+Mono), [Doto](https://fonts.google.com/specimen/Doto), [Besley](https://fonts.google.com/specimen/Besley) | Captions, name, closing line | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Pixel Porthole video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 25 second example cost nothing beyond Claude: no images, no clips, no voice. It took over two hours to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
