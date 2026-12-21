# Kit

| File | What it is |
|------|------------|
| `quiet.py` | Python drawing kit: the near-white page with a faint grid, a line typing in the middle, then the black circle wipe to a dot-grid page and the next line. `python3 quiet.py out/` renders a 3 second demo at 1920x1080 (add `1080 1920` for vertical); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Needs `pip install pillow numpy`. Adapt it per video |

Everything in this style can be drawn with this kit; add the sound-wave bars and the ticker the same way (see `VIDEO.md`, "Look").
