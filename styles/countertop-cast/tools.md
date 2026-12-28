# Tools for Countertop Cast

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, only if you want the characters to speak.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code, on Opus 5.6 | Required | Paid (Claude Pro plan, $20 a month) |
| Characters, sets, light and motion (3D) | Blender, run through Python | Required | Free |
| Body shapes | Python with NumPy and scikit-image | Required | Free |
| Character voices | ElevenLabs, or your own recordings | Optional. Without it: subtitles and music | Free plan for personal use, $6 a month for commercial use |
| Fonts | Baloo 2 and Gaegu (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Joining, subtitles and encoding | Pillow and ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the characters and sets, writes the acting, renders and joins. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | Every character, set, light, camera and frame (`kit/cast.py`, `kit/kitchen.py`, `kit/film.py`) | Free | Required. `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with NumPy, scikit-image and Pillow | Body shapes and subtitles | Free | Required. `pip install numpy scikit-image pillow` in the same environment |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Baloo 2](https://fonts.google.com/specimen/Baloo+2), [Gaegu](https://fonts.google.com/specimen/Gaegu) | Subtitles and end name, chalk writing | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for each character, and custom sound effects on request | Paid, optional | Subtitles and music, as in the example, or your own voices. The music is in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3.13 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Countertop Cast video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 28 second example cost nothing beyond Claude: no images, no clips, no voices. It took about two hours to render on four processor cores with no graphics card. Voices add the ElevenLabs cost for the length of the script.
