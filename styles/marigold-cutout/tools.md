# Tools for Marigold Cutout

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tool: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Characters, paper, labels and motion | HTML canvas filmed in Chrome | Required | Free |
| Black-and-white props | Blender | Required for new props | Free |
| Font | Tomorrow (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice-over | ElevenLabs, or your own voice | Optional | Free to record yourself, ElevenLabs is paid |
| Music | The included CC0 track | Optional | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the story, draws every line in code, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the drawings frame by frame | Free | Required. `pip install playwright` |
| [Blender](https://www.blender.org) | The black-and-white props. `pip install bpy` works too | Free | Use the nine in `kit/tex/`, or cut-out photos you have the right to use |
| [Tomorrow](https://fonts.google.com/specimen/Tomorrow) | All words on screen | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A narrator (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice, or music only |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Marigold Cutout video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 33 second example cost nothing beyond Claude, and all eight scenes render in under a minute.
