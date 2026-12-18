# Kit

| File | What it is |
|------|------------|
| `silk.py` | Python drawing kit: drifting black satin folds (a code stand-in for a generated clip), the dark glass command bar with a rim and caret, and the closing monospace labels on pure black. `python3 silk.py out/` renders a 3 second demo (a slow macro push while a word types); join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
