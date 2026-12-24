# Tools for Stark Gallery

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Words, prompt bar, tiles and grids | HTML and CSS in Chrome | Required | Free |
| Ad pictures, key press and poster wall | Blender (as a Python package) | Required | Free |
| Fonts | Inter Tight and Dela Gothic One (Google Fonts) | Required | Free |
| Checking frames and pasting headlines | Python with OpenCV | Required | Free |
| Music and effects | Public-domain (CC0) tracks and sounds | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your own work | 6 to 8 finished pictures you send | Promos only. Without them: made-up ads from Blender | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

The interface is drawn in code and the pictures are made in Blender, so no paid image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| [Blender](https://www.blender.org), as the [bpy](https://pypi.org/project/bpy/) package | The ads, the return key and the street of posters (`kit/blender/`) | Free | Required. `pip install bpy` (it needs the Python version that release asks for). No app and no graphics card needed; a few minutes a picture |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Every word, the prompt bar, the thinking stage and all the tiles (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | Pastes translated headlines onto the finished ad and checks frames | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter Tight](https://fonts.google.com/specimen/Inter+Tight) and [Dela Gothic One](https://fonts.google.com/specimen/Dela+Gothic+One) | The lines and interface; the ad headlines and label | Free | Included in `kit/`, licences in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Stark Gallery video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 35 second example cost nothing beyond Claude: the ads were made in Blender, with no image credits, no clips and no voice. A voice-over adds the ElevenLabs cost for the script's length.
