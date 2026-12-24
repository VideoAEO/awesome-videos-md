# Tools for Petal Scope

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Specimen pictures and the pollen title (3D) | Blender, run through Python | Required | Free |
| Mirrors, words and the lens | Chrome | Required | Free |
| Font | Source Serif 4 (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your own close-up photos | Any sharp macro or microscope photos you have the rights to | Optional. Without them: the eight pictures in the kit | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, models the specimens in Blender, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The eight specimens (`kit/specimens/spec.py`) and the pollen title (`kit/specimens/title.py`) | Free | Required for the title and new specimens. `pip install bpy numpy scipy opencv-python` in its own virtual environment (we used Blender 5.3.1 with Python 3.13) |
| Google Chrome and Playwright for Python | The kaleidoscope (WebGL), the words and the lens, filmed frame by frame | Free | Required. `pip install playwright`, plus normal Google Chrome. No graphics card needed |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Chrome, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Petal Scope video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our example cost nothing beyond Claude: no image credits, no clips, no voice. Our 21 second example took about 45 minutes of Blender rendering and 5 minutes of filming on four processor cores with no graphics card. New specimens take 2 to 5 minutes each.
