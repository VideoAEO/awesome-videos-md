# Tools for Linen Focus

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. There is no image tool in this style: it is your own screens, redrawn in code.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, writes and runs the drawing code, checks its own frames | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Redraws the screens as layers with sharp text: chat box, menus, toggles, charts, prompt cards. Picked because UI is exact in code (top-level `tools.md`, "Code") | Free | Required. `npm i playwright` then `npx playwright install chromium` |
| Python 3 with Pillow and NumPy | The linen page, word drops, ghosting and the continuous camera (`kit/linen.py`) | Free | Required. `pip install pillow numpy` |
| [Lexend](https://fonts.google.com/specimen/Lexend) and [Newsreader](https://fonts.google.com/specimen/Newsreader) fonts | Every word; the greeting line | Free | Required |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames, mixes the sound, encodes the video | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

All code. With your own voice it costs nothing beyond Claude.

## A better tool we don't have yet

A browser recording tool that captures real app clicks as clean layers (for example a scripted Playwright capture with element masks) would save redrawing screens. Not set up yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the Lexend and Newsreader fonts.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Linen Focus video with https://github.com/VideoAEO/awesome-videos-md
   ```
