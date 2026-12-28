# Tools for Bargain Aisle

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Character, scenes and words | HTML canvas filmed in Chrome | Required | Free |
| Real-looking objects | Blender | Optional | Free |
| Fonts | Archivo and Outfit (Google Fonts), included | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice-over | ElevenLabs, or your own voice | Optional | Free to record yourself, ElevenLabs is paid |
| Music | Any public-domain (CC0) track | Optional | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the story, draws every scene in code, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the drawings frame by frame | Free | Required. `pip install playwright` |
| Blender | Real-looking objects | Free | Optional. Use cut-out photos of your own product, or draw them flat |
| [Archivo](https://fonts.google.com/specimen/Archivo) and [Outfit](https://fonts.google.com/specimen/Outfit) | The words on screen | Free | Required. Included in `kit/`, with the licence |
| [ElevenLabs](https://elevenlabs.io) | A narrator | Paid, optional | Your own recorded voice, or no voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Bargain Aisle video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 36 second example cost nothing beyond Claude, and all its scenes render in under a minute on four processor cores.
