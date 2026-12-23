# Tools for Blue Memo

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: HeyGen, for an AI avatar if you don't want to film yourself. Film yourself and it costs nothing more.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The speaker on camera | Your own talking-head recording | Required. Without it: a HeyGen avatar can stand in | Free |
| A speaker without filming | HeyGen (your digital twin or a stock presenter) | Optional. Without it: record yourself on a phone or webcam | Free or paid (Free plan: 3 watermarked videos a month, up to 1 minute each. $29 a month (Creator) to remove the watermark) |
| Slides, cards, notes and app screens | HTML and CSS filmed in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and joining | ffmpeg | Required | Free |
| Music and effects | Public-domain (CC0) tracks | Optional. Without it: voice only | Free |

Required: the style can't be made without it. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude, a speaker clip and the free tools are required. Nothing in this style needs an image or video model.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and joins | Paid | Required |
| Your camera | The talking-head footage, with your voice | Free | A HeyGen avatar instead |
| [HeyGen](https://www.heygen.com) | An AI avatar speaker (your digital twin or a stock presenter), avatar model v6 | Paid, optional | Film yourself |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Every slide, card, note and app screen (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| [ffmpeg](https://ffmpeg.org) | Extracts the speaker frames, encodes the video and lays in the audio | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and Playwright.
2. Film your talk, or connect HeyGen to Claude Code for an avatar.
3. Paste the one-line prompt: `Make a Blue Memo video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 30 second example cost nothing beyond Claude: the speaker is an existing HeyGen clip, and every slide is drawn in code. With your own camera footage the style costs nothing more.
