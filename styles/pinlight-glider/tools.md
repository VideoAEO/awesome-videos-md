# Tools for Pinlight Glider

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Every picture: light trails, dart, floor of lights, cards | Canvas drawing in Chrome | Required | Free |
| Saving the frames, checking them | Python with Pillow | Required | Free |
| Font | Figtree (Google Fonts) | Included | Free |
| Icons | Lucide | Included | Free |
| Music | Public-domain (CC0) track | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: music and words on screen only, as in our example | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Every shot is drawn in code, so no image or video model is needed.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| Canvas drawing in headless Chrome ([Playwright](https://playwright.dev)) | Every picture in the film (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with Pillow | Steps the page through time, saves the frames, makes check sheets | Free | Required. `pip install pillow` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Figtree](https://fonts.google.com/specimen/Figtree) font | Every word on screen | Free | Included in `kit/fonts/` (Open Font License) |
| [Lucide](https://lucide.dev) icons | The outlines on cards and tiles | Free | Included in `kit/icons.js` (ISC licence) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice) | Paid, optional | Music only, as in the example, or your own voice. The music is in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Pinlight Glider video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 36 second example cost nothing beyond Claude: no image, video or voice credits. It took about five minutes to render on four cores with no graphics card.
