# Tools for Salmon Tab

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The optional paid tools are HeyGen, if you want an AI presenter, and ElevenLabs, if you want an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Pages, tables, captions and handwriting | JavaScript canvas, filmed in Chrome with Playwright | Required | Free |
| Presenter | HeyGen (your digital twin or a stock presenter) | Optional. Without it: your own camera footage | Paid |
| Voice-over | ElevenLabs | Optional. Without it: your own recorded voice | Paid |
| Desk with sticky notes | Blender | Optional. A finished picture is included | Free |
| Fonts | Baloo 2, Nunito Sans, Besley, Architects Daughter (Google Fonts) | Included | Free |
| Whip pans | Python with Pillow | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Claude price from its own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds the scenes in code, films and mixes. The example was made on Claude Opus 5.6 | Paid | Required |
| [Chrome](https://www.google.com/chrome/) with [Playwright](https://playwright.dev/python/) | Draws and films every scene, frame by frame (`kit/moves/`) | Free | Required. `pip install playwright` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Python](https://www.python.org) with Pillow | Whip pans between scenes (`kit/assemble.py`) | Free | Required. `pip install pillow` |
| [Baloo 2](https://fonts.google.com/specimen/Baloo+2), [Nunito Sans](https://fonts.google.com/specimen/Nunito+Sans), [Besley](https://fonts.google.com/specimen/Besley), [Architects Daughter](https://fonts.google.com/specimen/Architects+Daughter) | Every word on screen | Free | Required (Open Font License). Included in `kit/moves/` |
| [Blender](https://www.blender.org) | One still of the desk, and the pen (`kit/desk.py`) | Free, optional | Use the included `desk.jpg`, or a photo of your own desk |
| [HeyGen](https://www.heygen.com) | The presenter, as your digital twin or a stock presenter | Paid, optional | Your own webcam or phone footage |
| [ElevenLabs](https://elevenlabs.io) | The voice (recommended: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own voice from the face footage |

## Set up

1. Install Claude Code, Google Chrome, ffmpeg and Python 3, then run `pip install playwright pillow`.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Salmon Tab video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The drawing costs nothing beyond Claude. Our 36 second example reused a HeyGen clip we already had. A new AI face or voice costs what HeyGen or ElevenLabs charge for your script's length.
