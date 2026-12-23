# Tools for Morph Type

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Every word and word effect | Python with Pillow and NumPy (kit/morph.py), or HTML canvas in Chrome | Required | Free |
| Product moments (clips, app tiles, a device screen) | HTML and CSS in Chrome, with your screenshots and icons | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Hands on a device (optional) | OpenArt image-to-video | Optional. Without it: leave hands out; the video loses a little warmth | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over (optional) | ElevenLabs (voice Bill) | Optional. Without it: no voice, the default for this style | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the lines, plans the beats, builds every frame | Paid | Required |
| Python 3 with Pillow and NumPy | Every line and word effect (`kit/morph.py`). Picked because type and effects are exact and cheap in code (top-level `tools.md`, "Code") | Free | Required. `pip install pillow numpy` |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Product moments with glow (timeline bars, a tablet screen, the dock, the wall of screens) from your screenshots | Free | Required for product moments. `npm i playwright && npx playwright install chromium` |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | Optional hand shots (a hand drawing or tapping on black), image-to-video | Paid, optional | Leave hands out |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | No voice (the default). Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, finds the beats, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every line | Free | Required |

## What it costs

Almost all code. With no hand shots and no voice it costs nothing beyond Claude. Hand shots are image-to-video clips (usually two or three). Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A motion design tool with a text-on-path and particle engine (such as After Effects with a scripting bridge, or Rive) would make richer word effects faster than frame-by-frame code. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Morph Type video with https://github.com/VideoAEO/awesome-videos-md
   ```
