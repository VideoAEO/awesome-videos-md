# Kit

| File | What it is |
|------|------------|
| `frosted.py` | Python drawing kit for the style's signature move. `python3 frosted.py out/` renders a 3 second demo as PNG frames; join them with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

Needs Python 3 with Pillow and NumPy. Words, UI and cards are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
