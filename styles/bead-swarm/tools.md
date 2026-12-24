# Tools for Bead Swarm

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

ElevenLabs is optional and paid, for a voice-over. The video works with music only.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Real scenes and pictures (3D) | Blender, run through Python | Required | Free |
| Beads, words and the wall | Chrome | Required | Free |
| Pencil drawings | Python with OpenCV | Required | Free |
| Font | Hanken Grotesk (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Voice-over, if you want one | ElevenLabs | Optional. Without it: music only, or your own voice | Paid |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the 3D scenes, films and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The workshop, the close-ups, the shelf of lamps and all the finished pictures (`kit/blender/`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Google Chrome and Playwright for Python | Draws the beads, the words, the drawing card and the wall, and films them frame by frame | Free | Required. `pip install playwright`, plus normal Google Chrome. No graphics card needed |
| Python 3 with OpenCV, NumPy and Pillow | Turns 3D shapes into pencil drawings and switches the lamps on | Free | Required. `pip install opencv-python-headless numpy pillow` in the same environment as Blender |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk) font | All the type. Caveat is used for the handwriting on the drawing | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Chrome, ffmpeg, Python 3.13 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Bead Swarm video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our example cost nothing beyond Claude: no image credits, no clips, no voice. It took about an hour to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
