# Tools for Haze Canvas

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the edits, builds and renders | Paid | Required |
| HTML, CSS and JavaScript in headless Chrome ([Playwright](https://playwright.dev)) | The editor, pages that change live, selection frames, chips, palettes, cursor and every word (top-level `tools.md`, "Code") | Free | Required. `npm i playwright && npx playwright install chromium` |
| Python 3 with Pillow and NumPy | The haze, the orbiting ring, compositing (`kit/haze.py`) | Free | Required. `pip install pillow numpy` |
| [OpenArt](https://openart.ai) (or a similar image tool) | Editorial photos and cut-out objects for the pages and the ring, for an explainer | Paid, optional | Colour blocks and simple shapes. Loses the magazine feel |
| [Blender](https://www.blender.org) | Only if an object in the ring must turn in true 3D | Free (render time) | Flat cut-outs on an ellipse in code |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | Your own voice or none. Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) and a free display face | Interface text and page headlines | Free | Required |

## What it costs

With your own pages and pictures it costs nothing beyond Claude. Generated editorial pictures are one image each (usually 8 to 15). Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A design tool with an API that renders real editable pages (for example Figma with a plugin bridge) would make the before-and-after edits faster than rebuilding pages in HTML. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Haze Canvas video with https://github.com/VideoAEO/awesome-videos-md
   ```
