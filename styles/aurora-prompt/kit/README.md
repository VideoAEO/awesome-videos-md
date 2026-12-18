# Kit

| File | What it is |
|------|------------|
| `aurora.py` | Python drawing kit: the black stage with drifting aurora light at the edges, a huge white verb landing from a blur, and the dark chat box typing a request. `python3 aurora.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Chat rows, cards and product screens are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
