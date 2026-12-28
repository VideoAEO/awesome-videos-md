# Tools for Plush Leap

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one optional paid tool is ElevenLabs, for a character voice. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The character, phones, plants and room (3D) | Blender, run through Python | Required | Free |
| App screens, sky and title | A web page drawn in headless Chrome with Playwright | Required | Free |
| Font | Nunito (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product screens | Screenshots you send, redrawn with fewer, bigger parts | Optional. Without it: made-up screens in the same style | Free |
| Character voice | ElevenLabs | Optional. Without it: record it yourself, or music only | Paid, with a free tier |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the character and the scenes, renders and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The character and every 3D scene (`kit/plush.py`, `kit/scenes.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| [Google Chrome](https://www.google.com/chrome/) with [Playwright](https://playwright.dev/python/) | Draws the phone screens, the sky and the title in `kit/screens.html` | Free | Required. `pip install playwright` |
| Python 3 with NumPy and Pillow | Poses the character, puts the layers together | Free | Required. `pip install numpy pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Nunito](https://fonts.google.com/specimen/Nunito) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | The character's voice, if you want one, with word timings for the mouth | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Plush Leap video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 27 second example cost nothing beyond Claude: no images, no clips, no voice. On four processor cores with no graphics card, it took about two hours to render at 1280x720, 6 to 12 seconds a frame. A graphics card makes it much faster. A voice adds the ElevenLabs cost for the script's length.
