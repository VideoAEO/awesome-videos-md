# Tools for Charcoal Fold

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Textures, blocks, letters and app cards | Python with NumPy, OpenCV and Pillow | Required | Free |
| Fonts | Newsreader and Hanken Grotesk (Google Fonts) | Included | Free |
| Music | Public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product's screens | Screenshots you send | Promos only | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, draws the scenes in Python, renders and mixes. The example was made on Claude Opus 5.6 | Paid | Required |
| Python 3 with NumPy, OpenCV and Pillow | Every texture, block, letter and app card | Free | Required. `pip install numpy opencv-python-headless pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and adds the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Newsreader](https://fonts.google.com/specimen/Newsreader) and [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk) | All the type on screen | Free | Required (Open Font License), in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Charcoal Fold video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 35 second example cost nothing beyond Claude: no images, no clips, no voice. It renders in about a minute on four processor cores with no graphics card. A voice-over adds the ElevenLabs cost for the script's length.
