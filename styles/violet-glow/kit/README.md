# Kit

The code that drew and rendered `../examples/preview.mp4`. Start from it for a new video in this style.

| File | What it does |
|------|--------------|
| `vg.py` | The drawing kit: violet stage with sphere, vignette and grain, type with tight tracking, bloom and colour fringe, mouse pointer, scan lines, 3D tilt, placing a cut-out badge |
| `render.py` | Renders the example frame by frame at 30 fps: word and letter builds, selection bar, lockup, drifting badges with rack focus, light-bar wipe, the zoom out to the post card, final stack. `python3 render.py OUT` renders all frames; `python3 render.py OUT r0:90` renders frames 0 to 89 (run several in parallel); `python3 render.py OUT 1.5,8.9` renders single moments for checking |
| `storyboard.py` | Builds the storyboard sheet: one frame per scene with the line and the move under it |
| `cutout.py` | Cuts a badge off its pure black background: `python3 cutout.py raw.png badge.png` |

Setup: put the Inter Tight variable fonts (`InterTight-VF.ttf`, `InterTight-Italic-VF.ttf`, from Google Fonts) in `kit/fonts/`, Inter in `/usr/share/fonts/opentype/inter/` (or change the path in `vg.py`), and the cut-out badges in `kit/objects/` (copy `../reference/stills/` to start). Then encode with ffmpeg: `ffmpeg -framerate 30 -i OUT/frames/%04d.png -i mix.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac out.mp4`.
