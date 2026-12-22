# Tools for Cobalt Comet

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Everything in this style is drawn in code, so no image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML, CSS and SVG in headless Chrome ([Playwright](https://playwright.dev)) | Every word, the comet, the cards, the card floor and the phone (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | Joins the scenes with a blur and checks frames | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Poppins](https://fonts.google.com/specimen/Poppins) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Cobalt Comet video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 25 second example cost nothing beyond Claude: no images, no clips, no voice. A voice-over adds the ElevenLabs cost for the script's length.
