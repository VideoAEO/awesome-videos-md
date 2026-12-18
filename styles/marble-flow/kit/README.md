# Kit

| File | What it does |
|------|--------------|
| `marble.py` | The basic drawing kit: the pale grey stage, grain-textured marbles drawn in code, soft white paths, plain task rows, the white sun. `python3 marble.py out/` renders a 3 second demo |
| `mf.py` | The example video, as a function of time: `frame(t)` returns one frame. One continuous camera (push in, pull out, tilt down, glide right), stickers that slap on with a spring, the collage folding into the sun, the photo hand flicking and tapping, marbles riding arcs and landing with a squash, the plan widening into a week with bars, the Today flag, the logo ring. Scene times are in `T`, read from `timings.json` |
| `timings.json` | Scene and word times, taken from the voice-over's word timings and nudged onto the music's beat |
| `render.py` | Renders every frame in parallel, with light motion blur (4 sub-frames): `python3 render.py OUT 30 4` |
| `storyboard.py` | Builds the storyboard sheet: one frame per scene with the line and the move under it: `python3 storyboard.py OUT` |
| `cutout.py` | Cuts the separate objects off an image tool's sheet on white: `python3 cutout.py sheet.png outdir prefix 12` (the last number pads stickers with their white die-cut border; use 0 for photos and marbles) |

Setup: `pip install pillow numpy scipy`, the Inter font in `/usr/share/fonts/opentype/inter/` (or change `FONT_DIR` in `mf.py`). The cut-outs are read from `../reference/stills/` (set `MF_OBJECTS` to use your own). Encode with ffmpeg: `ffmpeg -framerate 30 -i OUT/%04d.png -i mix.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac out.mp4`.
