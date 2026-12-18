# Kit

| File | What it is |
|------|------------|
| `blush.py` | Python drawing kit: the breathing blush stage, a frosted glass pill that widens and types, the orange-red send button, the big pointer cursor and the italic serif caption. `python3 blush.py out/` renders a 3 second demo. For real glass blur, build the same pieces in HTML and CSS with `backdrop-filter`; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
