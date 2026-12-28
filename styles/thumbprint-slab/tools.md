# Tools for Thumbprint Slab

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Clay characters, slabs and the real room | Blender | Required | Free |
| Font | Fredoka (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Music | "Sleepy Little Mouse" by Tsorthan Grove (CC0) | Optional | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds the cast, renders and mixes. Use Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) | Models, lights and films the clay | Free | Required. `pip install bpy numpy opencv-python-headless pillow` in a Python 3.13 environment |
| [ElevenLabs](https://elevenlabs.io) | The voice (recommended: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Joins the drawings and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

The font is included in `kit/fonts/`. It is free on [Google Fonts](https://fonts.google.com/specimen/Fredoka).

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Thumbprint Slab video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 30 second example cost nothing beyond Claude. It took about 50 minutes to render on a four-core computer with no graphics card.
