# Tools for Lilac Pane

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The glow, sparkle, words, chat, cards, glass and name (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | Joining scenes with soft crossfades | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) and [Outfit](https://fonts.google.com/specimen/Outfit) fonts | All the type (Outfit Light for the name) | Free | Included in `kit/fonts/` (Open Font License) |
| [OpenArt](https://openart.ai) with Nano Banana 2 (or another image tool) | Two room photos and four card photos | Paid, optional | Free calm interior photos (such as Unsplash) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect OpenArt and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Lilac Pane video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 27 second example used 120 OpenArt credits: six stills at about 20 each. With free photos it costs nothing beyond Claude. Prices change, so the prompt tells the agent to say the total first.
