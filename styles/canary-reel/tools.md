# Tools for Canary Reel

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid tools: HeyGen, if you do not want to film yourself, and ElevenLabs, for an AI voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The presenter | Your own camera footage, or HeyGen | A presenter is required, HeyGen is optional | Free to film yourself, HeyGen is paid |
| Words, prints, doodle and film burn | HTML canvas filmed in Chrome | Required | Free |
| Cut-out for the word behind the head | Robust Video Matting with ONNX Runtime | Required | Free |
| Old-film shots | Your own clips, or Blender | Optional. Without them: a slow move across a photo | Free |
| Font | Abril Fatface (Google Fonts) | Required | Free |
| Voice-over | Your own voice, or ElevenLabs | ElevenLabs is optional | Free to record yourself, ElevenLabs is paid |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds every move, renders and mixes. Use Claude Opus 5.6 if it builds the Blender shots | Paid | Required |
| [HeyGen](https://www.heygen.com) | The presenter, as your digital twin or a stock avatar | Paid, optional | Film yourself |
| Google Chrome and Python with Playwright | Films the canvas frame by frame | Free | Required. `pip install playwright` |
| [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting) | Cuts the presenter out so a word can sit behind the head. Its licence is GPL-3.0; the kit only runs the model file, `rvm_mobilenetv3_fp32.onnx` from its releases page | Free | Required for that move. `pip install onnxruntime numpy pillow` |
| [Blender](https://www.blender.org) as a Python module | The theatre, tickets and scarf in our example (`kit/hall.py`) | Free, optional | Your own clips or photos |
| [Abril Fatface](https://fonts.google.com/specimen/Abril+Fatface) | All the yellow words | Free | Required (Open Font License). Included in `kit/` |
| [ElevenLabs](https://elevenlabs.io) | A voice for an AI presenter (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Your own recorded voice |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |

## Set up

1. Install Claude Code. It can set up the free tools for you.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Canary Reel video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

The words, prints and film shots in our 22 second example cost nothing beyond Claude. The Blender shots took about half an hour to render on four processor cores with no graphics card. An AI presenter or voice adds the HeyGen or ElevenLabs cost for the script's length.
