# Tools for Newsprint Moon

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Pages, marks, captions and moves | HTML canvas filmed in Chrome | Required | Free |
| Making new type look printed | Python with OpenCV | Required for a made-up page, not for real scans | Free |
| Pictures you have no photo of | Blender | Optional | Free |
| The speaker | Your own camera footage, or HeyGen | A speaker is required, HeyGen is optional | Free to film yourself, HeyGen is paid |
| Fonts | Nunito Sans, Domine, Libre Franklin, League Gothic and Old Standard TT (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads your pages, writes the script, builds every shot, renders and mixes. Use Claude Opus 5.6 for any Blender work | Paid | Required |
| Google Chrome and Python with Playwright | Films the canvas frame by frame | Free | Required. `pip install playwright` |
| [HeyGen](https://www.heygen.com) | The speaker, as your digital twin or a stock avatar | Paid, optional | Film yourself |
| [OpenCV](https://opencv.org) for Python | Spreads the ink and adds paper grain (`kit/ink.py`, `kit/tex.py`) | Free | `pip install opencv-python-headless numpy` |
| [Blender](https://www.blender.org) as a Python module | The shop, the tool wall and the drill (`kit/blender/`) | Free, optional | `pip install bpy` in its own Python environment. Or use your own photos |
| [Nunito Sans](https://fonts.google.com/specimen/Nunito+Sans), [Domine](https://fonts.google.com/specimen/Domine), [Libre Franklin](https://fonts.google.com/specimen/Libre+Franklin), [League Gothic](https://fonts.google.com/specimen/League+Gothic), [Old Standard TT](https://fonts.google.com/specimen/Old+Standard+TT) | Captions, newspaper type and the title card | Free | Required (Open Font License). Included in `kit/fonts/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Newsprint Moon video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The pages, pictures and moves in our 37 second example cost nothing beyond Claude. The Blender pictures took about 20 minutes to render on four processor cores with no graphics card. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
