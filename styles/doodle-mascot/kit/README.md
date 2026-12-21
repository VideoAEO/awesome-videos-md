# Kit

| File | What it is |
|------|------------|
| `doodle.py` | Python drawing kit: the off-white page, `mascot()` (a one-line ink face with an optional hat or headset, identical every frame), `prop_tile()` for carousels with the blue selection, and the giant typed word with a caret. `python3 doodle.py out/` renders a 3 second demo (a carousel picks the next tile, then a giant word types in). Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
