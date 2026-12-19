# Contributing

Thanks for adding to the collection.

## Add a style

1. Copy `styles/_template/` to `styles/your-style-name/` (lower case, hyphens).
2. Write the prompt in `VIDEO.md`. Keep every section heading from the template, and keep "Start here" as it is so every style runs the same six stages (see `playbook.md`).
3. Fill in "Recommended tools": what to use for the agent, the images and the sound. Fill in "Video type and assets": every type from `playbook.md` the style can make (most styles make several; list them all), and for each one the assets the person must send, how many and what size ("none" is fine). Give the prompts for the style's custom sound effects under "Sound".
4. Pick the tools from the top-level [`tools.md`](tools.md): for each job, the one that gives the highest-quality result for your look, not the cheapest. List them in your style's `tools.md` with why each was picked, and mark each one free or paid.
5. Make the example with your own prompt: our own video, never someone else's footage. Put it in `examples/` as `preview.mp4` (under 20 MB) with a 3 second GIF as `preview.gif` (480 px wide, under 2 MB), a still as `preview.jpg`, the storyboard as `storyboard.jpg`, and 4 to 6 key frames, one per scene, in `examples/keyframes/` as `01.jpg`, `02.jpg` and so on (full size JPG, with a README naming each one's time and words). Its code goes in `kit/`. Put frames that show the look in `reference/` (JPG, 1600 px wide, under 400 KB each), made by us. Put the style's sound effects and music in `sounds/` with a README listing each file's source. Public domain (CC0) audio only: no sounds from ElevenLabs or other generators whose terms forbid sharing the files, and nothing from a paid library. Give every paid tool in the tools table a free fallback. No client work, and no other people's footage, frames or links.
6. Add your style to `styles/index.md` (with its types and required assets) and to the right group in `README.md` (with "Types:" and "Assets you send:"), each with its one-line prompt: `Make a [Style name] video with https://github.com/VideoAEO/awesome-videos-md`. Test that line in a fresh agent session.
7. Open a pull request.

## What we check

- The prompt works when pasted on its own, with only the blanks filled in.
- The example and reference images are our own, made with the prompt. Nothing from the inspiration video (footage, frames or link) is in the style.
- The prompt describes the style in its own words: no other company's brand, logo, script or footage in what it tells the agent to make.
- Any example marked as made with the prompt really was, and wasn't edited by hand afterwards.
- No API keys or account details.

## Improve a style

Fixes to existing prompts are welcome. Say what went wrong with the old version and attach a clip showing the difference.

## Request a style

Open an issue with the "Request a style" template and link a video that shows the look you want.
