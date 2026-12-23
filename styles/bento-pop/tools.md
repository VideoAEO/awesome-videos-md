# Tools for Bento Pop

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Stage, pills, prompt box, bento tiles, cursor | HTML canvas or CSS in Chrome, or Python with Pillow and NumPy (kit/bento.py) | Required | Free |
| Font | Manrope (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Your product screens and slides | Your own screenshots or exports | Promos only. Without it: a social short can use generic slides drawn in code | Free |
| Voice-over with word timings | ElevenLabs (voice Bill) | Optional. Without it: your own recording or any text-to-speech | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| Word timings for your own recording | Whisper | Optional. Only needed if your voice-over does not come from ElevenLabs | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. There is no image tool in this style: it is your own output and screens, framed in code.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, writes and runs the drawing code, checks its own frames | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Tiles, highlight pills, the prompt box, checklists and slide cards with sharp text, as transparent layers. Picked because UI and words are exact in code | Free | Required. `npm i playwright` then `npx playwright install chromium` |
| Python 3 with Pillow and NumPy | The violet stage, the springing bento grid and compositing (`kit/bento.py`) | Free | Required. `pip install pillow numpy` |
| [Manrope](https://fonts.google.com/specimen/Manrope) font | Every word (the closest free match to the style's paid brand font) | Free | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames, mixes the sound, encodes the video | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

All code. With your own voice it costs nothing beyond Claude.

## A better tool we don't have yet

A motion tool with a spring engine and layout grids (such as Rive) would make the bento choreography quicker to tune. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the Manrope font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Bento Pop video with https://github.com/VideoAEO/awesome-videos-md
   ```
