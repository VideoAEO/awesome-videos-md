# Tools for Volt Cursor

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The only optional paid tool is ElevenLabs, if you want a voice-over. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Canvas, cursors, wires and words | JavaScript canvas, filmed in Chrome with Playwright | Required | Free |
| Pictures and film in the nodes | Blender, run through Python | Optional. Without it: your own photos and clips | Free |
| Fonts | Hubot Sans, Sofia Sans Extra Condensed, Special Gothic Expanded One (Google Fonts) | Included | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your pictures | 6 or more photos or short clips | Needed for a promo. Otherwise: Blender pictures of a made-up subject | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code), on **Claude Opus 5.6** | The agent. Writes the script, builds the scenes in code and Blender, films and mixes. The example was made on Opus 5.6 | Paid | Required |
| [Blender](https://www.blender.org) as a Python module | The skateboard and rainy streets in the example (`kit/board.py`) | Free | Your own photos and clips. To use it: `pip install bpy` in its own virtual environment (we used 5.3.1 with Python 3.13) |
| [Chrome](https://www.google.com/chrome/) with [Playwright](https://playwright.dev/python/) | Draws and films every scene, frame by frame (`kit/film/`) | Free | Required. `pip install playwright`. `cap.py` finds Chrome on Linux and Mac |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Hubot Sans](https://fonts.google.com/specimen/Hubot+Sans), [Sofia Sans Extra Condensed](https://fonts.google.com/specimen/Sofia+Sans+Extra+Condensed), [Special Gothic Expanded One](https://fonts.google.com/specimen/Special+Gothic+Expanded+One) fonts | Main type, name tags, and the logo in our example | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), only if you ask for one | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |

## Set up

1. Install Claude Code, Google Chrome, ffmpeg and Python 3, then run `pip install playwright`. Only if you want Blender pictures: `pip install bpy` in its own Python 3.13 environment.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Volt Cursor video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 34 second example cost nothing beyond Claude: no images, no clips, no voice. The Blender pictures and film took about an hour on four processor cores with no graphics card; the canvas scenes take a few minutes. A voice-over adds the ElevenLabs cost for the script's length.
