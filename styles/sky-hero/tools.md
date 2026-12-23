# Tools for Sky Hero

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Stage, lines, gradient words, compositing | Python with Pillow and NumPy (kit/sky.py), or HTML canvas in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Screens shown on the product | Your own screenshots | Promos only | Free |
| The product rising, opening and turning | Blender with a 3D model of your product | Optional. Without it: a simple device drawn in CSS 3D in headless Chrome, or OpenArt image-to-video from your photo | Free |
| Product moves from a photo | OpenArt image-to-video (or a similar tool) | Optional. Without it: your product photos cut out and moved in 2D: loses the turning and opening | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Cut-outs of your product photos | rembg | Optional. Without it: your own cut-outs | Free |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: no voice (the style works with music only) | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the lines, plans the shots, builds and renders | Paid | Required |
| [Blender](https://www.blender.org) | The product rising, opening and turning: an object that must stay identical from every angle and an exact camera path (top-level `tools.md`, Blender) | Free (render time) | OpenArt image-to-video, or your product photos moved in 2D |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | Product moves from your photo with image-to-video; extra angles and macro close-ups | Paid, optional | Your photos moved in 2D. Loses the turning and opening |
| Python 3 with Pillow and NumPy | The stage, every line and gradient word, compositing (`kit/sky.py`) | Free | Required. `pip install pillow numpy` |
| [rembg](https://github.com/danielgatis/rembg) | Cuts your product photos off their background | Free | `pip install rembg` |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | No voice (the default). Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every line | Free | Required |

## What it costs

With a 3D model in Blender it costs only render time (render on a cloud machine if you can). With image-to-video, about one clip per product move (usually five to eight). With your own photos moved in 2D it costs nothing beyond Claude. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A product-shot tool that turns a few photos into a clean 3D model (photogrammetry or an AI image-to-3D tool) would make the Blender route possible without a ready model. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Sky Hero video with https://github.com/VideoAEO/awesome-videos-md
   ```
