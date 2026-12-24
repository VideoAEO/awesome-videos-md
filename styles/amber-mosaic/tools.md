# Tools for Amber Mosaic

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Blocks, smears, icons and words | Python with Skia and OpenCV | Required | Free |
| The film shots | Blender, run through Python | Optional. Without it: your own video clips | Free |
| Fonts | Arimo and JetBrains Mono (Google Fonts) | Required | Free |
| Joining scenes | ffmpeg | Required | Free |

Required: the style can't be made without it. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the shots in Blender, draws the blocks and joins the scenes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The five film shots (`kit/mill.py`) | Free | Your own clips. `pip install bpy numpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| Python 3 with skia-python, OpenCV and NumPy | The pattern, window, patch, smear, tags, icons, wires and words (`kit/mosaic.py`) | Free | Required. `pip install skia-python opencv-python-headless numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the scenes and joins them | Free | Required. `brew install ffmpeg` on a Mac |
| [Arimo](https://fonts.google.com/specimen/Arimo) and [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) fonts | All the type | Free | Required (Open Font License). Both are in `kit/fonts/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make an Amber Mosaic video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 38 second example cost nothing beyond Claude: no images, no clips, no sound. The five film shots took about an hour to render on four processor cores with no graphics card. Everything else takes a few minutes.
