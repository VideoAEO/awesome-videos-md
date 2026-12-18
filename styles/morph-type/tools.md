# Tools for Morph Type

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the lines, plans the beats, builds every frame | Paid | Required |
| Python 3 with Pillow and NumPy | Every line and word effect (`kit/morph.py`). Picked because type and effects are exact and cheap in code (top-level `tools.md`, "Code") | Free | Required. `pip install pillow numpy` |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Product moments with glow (timeline bars, a tablet screen, the dock, the wall of screens) from your screenshots | Free | Required for product moments. `npm i playwright && npx playwright install chromium` |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | Optional hand shots (a hand drawing or tapping on black), image-to-video | Paid, optional | Leave hands out |
| [ElevenLabs](https://elevenlabs.io) | Optional voice-over (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) and custom sound effects | Paid, optional | No voice (the default). Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, finds the beats, mixes the sound | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every line | Free | Required |

## What it costs

Almost all code. With no hand shots and no voice it costs nothing beyond Claude. Hand shots are image-to-video clips (usually two or three). Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A motion design tool with a text-on-path and particle engine (such as After Effects with a scripting bridge, or Rive) would make richer word effects faster than frame-by-frame code. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Morph Type video with https://github.com/VideoAEO/awesome-videos-md
   ```
