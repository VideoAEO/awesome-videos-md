# Tools for Halftone Hand

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

The only optional paid tool is ElevenLabs, if you want a voice-over. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Hands, helpers and every scene | HTML canvas in Chrome, with Node.js and Playwright | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Music | A public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Your product | A logo and two or three jobs it does | Optional. Without it: a made-up product in the same style | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

No image or video model is needed. Only Claude and the free tools are required.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, draws the scenes, renders and mixes. The example was made on Claude Opus 5.6 | Paid | Required |
| [Node.js](https://nodejs.org) with [Playwright](https://playwright.dev) | Opens the film in Chrome and saves every frame (`kit/render.mjs`) | Free | Required. `npm install playwright && npx playwright install chromium` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the music | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) font | All the type | Free | Required (Open Font License). Loads from Google Fonts |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice |

## Set up

1. Install Claude Code, Node.js, Playwright and ffmpeg.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Halftone Hand video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 38 second example cost nothing beyond Claude: no images, no clips, no voice. It rendered in about 30 seconds on four processor cores.
