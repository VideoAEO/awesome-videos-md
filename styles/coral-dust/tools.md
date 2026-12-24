# Tools for Coral Dust

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. A voice-over is optional (ElevenLabs, from $6 a month for commercial use).

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Dot clouds, orbs, bars, rings, the wash and type | HTML canvas in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Joining scenes | Python with Pillow and NumPy | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice-over | ElevenLabs | Optional. Without it: music only, as in the example | Free or paid (10k free credits for personal use, $6 a month for commercial use) |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Everything in this style is drawn in code, so no image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML canvas in headless Chrome ([Playwright](https://playwright.dev)) | Every dot cloud, orb, bar, ring, the wash and every word (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with Pillow and NumPy | Joins the scenes with crossfades | Free | Required. `pip install pillow numpy` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and soft custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Coral Dust video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 25 second example cost nothing beyond Claude: no images, no clips, no voice. A voice-over adds the ElevenLabs cost for the script's length.
