# Tools for Mono Collage

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Claude, an image tool and the free tools are required. The other paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the black and white surreal cut-out stills, and animates the two or three shots with a moving figure | Paid | Required. Image-to-video clips are optional: moving figures can slide and tilt in code instead |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the paper, cut-outs, shadows, word reveals and transitions on every frame | Free | Required. `pip install pillow numpy` |
| Background removal, such as [rembg](https://github.com/danielgatis/rembg) | Cuts each subject off its background so it can move on the paper | Free | Required. `pip install rembg` |
| [Montserrat](https://fonts.google.com/specimen/Montserrat) font | All on-screen type | Free | Required |

## What it costs

This style needs one still per shot and only a few moving clips, so it costs less than Glass 3D. A 30 second video has about ten shots: ten stills plus two or three image-to-video clips. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total and stop if it is over your budget.

The image tool is the only paid tool you must have. Record the voice yourself and the rest costs nothing.

## Set up

1. Install Claude Code and sign in.
2. Connect OpenArt (or a similar image generator) to Claude and check it has credits. Optional: connect ElevenLabs for the voice.
3. Install ffmpeg, then run `pip install pillow numpy rembg`.
4. Install the Montserrat font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Mono Collage video with https://github.com/VideoAEO/awesome-videos-md
   ```
