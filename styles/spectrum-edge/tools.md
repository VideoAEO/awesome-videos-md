# Tools for Spectrum Edge

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Stage, light band, neon type, swoops, streaks, every word | Python with Pillow and NumPy (kit/spectrum.py), or HTML canvas in Chrome | Required | Free |
| Font | Inter and Inter Display (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg and kit/mix.py | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| The tilted answer page | HTML and CSS in Chrome with Playwright (kit/answer.html) | Optional. Without it: a plainer page drawn in Python (answer_page_py in the kit) | Free |
| Your answer screen (for a promo) | Your own screenshot, redrawn dark | Optional. Without it: a social short can use a generic answer page drawn in code | Free |
| Voice-over with word timings | ElevenLabs (voice Bill) | Optional. Without it: your own recording or any text-to-speech, timed with Whisper | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. There is no image tool in this style: everything is light and type drawn in code.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, writes and runs the drawing code, checks its own frames | Paid | Required |
| Python 3 with Pillow and NumPy | The stage, the prism light band and halo, neon outline type, 3D swoops, streaks, compositing (`kit/spectrum.py`) and the mix (`kit/mix.py`). Picked because light and type are exact in code | Free | Required. `pip install pillow numpy` |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The tilted dark answer page (`kit/answer.html`, rendered by `kit/render_answer.py`) as transparent frames | Free | `answer_page_py()` in `kit/spectrum.py`, a plainer page drawn in Python. Install: `pip install playwright` then `python3 -m playwright install chromium` (or use an installed Google Chrome) |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word | Free | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames, mixes the sound, encodes the video | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

All code. With your own voice it costs nothing beyond Claude.

## A better tool we don't have yet

A GPU shader for the glow (WebGL or a compositor such as Blender's) would give smoother bloom than Pillow blurs. Not set up yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude.
3. Install ffmpeg, then run `pip install pillow numpy playwright` and `python3 -m playwright install chromium`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Spectrum Edge video with https://github.com/VideoAEO/awesome-videos-md
   ```
