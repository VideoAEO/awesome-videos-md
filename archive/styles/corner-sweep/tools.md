# Tools for Corner Sweep

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required, plus a camera (a phone is fine).

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own camera and screen recordings | The presenter and every screen share | "Presenter": a real person builds trust; real screens teach | Free | Required; HeyGen can stand in for the face |
| [HeyGen](https://www.heygen.com) | The presenter as an avatar, Avatar 6 at 1080p | "Presenter" | Paid, optional, costly for long videos | Record yourself |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the blue sweep, bullet cards with the face inset, chapter cards, the pill, highlights and the face bubble (`kit/sweep.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`), Whisper and the Inter font.
2. Record yourself to camera in a dim room with one lamp behind you, at eye level, 1080p or 4K, and record your screen at 1920x1080 or larger for each step.
3. Optional: connect HeyGen and ElevenLabs to Claude Code for an avatar version.
4. Paste the one-line prompt: `Make a Corner Sweep video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free with your own recordings, apart from Claude. An avatar version costs HeyGen credits for every minute of face; a 10 minute video at 30 percent face is about 3 minutes of avatar.
