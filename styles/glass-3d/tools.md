# Tools for Glass 3D

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Claude, an image tool and the free tools are required. The other paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the 3D glass stills and animates each one into a short clip | Paid, required | No fallback. OpenArt or a similar image generator must be connected before starting. If it can't animate stills, Claude moves them in code |
| [ElevenLabs](https://elevenlabs.io) | Custom sound effects, the voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) and a music bed | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the headlines, chips, counters and transitions on every frame | Free | Required. `pip install pillow numpy` |
| [Inter](https://rsms.me/inter/) font | The headline and label type | Free | Required |

## What it costs

With the free fallbacks this style costs only the stills (about 10 OpenArt credits each when the example was made) beyond Claude. With the paid tools it is the most expensive style in the collection, because every shot is an AI-generated clip.

When the example video was made in November 2026, ten shots (about 80 seconds of video) used about 1,040 OpenArt credits: roughly 10 credits per still and 84 credits per 6 second clip at 720p. The voice, music and effects used about 2,400 ElevenLabs credits. Prices and models change, so the prompt tells the agent to check the current cost and stop if it is over your budget.

To spend less, use fewer shots and hold longer on each, or animate only the key shots and give the rest a slow zoom in code.

## Set up

1. Install Claude Code and sign in.
2. Connect OpenArt (or a similar image generator) to Claude and check the account has credits. The prompt will not start without it. Optional: connect ElevenLabs too.
3. Install ffmpeg, then run `pip install pillow numpy`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Glass 3D video with https://github.com/VideoAEO/awesome-videos-md
   ```
