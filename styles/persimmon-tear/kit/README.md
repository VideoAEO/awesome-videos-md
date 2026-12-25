# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `pt.js` | Torn strips, pen rings, rolling half circles, pill wipe, ribbed texture, presenter |
| `rings.html`, `board.html`, `steps.html`, `wipe.html`, `shift.html`, `report.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `toys/` | The two small 3D toys, 36 frames each |
| `cap.py` | Films one page: `python3 cap.py rings 4 out/rings` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out ../sounds/music.mp3 film` |
| `*.woff2` | Brygada 1918 and Figtree (Open Font License, https://openfontlicense.org) |

Put your presenter footage in `face/` as frames at 30 fps first (the example needs 18 seconds):

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

Lengths used in our example, in seconds: rings 4, board 5.4, steps 5, wipe 3.9, shift 3.6, report 4, close 2.6.
