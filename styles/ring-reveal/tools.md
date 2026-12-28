# Tools for Ring Reveal

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole job | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Cutting the speaker out | Robust Video Matting | Required | Free |
| Drawing every frame | Headless Chrome with Playwright | Required | Free |
| Joining the frames | ffmpeg | Required | Free |
| Fonts | Bricolage Grotesque and Hanken Grotesk (Google Fonts), or your own | Required | Free |
| The speaker | A clip you film, or one of your own avatar | Required | Free if you film it |

Required: the style can't be made without it. Claude price checked 23 Dec 2026.
<!-- glance:end -->

How each tool was chosen is in [`tools.md`](../../tools.md) at the top of the repo.

## Set up

1. Install [Claude Code](https://claude.com/claude-code), [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg` on a Mac) and Python 3.
2. `pip install playwright numpy pillow onnxruntime && playwright install chromium`
3. `kit/prep.py` downloads the [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting) model (about 100 MB) the first time it runs. It has its own licence (GPL-3.0) and is not part of this repo.
4. Paste the one-line prompt: `Make a Ring Reveal speaker intro and outro with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Nothing beyond Claude. Cutting the speaker out takes the longest: about half a second for each frame on an ordinary computer, so roughly seven minutes for 30 seconds of footage. Filming both clips then takes a few minutes.
