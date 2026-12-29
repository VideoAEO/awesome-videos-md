# Tools for Slate Globe

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The one optional paid tool is ElevenLabs, if you want an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Globe, camera, markers, cards and numbers | Google Chrome with Playwright and D3 | Required | Free |
| Map shapes | Natural Earth, downloaded once | Required | Free |
| Card pictures | Your own photos, or Blender | Optional. Without them: a card with no picture | Free |
| Font | JetBrains Mono (Google Fonts) | Included | Free |
| Music | A public-domain (CC0) track | Optional | Free |
| Voice-over | Your own voice, or ElevenLabs | Optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Claude price from its own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Builds the list, writes the script, renders and mixes | Paid | Required |
| Google Chrome with [Playwright](https://playwright.dev/python/) | Draws every frame | Free | Required. `pip install playwright` |
| [D3](https://d3js.org) and [TopoJSON](https://github.com/topojson/topojson-client) | Turn map shapes into a globe | Free (ISC licence) | Included in `kit/lib/` |
| [Natural Earth](https://www.naturalearthdata.com) | Land, borders, lakes and rivers | Free, public domain | Required. `kit/mkworld.py` downloads it |
| [Blender](https://www.blender.org), run from Python | The three card pictures (`kit/pics.py`) | Free | Your own photos. `pip install bpy` in Python 3.13 |
| [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | All text | Free | Included in `kit/fonts/` (Open Font License) |
| [Another August](https://opengameart.org/content/another-august) by cynicmusic | The music in our example (CC0) | Free | Any calm CC0 track, or none |
| [ElevenLabs](https://elevenlabs.io) | A voice (recommended: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Slate Globe video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 41 second example cost nothing beyond Claude, and its frames render in a few minutes on a four-core computer.
