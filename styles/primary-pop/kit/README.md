# Kit

| File | What it is |
|------|------------|
| `pop.py` | Python drawing kit: colour fields, `label()` and `bubble()` stickers with the thick outline and hard shadow, springs, words falling apart letter by letter. `python3 pop.py out/` renders a 3 second demo ("is broken" falls apart on purple, then a hard cut to a label and bubbles on navy). Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
