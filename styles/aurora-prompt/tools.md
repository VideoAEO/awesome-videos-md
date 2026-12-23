# Tools for Aurora Prompt

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Aurora, verbs, chat box, rows, cards, cursor | HTML and CSS in Chrome, or Python with Pillow and NumPy (kit/aurora.py) | Required | Free |
| Font | Inter and Inter Display (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Your product screens and photos | Your own screenshots and photos | Promos only. Without it: an explainer can use generic cards drawn in code | Free |
| Photos when you have none | OpenArt (Nano Banana 2) | Optional. Without it: flat colour tiles with an icon | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over with word timings | ElevenLabs (voice Bill) | Optional. Without it: your own recording or any text-to-speech | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| Word timings for your own recording | Whisper | Optional. Only needed if your voice-over does not come from ElevenLabs | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. There is no image tool in this style: everything is drawn in code around your own screens.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, writes and runs the drawing code, checks its own frames | Paid | Required |
| Python 3 with Pillow and NumPy | The aurora stage, the verbs, compositing (`kit/aurora.py`). Picked because every word and light field is exact in code (top-level `tools.md`, "Code") | Free | Required. `pip install pillow numpy` |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The chat box, connector rows, cards and screens with sharp text and CSS 3D tilt, rendered as transparent layers | Free | Required for screens. `npm i playwright` then `npx playwright install chromium` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word | Free | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames, mixes the sound, encodes the video | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

All code. With your own voice it costs nothing beyond Claude; with ElevenLabs, a 45 second script is a small number of characters (check the current price).

## A better tool we don't have yet

A motion tool with a real spring and easing engine (such as Rive or After Effects with a scripting bridge) would make the beat-cut timing faster to tune. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make an Aurora Prompt video with https://github.com/VideoAEO/awesome-videos-md
   ```
