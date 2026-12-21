# Tools for Sunset Grain

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Blender is optional, for the glossy bubbles.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, writes and runs the drawing code, checks its own frames | Paid | Required |
| Python 3 with Pillow and NumPy | The grainy gradients, shapes, big words, counters, compositing (`kit/sunset.py`). Picked because gradients and words are exact and cheap to change in code | Free | Required. `pip install pillow numpy` |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Screens, the prompt pill and the halo frame with sharp text, rendered as transparent layers | Free | Required for screens. `npm i playwright` then `npx playwright install chromium` |
| [Blender](https://www.blender.org) | The glossy bubble field and puffy 3D shapes: one material, exact lighting, identical in every shot (Blender's job in the top-level `tools.md`) | Free (render time) | Shaded circles in code. Flatter |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word | Free | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames, mixes the sound, encodes the video | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

Mostly code. Blender bubbles cost render time only (render on a cloud machine if you can). With your own voice it costs nothing beyond Claude.

## A better tool we don't have yet

A shader tool for animated grain gradients (such as a WebGL mesh-gradient library) would give smoother moving gradients than per-frame NumPy. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude, and install Blender.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Sunset Grain video with https://github.com/VideoAEO/awesome-videos-md
   ```
