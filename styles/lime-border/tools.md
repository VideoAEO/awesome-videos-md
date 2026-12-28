# Tools for Lime Border

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The presenter | Your own camera footage, or HeyGen | Optional | Free to film yourself, HeyGen is paid |
| The place, close-ups and view from above | Your own phone footage, or Blender | One of the two is required | Free |
| Captions, labels, map and pages | HTML canvas filmed in Chrome | Required | Free |
| Fonts | Inter, Playfair Display and Source Serif 4 (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, draws every picture in code, renders and mixes | Paid | Required |
| [HeyGen](https://www.heygen.com) | The presenter, as your digital twin or a stock avatar | Paid, optional | Film yourself, or leave the face out |
| [Blender](https://www.blender.org) as a Python module | The street, the town and the close-ups in our example | Free | Your own phone footage. `pip install bpy` |
| Google Chrome and Python with Playwright | Films the graphics frame by frame | Free | Required. `pip install playwright` |
| [Inter](https://fonts.google.com/specimen/Inter), [Playfair Display](https://fonts.google.com/specimen/Playfair+Display), [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) | Captions and labels, then the newspaper page | Free | Required (Open Font License). Included in `kit/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Lime Border video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The street, the objects and the graphics in our 32 second example cost nothing beyond Claude. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
