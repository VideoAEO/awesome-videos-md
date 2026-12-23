# Tools for Ember Cloud

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt, Your own outputs from the product; OpenArt for an explainer and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Prompt card, steps, options, node cards and every word | HTML canvas or CSS in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included | Free (Comes with the style) |
| The results shown in the cards | Your own outputs from the product; OpenArt for an explainer | Promos only. Without it: generic cards drawn in code otherwise | Free or paid (Free (your own) or paid) |
| The watercolour sky | OpenArt (one still, then image-to-video for a slow drift) | Optional. Without it: the code sky in kit/ember.py (Python with Pillow and NumPy): softer, still warm | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over with word timings | Any text-to-speech with word timings (the style file names one voice) | Optional. Without it: your own recording, or music only | Free or paid (Free if you use your own. Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the beats, builds and renders | Paid | Required |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | The watercolour sky (a still, then a slow drift with image-to-video) and example results for an explainer. Picked as the highest-quality route to painterly texture | Paid, optional | The code sky in `kit/ember.py`. Softer and flatter |
| HTML, CSS and JavaScript in headless Chrome ([Playwright](https://playwright.dev)) | The prompt card, checklist, option lists, node canvas and every word. Picked because interface and text are exact in code (top-level `tools.md`, "Code") | Free | Required. `npm i playwright && npx playwright install chromium` |
| Python 3 with Pillow and NumPy | Compositing, the code sky (`kit/ember.py`) | Free | Required. `pip install pillow numpy` |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | Your own voice or none. Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word | Free | Required |

## What it costs

One sky still and one drift clip with an image tool, plus any generated example results. With the code sky and your own results it costs nothing beyond Claude. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A node-graph animation library (for example React Flow rendered frame by frame) would make the spreading node map faster to build. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make an Ember Cloud video with https://github.com/VideoAEO/awesome-videos-md
   ```
