# Tools for Lilac Pane

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Glow, glass, words, cards | HTML and CSS in Chrome | Required | Free |
| Fonts | Inter and Outfit (Google Fonts) | Required | Free |
| Music and effects | Public-domain (CC0) tracks | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Room and card photos | OpenArt (Nano Banana 2) | Optional. Without it: free interior photos (such as Unsplash) | Paid (About 20 credits a picture. Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: words on screen only, as in our example | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds, renders and mixes | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | The glow, sparkle, words, chat, cards, glass and name (`kit/`) | Free | Required. `pip install playwright && playwright install chromium` |
| Python 3 with OpenCV | Joining scenes with soft crossfades | Free | Required. `pip install opencv-python-headless` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) and [Outfit](https://fonts.google.com/specimen/Outfit) fonts | All the type (Outfit Light for the name) | Free | Included in `kit/fonts/` (Open Font License) |
| [OpenArt](https://openart.ai) with Nano Banana 2 (or another image tool) | Two room photos and four card photos | Paid, optional | Free calm interior photos (such as Unsplash) |
| [ElevenLabs](https://elevenlabs.io) | A voice-over, if you want one (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Music only, as in the example, or your own voice. Sounds and music are in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | Free | Only needed for your own recording. `pip install openai-whisper` |

## Set up

1. Install Claude Code, ffmpeg, Python 3 and the packages above.
2. Optional: connect OpenArt and ElevenLabs to Claude Code.
3. Paste the one-line prompt: `Make a Lilac Pane video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our 27 second example used 120 OpenArt credits: six stills at about 20 each. With free photos it costs nothing beyond Claude. Prices change, so the prompt tells the agent to say the total first.
