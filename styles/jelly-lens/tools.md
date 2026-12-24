# Tools for Jelly Lens

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one paid extra is a voice-over from ElevenLabs, and the style works without it.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Glass, melting card and words | Google Chrome, filmed with Playwright | Required | Free |
| Font | Figtree (Google Fonts) | Included | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product's results | Clips or stills from your own product | Promos only. Without them: made-up pictures in the same style | Free |
| Pictures inside the glass | Blender, run through Python | Optional: only if you have no pictures of your own | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 24 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the lines, sets up the scenes, films and joins the video. The example was made on Opus 5.6 | Paid | Required |
| [Google Chrome](https://www.google.com/chrome/) with [Playwright](https://playwright.dev/python/) | Draws the lens, the card, the melt and the words, and films them one frame at a time (`kit/film.html`, `kit/jl.js`, `kit/cap.py`) | Free | Required. `pip install playwright` |
| [Blender](https://www.blender.org) as a Python module | The example's pictures (`kit/plane.py`, `kit/scenes.py`) | Free | Use your own pictures. Otherwise `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy and OpenCV | Colour, sun rays and falling snow on the Blender pictures (`kit/grade.py`) | Free | Only needed with the Blender pictures. `pip install numpy opencv-python` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Figtree](https://fonts.google.com/specimen/Figtree) | Every word | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Chrome, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Jelly Lens video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 36 second example cost nothing beyond Claude: no images, no clips, no voice. The Blender pictures took over an hour to render on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
