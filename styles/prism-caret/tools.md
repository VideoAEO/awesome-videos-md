# Tools for Prism Caret

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Every scene, drawn in code | A web page filmed in Google Chrome | Required | Free |
| Solid 3D letters | three.js and opentype.js | Included | Free |
| Pictures for the race | Python, or your own photos | Required | Free |
| Font | Figtree (Google Fonts) | Included | Free |
| Your product screens | Your own screenshots | Promos only. Without them: simple made-up screens | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the scenes, renders and mixes. The example was made on Claude Opus 5.6 | Paid | Required |
| Google Chrome with [Playwright](https://playwright.dev/python/) | Films each scene page frame by frame (`kit/cap.py`) | Free | Required. `pip install playwright` |
| [three.js](https://threejs.org) and [opentype.js](https://opentype.js.org) | The solid letters (`kit/dial.html`) | Free (MIT) | Included in `kit/lib/` |
| Python 3 with NumPy, SciPy and Pillow | Motion blur, and the painted skies (`kit/skies.py`) | Free | Required. `pip install numpy scipy pillow` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Figtree](https://fonts.google.com/specimen/Figtree) font | All the type | Free | Included (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Google Chrome, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make a Prism Caret video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 31 second example cost nothing beyond Claude: no images, no clips, no voice.
