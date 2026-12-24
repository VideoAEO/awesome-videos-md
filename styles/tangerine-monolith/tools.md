# Tools for Tangerine Monolith

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one paid extra is a voice-over from ElevenLabs, and the style works without it.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The hall, the number and the animal (3D) | Blender, run through Python | Required | Free |
| Dust, words and the final join | Python with NumPy, SciPy and Pillow | Required | Free |
| Font | Hanken Grotesk (Google Fonts) | Required | Free |
| Music and sounds | Public-domain (CC0) recordings | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Builds the scene, times the joke, renders and joins the film. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The hall, the number, the penguin, the pictures and every shot | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, SciPy and Pillow | Textures, feathers, dust, words | Free | Required. `pip install numpy scipy pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk) | Every word | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music and sounds only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Tangerine Monolith video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 21 second example cost nothing beyond Claude: no images, no clips, no voice. It took about 90 minutes to render at 1280x720 on four processor cores with no graphics card.
