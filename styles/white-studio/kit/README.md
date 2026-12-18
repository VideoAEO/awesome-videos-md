# Kit

| File | What it is |
|------|------------|
| `studio.py` | Python drawing kit for the type layer: big white lines that type with a caret and a soft shadow over footage (or a plain studio-grey stand-in), and the centred closing line. `python3 studio.py out/ [background.jpg]` renders a 3 second demo. The footage itself comes from you or a video tool; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
