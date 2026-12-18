# Tools for Grid Noir

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Claude, an image tool and the free tools are required. The other paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the black and white cut-out stills, one per shot | Paid | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Runs `kit/draw.py`: the pages, grid, cut-outs, words, red and teal split, grain and motion on every frame | Free | Required. `pip install pillow numpy` |
| Background removal, such as [rembg](https://github.com/danielgatis/rembg) | Cuts each subject off its background so the grid sits behind it | Free | Required. `pip install rembg` |
| [Great Vibes](https://fonts.google.com/specimen/Great+Vibes) and [Poppins](https://fonts.google.com/specimen/Poppins) fonts | The script lead-ins and the bold words. Copies are in `kit/fonts/` (SIL Open Font License) | Free | Included |

## What it costs

One still per shot and no moving clips. A 30 second video has about 12 to 14 shots, so 12 to 14 stills; at the time of writing that is about 20 OpenArt credits a still with Nano Banana 2. Check current prices before starting; the prompt tells the agent to say the total and stop if it is over your budget.

The image tool is the only paid tool you must have. Record the voice yourself and the rest costs nothing.

## Set up

1. Install Claude Code and sign in.
2. Connect OpenArt (or a similar image generator) to Claude and check it has credits. Optional: connect ElevenLabs for the voice.
3. Install ffmpeg, then run `pip install pillow numpy rembg`.
4. Make an empty folder for the video and open Claude Code in it.
5. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Grid Noir video with https://github.com/VideoAEO/awesome-videos-md
   ```
