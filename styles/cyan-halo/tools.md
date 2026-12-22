# Tools for Cyan Halo

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. This style needs no image or video model.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The halo, every word, the chat box, the 3D cards and the pixels (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV and NumPy | Joining the scenes with soft pushes | Free | Required. `pip install opencv-python-headless numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Manrope](https://fonts.google.com/specimen/Manrope) and [Inter](https://fonts.google.com/specimen/Inter) fonts | Headlines (Manrope), chat box and app cards (Inter) | Free | Included in `kit/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Cyan Halo video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 20 second example cost nothing beyond Claude: every frame is drawn in code. A voice-over adds the ElevenLabs cost. Prices change, so the prompt tells the agent to say the total first.
