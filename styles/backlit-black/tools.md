# Tools for Backlit Black

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The phone in 3D | Blender (bpy, run from Python) | Required | Free |
| Words, light, ring and screens | Python with skia-python, OpenCV and NumPy | Required | Free |
| Fonts | Anton and Inter (Google Fonts) | Included | Free |
| Joining scenes | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the words, builds and renders | Paid | Required |
| [Blender](https://www.blender.org) as the [`bpy`](https://pypi.org/project/bpy/) Python package | Models and renders the phone's body, once. Uses the Cycles renderer on the processor, so no graphics card is needed | Free | Required. `pip install bpy` (it needs the Python version listed on its page). On a bare Linux server also `apt install libegl1 libgl1`. |
| Python 3 with skia-python, OpenCV, NumPy | Every word, the light, the ring, the wall and the phone's screens | Free | Required. `pip install skia-python opencv-python-headless numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the scenes and joins them | Free | Required. `brew install ffmpeg` on a Mac |
| [Anton](https://fonts.google.com/specimen/Anton) and [Inter](https://fonts.google.com/specimen/Inter) fonts | All the type | Free | Included in `kit/fonts/` (Open Font License) |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make a Backlit Black video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 26 second example cost nothing beyond Claude: no images, no clips, no sound.
