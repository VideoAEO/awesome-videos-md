# Tools for Swirl Portal

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The scenes, looks and materials (3D) | Blender, run through Python | Required | Free |
| Tiles, words, drum and name | A web page filmed in Chrome | Required | Free |
| Glass window and ink drawing | Python with NumPy, SciPy, OpenCV and Pillow | Required | Free |
| Font | Figtree (Google Fonts) | Required | Free |
| Music | Public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Pictures in the tiles | Your own photos or screenshots | Optional. Without them: stills from the 3D scenes | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the 3D scenes, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | Every scene, look and material (`kit/house.py`, `plane.py`, `chair.py`, `match.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Chrome with [Playwright](https://playwright.dev/python/) | Films the page with the tiles, words, drum and name (`kit/film.html`, `kit/shoot.py`) | Free | Required. `pip install playwright` |
| Python 3 with NumPy, SciPy, OpenCV, OpenEXR and Pillow | The glass window and the ink drawing | Free | Required. `pip install numpy scipy opencv-python-headless OpenEXR pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Figtree](https://fonts.google.com/specimen/Figtree) font | All the type on screen | Free | Required (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Chrome, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Swirl Portal video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 30 second example cost nothing beyond Claude: no images, no clips, no voice. The 3D frames took about four hours to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
