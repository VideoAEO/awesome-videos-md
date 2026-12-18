# Kit

| File | What it is |
|------|------------|
| `marble.py` | Python drawing kit: the pale grey stage, grain-textured matte marbles, soft white paths, plain task rows, the white sun. `python3 marble.py out/` renders a 3 second demo (three marbles roll down arcs and land in task rows); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |
| `inspiration.mp4` | The inspiration video this style was drawn from (76 s, 16:9, 720p), kept beside the code so the build can be compared with it frame by frame. Copy its look, never it |

Product views are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
