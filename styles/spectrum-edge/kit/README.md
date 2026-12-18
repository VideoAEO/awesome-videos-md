# Kit

| File | What it is |
|------|------------|
| `spectrum.py` | Python drawing kit: the near-black stage and a rounded field whose outline is traced by a travelling band of spectrum light with a soft glow, while a question types inside. `python3 spectrum.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

The answer page and close-ups are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
