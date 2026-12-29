# Tools for Varnish Flock

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Painting and engravings | Open access museum pictures (National Gallery of Art) | Required | Free |
| Layers, words, paper, birds and moves | Python with OpenCV, NumPy, SciPy and Pillow | Required | Free |
| Fonts | Sometype Mono, Hanken Grotesk and Source Serif 4 (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | A voice is needed, ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, cuts the painting, builds every scene, renders and mixes | Paid | Required |
| [National Gallery of Art](https://www.nga.gov) | The painting and the old engravings, free for any use when marked open access | Free | Any museum with open access (CC0) pictures |
| [OpenCV](https://opencv.org) for Python, NumPy, SciPy, Pillow | Draws every frame | Free | Required. `pip install opencv-python-headless numpy scipy pillow` |
| [Sometype Mono](https://fonts.google.com/specimen/Sometype+Mono), [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk), [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) | Word pictures, labels and questions, answers | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | The voice (recommended: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Varnish Flock video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The picture in our 59 second example cost nothing beyond Claude, and took about five minutes to render on four processor cores. An AI voice adds the ElevenLabs cost for the script's length.
