# Tools for Blush Glass

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the job, builds and renders | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Glass pills and cards with real backdrop blur, notifications, chat, browser frames, cursor and every word (top-level `tools.md`, "Code") | Free | Required. `npm i playwright && npx playwright install chromium` |
| Python 3 with Pillow and NumPy | The stage, compositing, a code version of the glass (`kit/blush.py`) | Free | Required. `pip install pillow numpy` |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | Generated result footage for an explainer: slow photoreal walk-throughs and vertical clips with image-to-video | Paid, optional | Your own photos with a slow push. Loses the walk-through feel |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | Your own voice or none. Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) and [Instrument Serif](https://fonts.google.com/specimen/Instrument+Serif) fonts | Interface text and the italic captions | Free | Required |

## What it costs

With your own result footage it costs nothing beyond Claude. Generated footage is about one image-to-video clip per result shot (usually five to eight). Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

None needed: real backdrop blur in Chrome is the best route for the glass.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Blush Glass video with https://github.com/VideoAEO/awesome-videos-md
   ```
