# Tools for Frost Contender

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Characters, pages and chart | HTML canvas filmed in Chrome | Required | Free |
| Scenes in the lower half | Blender, or your own phone clips | One of the two | Free |
| The speaker | Your own camera footage, or HeyGen | Optional. Without a speaker, the characters carry it | Free to film yourself, HeyGen is paid |
| Fonts | Libre Caslon Condensed and Fira Sans (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads your scores, writes the script, draws the cast, renders and mixes | Paid | Required |
| Google Chrome and Python with Playwright | Films the canvas frame by frame | Free | Required. `pip install playwright` |
| [HeyGen](https://www.heygen.com) | The speaker, as your digital twin or a stock avatar | Paid, optional | Film yourself, or leave the speaker out |
| [Blender](https://www.blender.org) as a Python module | Makes the lower-half scenes | Free | Your own phone clips. `pip install bpy pillow` (Python 3.13) |
| [Libre Caslon Condensed](https://fonts.google.com/specimen/Libre+Caslon+Condensed) and [Fira Sans](https://fonts.google.com/specimen/Fira+Sans) | The statements, and the names, scores and labels | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Frost Contender video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The characters, pages and scenes in our 43 second example cost nothing beyond Claude. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
