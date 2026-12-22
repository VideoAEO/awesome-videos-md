# Tools for Magenta Dawn

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Every word, card, icon, panel and light (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV and NumPy | Cutting out and placing the vehicle, joining scenes | Free | Required. `pip install opencv-python-headless numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, turns clips into frames, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Plus Jakarta Sans](https://fonts.google.com/specimen/Plus+Jakarta+Sans) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [OpenArt](https://openart.ai) with Nano Banana 2 (or another image tool) | The skies, a close-up and the vehicle: about five stills | Paid, optional | Free sky photos (such as Unsplash) and a simple drawn vehicle |
| Kling 3.0, through OpenArt (or another image-to-video model) | The vehicle moving through the clouds: two 5 second clips | Paid, optional | A still with a slow push in. The vehicle won't move, which is better than sliding a cut-out |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect OpenArt and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Magenta Dawn video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 29 second example used 500 OpenArt credits: five stills (150) and two Kling clips (175 each). With your own sky photos and no clips it costs nothing beyond Claude. Prices change, so the prompt tells the agent to say the total first.
