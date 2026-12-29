# Tools for Countdown Duel

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Numbers, clock, screens and captions | HTML canvas filmed in Chrome | Required | Free |
| The room and wooden contestants | Blender | Only if you don't film two people | Free |
| Numbers behind a head | Robust Video Matting | Required | Free |
| The host | Your own camera footage, or HeyGen | Optional | Free to film yourself, HeyGen is paid |
| Fonts | Anton, Montserrat, Inter, JetBrains Mono (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds the room and every move, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the canvas frame by frame | Free | Required. `pip install playwright` |
| [Blender](https://www.blender.org) as a Python module | The room and the two wooden contestants | Free | Film two people. `pip install bpy` |
| [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting) | Cuts the host out, so numbers sit behind the head | Free | Required for that move |
| [HeyGen](https://www.heygen.com) | The host, as your digital twin or a stock avatar | Paid, optional | Film yourself |
| [Anton](https://fonts.google.com/specimen/Anton), [Montserrat](https://fonts.google.com/specimen/Montserrat), [Inter](https://fonts.google.com/specimen/Inter), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | Numbers, clock, captions and screens | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Countdown Duel video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The room, contestants and graphics in our 39 second example cost nothing beyond Claude. The room took about an hour to render on a 4-core machine. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
