# Tools for Neon UI

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. ElevenLabs gives the best voice, and has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Paid | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the stage, glow, glow cards, pixel-block reveal, buttons, cursor and words on every frame (`kit/neon.py`) | Free | Required. `pip install pillow numpy` |
| [Archivo](https://fonts.google.com/specimen/Archivo) font | Every word on screen (closest free match to the inspiration's font) | Free | Required |

No image or video generator is used: the pictures are your own screenshots.

## What it costs

A 30 second promo needs only the voice-over: about 75 words, a few hundred ElevenLabs characters. Check the current ElevenLabs price before starting; the prompt tells the agent to say the cost first. With your own recorded voice the whole video is free apart from Claude.
