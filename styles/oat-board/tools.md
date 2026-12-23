# Tools for Oat Board

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: HeyGen, for an AI presenter if you don't want to film yourself, and ElevenLabs, for a voice when the presenter has none. Both have free plans to try. Skip them and film yourself instead.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Presenter on camera | Your own camera or phone, or HeyGen (your digital twin) | Required: some presenter footage. HeyGen is optional | Free with your own camera. HeyGen: Free plan: 3 watermarked videos a month, up to 1 minute each. $29 a month (Creator) to remove the watermark |
| Board, lists, drawings, tables, chapter cards | HTML and CSS filmed in Chrome | Required | Free |
| Font | Poppins (Google Fonts) | Required | Free |
| Music and effects | Public-domain (CC0) tracks | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice for a stock presenter | ElevenLabs (voice Bill) | Optional. Without it: the presenter's own voice | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Nothing in this style needs an image or video model: the board is drawn in code and the presenter is real footage.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| Your camera or phone | The presenter footage, chest up, 1920x1080 or more, 30 fps | Free | Use HeyGen instead |
| [HeyGen](https://www.heygen.com) | An AI presenter: your own digital twin, or a stock one, talking the script | Paid, optional | Film yourself |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The board, oat panel, presenter card, drawings, tables, chapter cards and the words on the footage (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with NumPy | Mixes the music and effects | Free | Required. `pip install numpy` |
| [ffmpeg](https://ffmpeg.org) | Extracts the presenter frames, encodes the video and finishes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Poppins](https://fonts.google.com/specimen/Poppins) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |
| [ElevenLabs](https://elevenlabs.io) | A voice for a stock presenter with no voice (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | The presenter's own voice. Sounds and music are in `sounds/` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Have your presenter footage ready, or connect HeyGen to Claude Code.
3. Paste the one-line prompt: `Make an Oat Board video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 24 second example cost nothing beyond Claude: the presenter clip was an existing recording, and there are no images, video clips or voice. With your own camera, a video costs nothing extra. With HeyGen, it costs the minutes of face you render.
