# Kit

| File | What it is |
|------|------------|
| `ember.py` | Python drawing kit: drifting watercolour clouds in the warm palette (a code stand-in for a generated sky) and the white prompt card that springs in and types. `python3 ember.py out/` renders a 3 second demo; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
