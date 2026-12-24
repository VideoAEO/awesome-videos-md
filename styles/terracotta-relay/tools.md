# Tools for Terracotta Relay

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Serif lines, chat, phone, laptop and windows | HTML, CSS and SVG in Chrome | Required | Free |
| Fonts | Source Serif 4 and DM Sans (Google Fonts) | Required | Free |
| Joining scenes and checking frames | Python with OpenCV | Required | Free |
| Music and effects | Public-domain (CC0) tracks and sounds | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product screens | Screenshots you send, redrawn as clean windows | Promos only. Without it: made-up windows in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Everything in this style is drawn in code, so no image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML, CSS and SVG in headless Chrome ([Playwright](https://playwright.dev)) | Every word, the chat, the phone, the laptop and its windows, the squiggle (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | Joins the scenes with short cross-fades and checks frames | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) and [DM Sans](https://fonts.google.com/specimen/DM+Sans) fonts | Story lines in the serif, everything inside the app in DM Sans | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Terracotta Relay video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 25 second example cost nothing beyond Claude: no images, no clips, no voice. A voice-over adds the ElevenLabs cost for the script's length.
