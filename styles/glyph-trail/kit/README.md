# Kit

| File | What it is |
|------|------------|
| `glyph.py` | Python drawing kit: the plum stage, a trail of tiny glyphs orbiting a small serif line with a red phrase. `python3 glyph.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Prompt bars and chart cards are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
