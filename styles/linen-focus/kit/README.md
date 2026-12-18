# Kit

| File | What it is |
|------|------------|
| `linen.py` | Python drawing kit: the linen page and a sentence assembling word by word on offset baselines, then settling onto one line, one word in terracotta. `python3 linen.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Screens, ghosting and the cursor are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
