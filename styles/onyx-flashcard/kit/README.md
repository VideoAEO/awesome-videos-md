# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `of.js` | The type, ticks and crosses, flashcards, icons, black stage and presenter crop |
| `side.html`, `spot.html`, `brace.html`, `strike.html`, `flip.html`, `burn.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py flip out/flip`. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `pj.ttf`, `dm.ttf`, `mk.ttf` | Plus Jakarta Sans, DM Sans and Nanum Pen Script (Open Font License, texts in `OFL-*.txt`) |

`side`, `strike`, `burn` and `close` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`loadFace` in `of.js` stops at frame 480 (16 seconds). Raise that number to match your footage. `F0` in each page is the second it starts from.
