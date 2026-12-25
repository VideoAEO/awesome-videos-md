# Tools for Pumpkin Pileup

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Character, papers and scenes | HTML canvas filmed in Chrome | Required | Free |
| Font | Schibsted Grotesk (Google Fonts) | Required | Free |
| Music | Included in `sounds/` | Optional | Free |
| Voice-over | Your own voice, or ElevenLabs | Optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, draws, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the pages frame by frame | Free | Required. `pip install playwright` |
| [ElevenLabs](https://elevenlabs.io) | A narrator (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice, or music only |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

The font is included in `kit/fonts/`. It is free on [Google Fonts](https://fonts.google.com/specimen/Schibsted+Grotesk).

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Pumpkin Pileup video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 37 second example cost nothing beyond Claude. An AI voice adds the ElevenLabs cost for the script's length.
