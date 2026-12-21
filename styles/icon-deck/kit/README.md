# Kit

| File | What it is |
|------|------------|
| `tiles.py` | Python drawing kit: the plum stage, extruded icon tiles (`tile()`), plum headlines, the tablet frame on the blush stage (`tablet()`). `python3 tiles.py out/` renders a 3 second demo (five tiles fan out on an arc and a headline rises in); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

For the best tiles, model one in Blender and swap the glyph per tile (see `VIDEO.md`, "Build steps").
