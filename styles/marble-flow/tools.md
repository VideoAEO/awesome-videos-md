# Tools for Marble Flow

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds and renders every frame | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev) or Puppeteer) | Redraws the product views (list, board, calendar, timeline, inbox, phone) with sharp text and CSS 3D tilt, rendered as transparent layers. Picked because UI and words are exact in code (top-level `tools.md`, "Code: HTML, CSS and JavaScript") | Free | Required. `npm i playwright` then `npx playwright install chromium` |
| Python 3 with Pillow and NumPy | The stage, marbles, paths, chaos collage, parallax compositing and the one continuous camera (`kit/marble.py`). Picked for layered compositing and grain textures | Free | Required. `pip install pillow numpy` |
| [OpenArt](https://openart.ai) (or a similar image tool) | The illustrated collage stickers, the painted marbles and the black and white photo cut-outs (hands, plants, vases). Picked as the highest-quality route to both. The example used Nano Banana 2, about 30 credits an image at 2K | Paid, optional | Flat grey silhouettes drawn in code. Loses the warm photo-collage texture |
| [Blender](https://www.blender.org) | The closing low fly-over across white UI slabs toward the sun: an exact, long camera path over a model, which is Blender's job in the top-level `tools.md` | Free (render time) | A 2.5D move in code with tilted planes. Less depth |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [rembg](https://github.com/danielgatis/rembg) | Cuts each photo off its white background | Free | Only needed with an image tool. `pip install rembg` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video, mixes the sound | Free | Required. `brew install ffmpeg` on a Mac |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word inside the product views and on the end card | Free | Required |

## What it costs

Mostly code. A 60 second video needs four to eight images (sticker sheets, marbles, photo cut-outs) and the voice-over; the 16 s example used four images; check the current OpenArt and ElevenLabs prices before starting, and the prompt tells the agent to say the total first. The Blender fly-over costs only render time (a few minutes on a GPU, longer on a laptop: render it on a cloud machine if you can).

With your own voice and no image tool it costs nothing beyond Claude.

## A better tool we don't have yet

A motion design tool with a real spring and path engine (such as Rive or After Effects with a scripting bridge) would make the continuous camera and marble physics easier to tune than frame-by-frame code. Not connected yet.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image generator) and ElevenLabs to Claude, and install Blender.
3. Install ffmpeg and Node, then run `pip install pillow numpy rembg` and `npm i playwright && npx playwright install chromium`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a Marble Flow video with https://github.com/VideoAEO/awesome-videos-md
   ```
