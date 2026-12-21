# Tools for Kinetic Swiss

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Everything on screen is drawn in code, so this style needs no image tool. ElevenLabs gives the best voice, and has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and the beat map, adapts the kit, runs every step | Paid | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech, with Whisper for word timings. Or no voice: the style also works as a music-only reel. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws every shot, the HUD and the cuts (`kit/draw.py`, `kit/render.py`) | Free | Required. `pip install pillow numpy` |
| [Archivo Black](https://fonts.google.com/specimen/Archivo+Black), [Instrument Serif](https://fonts.google.com/specimen/Instrument+Serif) (italic), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | The heavy words and numbers, the soft serif words, the labels and HUD | Free | Required. Put the .ttf files in `kit/fonts/` or set `FONT_DIR` |

## What it costs

Nothing but the voice. A 30 second video is about 75 words of voice-over with ElevenLabs; check the current price before starting. Record the voice yourself, or make a music-only reel, and the whole video is free.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude for the voice.
3. Install ffmpeg, then run `pip install pillow numpy`.
4. Download the three fonts from Google Fonts.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Kinetic Swiss video with https://github.com/VideoAEO/awesome-videos-md
   ```
