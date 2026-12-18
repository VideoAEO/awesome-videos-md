# Kit

| File | What it is |
|------|------------|
| `player.py` | Python drawing kit: the ivory page, the player frame with file name and segmented scrub bar (`player()`), side cards (`side_card()`), the mauve serif title card (`title_card()`). `python3 player.py out/` renders a 3 second demo (the playhead runs while three side cards spring in). Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
