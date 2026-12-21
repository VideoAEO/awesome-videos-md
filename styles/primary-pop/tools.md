# Tools for Primary Pop

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. No image tool: flat outlined shapes in code are the closest match to this look.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screenshots | Redrawn as small flat app windows in promo and demo | "Real product or website" | Free | Required for promo and product demo only |
| Headless Chrome (Playwright) | Optional: renders richer SVG illustrations Claude writes (a globe, a stack of objects) | "Motion graphics": crisp vector shapes | Free | Draw them with Pillow in `kit/pop.py` |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the colour fields, stickers, labels, bubbles, words and their springs (`kit/pop.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Outfit](https://fonts.google.com/specimen/Outfit) font | Every word on screen | The closest free match to the style's geometric brand font | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Outfit font.
2. Optional: connect ElevenLabs to Claude Code for the voice.
3. Paste the one-line prompt: `Make a Primary Pop video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free apart from Claude, plus about 150 words of ElevenLabs voice for a 60 second video.
