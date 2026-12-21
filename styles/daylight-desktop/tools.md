# Tools for Daylight Desktop

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. OpenArt gives the best wallpaper and ElevenLabs the best voice; both have free fallbacks.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|-------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screen recordings or screenshots | Every desktop shot | "Real product or website": real screens beat any drawn or generated copy, and recordings give real cursor and page movement for free | Free | Required for promo and product demo. Explainer and social short can use generic light-mode screens built in code (general vibe) |
| [OpenArt](https://openart.ai) | One or two soft painted wallpapers behind the window | "Still pictures": painted, photographic backgrounds are an image model's strength; code-drawn backgrounds look flat | Paid, optional | `kit/daylight.py` `wallpaper_code()`: blurred warm colour blobs with grain. Flatter, less like a real desktop |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Plays the recordings into the frames, encodes the video, mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws type cards, windows, shadows, cursor, status pills, dock and camera moves on every frame (`kit/daylight.py`) | "Words on screen" and "Motion graphics": code keeps every word and UI edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word on a type card or pill | Clean free sans that matches the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Inter font.
2. Optional: connect OpenArt (for the wallpaper) and ElevenLabs (for the voice) to Claude Code as connectors.
3. Record your screens in light mode at 1920x1080 or larger, one short clip per feature, with the cursor moving slowly and clicking clearly. Or take full-size screenshots of every step.
4. Paste the one-line prompt: `Make a Daylight Desktop video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

A 30 second promo needs one or two OpenArt wallpapers (about 10 to 45 credits each) and about 75 words of ElevenLabs voice. With the code wallpaper and your own recorded voice the whole video is free apart from Claude.
