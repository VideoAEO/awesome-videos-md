# Tools for Living Sketchbook

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Ink, paint, paper, fire and camera | Python with NumPy, OpenCV, Numba and Pycairo | Required | Free |
| Font | Edu NSW ACT Foundation (Google Fonts) | Required | Free |
| Sound effects and music | Public-domain (CC0) recordings | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| More detailed pictures (people, busy streets) | An image tool such as OpenArt | Optional. Without it: keep to simple shapes: boats, houses, trees, cloth | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: no voice at all, as in our example, or your own recording | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. No image tool: the ink and the paint are drawn from the same shapes in code, which is why they line up.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the story, draws the scenes in code, renders and mixes | Does every step end to end and checks its own frames | Paid | Required |
| Python 3 with NumPy, OpenCV, Numba, Pycairo, Pillow | Ink, brush strokes, paper, fire and the camera (`kit/`) | "Motion graphics": code gives exact control of every stroke | Free | Required. `pip install numpy opencv-python-headless numba pycairo pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| [Edu NSW ACT Foundation](https://fonts.google.com/specimen/Edu+NSW+ACT+Foundation) font | The handwriting | The closest free match to neat real handwriting | Free | Included in `kit/fonts/` (Open Font License) |
| [OpenArt](https://openart.ai) or another image tool | People or very detailed places | "Stills" | Paid, optional | Keep to simple shapes |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Music only, as in the example, or your own recorded voice. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above. Pycairo needs the Cairo library: `brew install cairo pkg-config` on a Mac, `apt install libcairo2-dev pkg-config` on Linux.
2. Optional: connect ElevenLabs to Claude Code for a voice.
3. Paste the one-line prompt: `Make a Living Sketchbook video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free apart from Claude if you use music only. Our 37 second example takes about five minutes to render on a four-core computer.
