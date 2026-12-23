# Tools for Lamplight

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: HeyGen, for a presenter if you don't film yourself, and ElevenLabs, for a voice-over. Both have a free plan to try. Skip them and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Presenter on camera, if you want a face | HeyGen (your digital twin or a stock presenter) | Optional. Without it: your own camera, or no face and the screens carry it | Free or paid (Free plan: 3 watermarked videos a month, up to 1 minute each. $29 a month (Creator) to remove the watermark) |
| App screens and windows | HTML and CSS filmed in Chrome | Required (or screen recordings of your real product) | Free |
| Cursor, push-ins, wipe | HTML and CSS filmed in Chrome | Required | Free |
| Font | Figtree (Google Fonts) | Required | Free |
| Voice-over | ElevenLabs, or your own recorded voice | Optional. Without it: record your own voice | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| Music and effects | Public-domain (CC0) tracks | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Nothing in this style needs an image or video model: the screens are drawn in code.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The app screens, windows, cursor, push-ins and the striped wipe (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| [ffmpeg](https://ffmpeg.org) | Extracts the presenter frames, encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Figtree](https://fonts.google.com/specimen/Figtree) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [HeyGen](https://www.heygen.com) | A presenter, if you don't film yourself: your digital twin or a stock presenter | Paid, optional | Your own talking-head recording (best), or no face at all |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if the presenter's own voice isn't used (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) | Paid, optional | Record the script yourself |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and Playwright.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Lamplight video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 20 second example cost nothing beyond Claude, apart from the HeyGen clip of the presenter, which was an existing render. With your own camera and voice the whole video is free beyond Claude.
