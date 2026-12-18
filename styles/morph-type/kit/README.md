# Kit

| File | What it is |
|------|------------|
| `morph.py` | Python drawing kit: the near-black stage and four word effects (type with a caret, glitch tear, pixel resolve with a glow, scatter into place). `python3 morph.py out/` renders a 4 second demo, one verb a second; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
