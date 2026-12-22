# Tools for Living Sketchbook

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
