# Tools for Clay Paper

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: HeyGen, for a presenter if you don't film yourself, and ElevenLabs, for a voice if you don't record your own. Both have free plans to try. Skip them and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Presenter on camera | Your own footage, or HeyGen (your digital twin or a stock presenter) | Optional. Without it: the paper and mint scenes carry the video | Free (own footage), or HeyGen: free plan with 3 watermarked videos a month up to 1 minute; Creator $29 a month |
| Diagrams, lists, titles, cards, app windows | HTML and CSS filmed in Chrome | Required | Free |
| Fonts | Source Serif 4, DM Sans, JetBrains Mono | Included | Free |
| Voice | Your own recording, or ElevenLabs (voice Bill) | Required (the style is voice-led). Recording your own is free | Free, or ElevenLabs: free plan with 10,000 credits a month for personal use; $6 a month to use it commercially |
| Encoding and sound mix | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Nothing in this style needs an image or video model.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Diagrams, lists, titles, stat cards, pills and app windows (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | The soft dissolves between scenes | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Cuts the presenter frames, encodes the video, levels the voice | Free | Required. `brew install ffmpeg` on a Mac |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4), [DM Sans](https://fonts.google.com/specimen/DM+Sans), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [HeyGen](https://www.heygen.com) | A presenter on camera if you don't film yourself: your digital twin or a stock presenter | Paid, optional | Your own camera, or no face |
| [ElevenLabs](https://elevenlabs.io) | The voice, if you don't record it (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Record the script yourself |
| [Whisper](https://github.com/openai/whisper) | Word timings for your own recording | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect HeyGen and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Clay Paper video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 24 second example cost nothing beyond Claude: the presenter is an existing HeyGen twin clip, and everything else is drawn in code. A real video adds HeyGen for any new face footage and ElevenLabs if you don't record the voice.
