# Kit

| File | What it is |
|------|------------|
| `sunset.py` | Python drawing kit: the cream page, a grainy sunset gradient swelling up from the bottom, and a huge white word landing on it. `python3 sunset.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Screens, the prompt pill and the halo frame are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
