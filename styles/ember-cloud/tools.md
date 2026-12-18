# Tools for Ember Cloud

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
