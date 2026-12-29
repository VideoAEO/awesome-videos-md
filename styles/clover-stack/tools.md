# Tools for Clover Stack

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Chart, blocks, words and moves | HTML canvas filmed in Chrome | Required | Free |
| New engraved objects | Python with NumPy, SciPy and Pillow | Optional. Eight objects are included | Free |
| Font | Montserrat (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | A voice is needed, ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Checks your numbers, writes the script, builds the chart, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the canvas frame by frame | Free | Required. `pip install playwright` |
| Python with NumPy, SciPy and Pillow | Draws new objects in the engraved look | Free | Use the objects in `kit/art/` |
| [Montserrat](https://fonts.google.com/specimen/Montserrat) | Every word on screen | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | The voice (recommended: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Clover Stack video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The picture in our 57 second example cost nothing beyond Claude. An AI voice adds the ElevenLabs cost for the script's length.
