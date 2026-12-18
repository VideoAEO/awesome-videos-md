# Kit

| File | What it is |
|------|------------|
| `haze.py` | Python drawing kit: the drifting lilac, sky and mint haze, a blue selection frame that draws on and gets handles and a tag, a floating prompt chip that types, and the black dot cursor. `python3 haze.py out/` renders a 3 second demo; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
