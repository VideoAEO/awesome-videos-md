# Tools for Violet Glow

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the three to four chrome icon badges (speech bubble, play button, arrow, magnifier) that sit beside the words or float in the dark. Use it for the storyboard too | Paid, optional | Claude draws glowing orbs and rings in code instead; the video loses most of its polish |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the stage, glow, colour fringe, letter builds, the light-bar wipe and the post card zoom out on every frame (code in `kit/`) | Free | Required. `pip install pillow numpy` |
| Background removal, such as [rembg](https://github.com/danielgatis/rembg) | Cuts each chrome object off its black background | Free | Only needed with an image tool. `pip install rembg` |
| [Inter Tight](https://fonts.google.com/specimen/Inter+Tight) and [Inter](https://fonts.google.com/specimen/Inter) fonts | Inter Tight for the glowing words, Inter for the words on the post card | Free | Required |

## What it costs

This style is mostly code, so it is the cheapest in the collection. A 20 second video needs three to four badge images (the example used about 20 OpenArt credits each with Nano Banana 2) and, if it has one, the voice-over. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total and stop if it is over your budget.

With your own voice and no image tool it costs nothing beyond Claude.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image generator) and ElevenLabs to Claude, and check they have credits.
3. Install ffmpeg, then run `pip install pillow numpy rembg`.
4. Install the Inter Tight and Inter fonts.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Violet Glow video with https://github.com/VideoAEO/awesome-videos-md
   ```
