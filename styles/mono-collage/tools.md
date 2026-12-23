# Tools for Mono Collage

<!-- glance:start -->
## Required or optional, free or paid

You have to pay for Claude and OpenArt. Claude Code comes with the Claude Pro plan ($20 a month). This style needs pictures from OpenArt: plans start at $14 a month in credits ($34 a month for commercial use). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Black and white cut-outs | OpenArt (about 20 credits a picture) | Required. Any image generator works | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Cutting subjects off their background | rembg (free background remover) | Required | Free |
| Words, moves, flash, end card | Python with Pillow and NumPy | Required | Free |
| Font | Montserrat (Google Fonts) | Required | Free |
| Putting it together | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom sounds | Free (Comes with the style) |
| Voice-over | ElevenLabs, voice "Bill" | Optional. Without it: record it yourself or use any text-to-speech | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| A subject that moves on its own | Image-to-video in OpenArt (such as Kling or Veo) | Optional. Without it: cut-outs moved in code | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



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
