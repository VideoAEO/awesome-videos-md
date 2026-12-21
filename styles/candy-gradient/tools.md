# Tools for Candy Gradient

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. OpenArt gives the best floating icons and ElevenLabs the best voice; both have free fallbacks.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screen recordings or screenshots | Inside every glass window | "Real product or website" | Free | Required for promo and product demo. Explainer and social short use generic documents built in code |
| [OpenArt](https://openart.ai) | The glossy floating 3D icons | "Still pictures": soft glossy 3D objects are an image model's strength | Paid, optional | `kit/frost.py` `blob()`: soft glossy spheres. Plainer, no recognisable objects |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the gradients, frosted glass windows, documents, push-ins and icon placement (`kit/frost.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Newsreader](https://fonts.google.com/specimen/Newsreader) font | Serif document titles | Free book serif closest to the look | Free | Liberation Serif or any classic serif |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`), Inter and Newsreader.
2. Optional: connect OpenArt (icons) and ElevenLabs (voice) to Claude Code.
3. Record your product in light mode at 1920x1080 or larger, slowly, one clip per feature.
4. Paste the one-line prompt: `Make a Candy Gradient video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Four to six OpenArt icons (about 10 to 45 credits each) and about 100 words of ElevenLabs voice for a 45 second video. With code blobs and your own voice it is free apart from Claude.
