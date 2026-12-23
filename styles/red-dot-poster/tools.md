# Tools for Red Dot Poster

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Cutting subjects out | rembg | Required | Free |
| Posters, words, labels, moves | Code: HTML and CSS in Chrome, or Python | Required | Free |
| Font | Inter Tight and Inter (Google Fonts) | Required | Free |
| Putting it together | ffmpeg and Python | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom sounds | Free (Comes with the style) |
| Black and white subjects | OpenArt (Nano Banana 2, about 20 credits per image) | Optional. Without it: your own photos or product shots | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over | ElevenLabs, voice "Bill" | Optional. Without it: record it yourself or use any text-to-speech | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the black and white subject photos, one per shot | Paid, optional | Your own photos, product shots or screenshots, cut out and made black and white in code |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the poster stage, red shapes, labels, huge word, word reveals and the push into each cut | Free | Required. `pip install pillow numpy` |
| [rembg](https://github.com/danielgatis/rembg) | Cuts each subject off its background | Free | Required. `pip install rembg` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice is not from ElevenLabs | Free | Only needed for your own recording |
| [Inter Tight](https://fonts.google.com/specimen/Inter+Tight) and [Inter](https://fonts.google.com/specimen/Inter) fonts | All on-screen type and labels | Free | Required |

## What it costs

The style cuts about every 1.4 seconds, so a 30 second video has about 20 to 22 shots. With an image tool that is one still per shot and no video clips, because all motion is done in code. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total and stop if it is over your budget.

With your own photos and your own voice it costs nothing beyond Claude.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image generator) and ElevenLabs to Claude, and check they have credits.
3. Install ffmpeg, then run `pip install pillow numpy rembg`.
4. Install the Inter Tight and Inter fonts.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Red Dot Poster video with https://github.com/VideoAEO/awesome-videos-md
   ```
