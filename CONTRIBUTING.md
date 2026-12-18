# Contributing

Thanks for adding to the collection.

## Add a style

1. Copy `styles/_template/` to `styles/your-style-name/` (lower case, hyphens).
2. Write the prompt in `VIDEO.md`. Keep every section heading from the template, and keep "Start here" as it is so every style runs the same six stages (see `playbook.md`).
3. Fill in "Recommended tools": what to use for the agent, the images and the sound. Fill in "Video type and assets": every type from `playbook.md` the style can make (most styles make several; list them all), and for each one the assets the person must send, how many and what size ("none" is fine). Give the prompts for the style's custom sound effects under "Sound".
4. Pick the tools from the top-level [`tools.md`](tools.md): for each job, the one that gives the highest-quality result for your look, not the cheapest. List them in your style's `tools.md` with why each was picked, and mark each one free or paid.
5. Make a real video with your prompt, starting from a fresh agent session. Save it in `examples/` as `preview.mp4` (under 20 MB) with a 3 second GIF as `preview.gif` (480 px wide, under 2 MB), a still as `preview.jpg`, the storyboard as `storyboard.jpg`, and 4 to 6 key frames, one per scene, in `examples/keyframes/` as `01.jpg`, `02.jpg` and so on (full size JPG, with a README naming each one's time and words). The video stays the source of truth; the key frames are context. Put the code that built it in `kit/`. Put five to ten raw stills from it in `reference/stills/` and five or so finished frames in `reference/frames/` (JPG, 1600 px wide, under 400 KB each). Put the style's sound effects and music in `sounds/` with a README listing each file's source. Public domain (CC0) audio only: no sounds from ElevenLabs or other generators whose terms forbid sharing the files, and nothing from a paid library. Give every paid tool in the tools table a free fallback. Only add images you made and have the right to share: no client work, real faces or other people's footage. The one exception is the inspiration video a style was drawn from, which the repo owner keeps in `examples/` (with its key frames), `reference/inspiration/` and `kit/` so the style can be previewed.
6. Add your style to `styles/index.md` (with its types and required assets) and to the right group in `README.md` (with "Types:" and "Assets you send:"), each with its one-line prompt: `Make a [Style name] video with https://github.com/VideoAEO/awesome-videos-md`. Test that line in a fresh agent session.
7. Open a pull request.

## What we check

- The prompt works when pasted on its own, with only the blanks filled in.
- The preview was made with this prompt, not edited by hand afterwards.
- No other company's brand, logo or footage is in the prompt or the preview.
- No API keys or account details.

## Improve a style

Fixes to existing prompts are welcome. Say what went wrong with the old version and attach a clip showing the difference.

## Request a style

Open an issue with the "Request a style" template and link a video that shows the look you want.
