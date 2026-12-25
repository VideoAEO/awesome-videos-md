# Tools for Paper Trail

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The presenter | Your own camera footage, or HeyGen | A presenter is required, HeyGen is optional | Free to film yourself, HeyGen is paid |
| Papers, pencil lines and camera | HTML canvas filmed in Chrome | Required | Free |
| Highlighter, magnifier, objects and photos | Blender | Required for new objects | Free |
| Real old papers and photos | Public-domain archives | Optional | Free |
| Fonts | Tinos, Old Standard, Libre Franklin, Courier Prime, Inter, Figtree (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, sets the papers, renders and mixes | Paid | Required |
| [HeyGen](https://www.heygen.com) | The presenter, as your digital twin or a stock avatar | Paid, optional | Film yourself |
| Google Chrome and Python with Playwright, Pillow and NumPy | Films the pages frame by frame and ages the paper | Free | Required. `pip install playwright pillow numpy` |
| [Blender](https://www.blender.org) | The highlighter, magnifier, pencils and any object you can't photograph | Free | Use the ones in `kit/art/`, or photos on a plain background. `pip install bpy` works too |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

The fonts are included in `kit/fonts/`. All are free on [Google Fonts](https://fonts.google.com).

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Paper Trail video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The papers and tools in our 30 second example cost nothing beyond Claude. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
