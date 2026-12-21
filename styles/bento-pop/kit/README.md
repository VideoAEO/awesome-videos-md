# Kit

| File | What it is |
|------|------------|
| `bento.py` | Python drawing kit: the violet gradient stage and a bento grid of rounded tiles springing in one after another, the biggest holding one bold verb. `python3 bento.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Real UI inside tiles, slides and the prompt box are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
