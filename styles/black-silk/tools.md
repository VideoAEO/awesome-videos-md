# Tools for Black Silk

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Glass panels, the command bar, lists, grid, waveform and the close | HTML canvas or CSS in Chrome, or Python with Pillow and NumPy (kit/silk.py) | Required | Free |
| The black satin | Drawn in code (kit/silk.py), as in our film | Required | Free |
| Fonts | Inter and JetBrains Mono (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style (typing, tick, whoosh, shimmer, a synth track) | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Richer satin folds | OpenArt (an image, then image-to-video for a slow drift) | Optional. Without it: the code satin: simpler highlights, still reads as dark fabric | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: no voice, like the original | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the beats, builds and renders | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | The black satin: a still, then a slow drift with image-to-video. Picked as the highest-quality route to real fabric | Paid, optional | The code satin in `kit/silk.py`. Simpler highlights |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Dark glass interface pieces with real backdrop blur, rendered large so push-ins stay sharp (top-level `tools.md`, "Code") | Free | Required. `npm i playwright && npx playwright install chromium` |
| Python 3 with Pillow and NumPy | Compositing, the code satin, the closing labels (`kit/silk.py`) | Free | Required. `pip install pillow numpy` |
| [ElevenLabs](https://elevenlabs.io) | Custom sound effects; a voice only if asked (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) | Paid, optional | No voice (the default). Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) and [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) fonts | Interface text and the monospace close | Free | Required |

## What it costs

One satin still and one drift clip with an image tool. With the code satin it costs nothing beyond Claude. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A 3D cloth simulation (Blender cloth with a slow wind) would give more controllable folds than a generated clip; worth it only for long films. Blender is free but not set up for this yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Black Silk video with https://github.com/VideoAEO/awesome-videos-md
   ```
