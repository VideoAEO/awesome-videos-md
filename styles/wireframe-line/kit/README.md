# Kit

| File | What it is |
|------|------------|
| `wire.py` | Python drawing kit: the light and dark pages, `draw_on()` for any line or box drawing itself, the cyan-to-violet `gradient_tile()`, sub-pixel `place()` for camera moves. `python3 wire.py out/` renders a 3 second demo (a browser frame and three shapes draw on, then a gradient card lifts); add `--dark` for the charcoal page. Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
