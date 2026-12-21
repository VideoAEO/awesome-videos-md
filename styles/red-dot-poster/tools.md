# Tools for Red Dot Poster

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the black and white subject photos, one per shot | Paid, optional | Your own photos, product shots or screenshots, cut out and made black and white in code |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the poster stage, red shapes, labels, huge word, word reveals and the push into each cut | Free | Required. `pip install pillow numpy` |
| [rembg](https://github.com/danielgatis/rembg) | Cuts each subject off its background | Free | Required. `pip install rembg` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice is not from ElevenLabs | Free | Only needed for your own recording |
| [Inter Tight](https://fonts.google.com/specimen/Inter+Tight) and [Inter](https://fonts.google.com/specimen/Inter) fonts | All on-screen type and labels | Free | Required |

## What it costs

The style cuts about every 1.4 seconds, so a 30 second video has about 20 to 22 shots. With an image tool that is one still per shot and no video clips, because all motion is done in code. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total and stop if it is over your budget.

With your own photos and your own voice it costs nothing beyond Claude.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image generator) and ElevenLabs to Claude, and check they have credits.
3. Install ffmpeg, then run `pip install pillow numpy rembg`.
4. Install the Inter Tight and Inter fonts.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Red Dot Poster video with https://github.com/VideoAEO/awesome-videos-md
   ```
