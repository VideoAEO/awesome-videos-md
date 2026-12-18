# Tools for Doodle Mascot

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screen recordings | Every product moment, inside the cobalt frame | "Real product or website" | Free | Required for promo and product demo. Explainer and social short use generic screens built in code |
| [OpenArt](https://openart.ai) | Detailed prop drawings in ink line style | "Still pictures" | Paid, optional | Props drawn in code as simple outlined shapes |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the mascots, props, prop carousels, headlines, the cobalt frame and the giant typed word (`kit/doodle.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Inter font.
2. Record your product in light mode at 1920x1080 or larger, typing slowly.
3. Optional: connect OpenArt (props) and ElevenLabs (voice) to Claude Code.
4. Paste the one-line prompt: `Make a Doodle Mascot video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free apart from Claude with code props and no voice. About 140 words of ElevenLabs voice for a 60 second video; a few OpenArt props at about 10 to 45 credits each.
