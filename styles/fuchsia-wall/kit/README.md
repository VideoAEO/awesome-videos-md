# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `fw.js` | The wall, plum stage, light flash, rolling lines, title words, pointer, icons and presenter crop |
| `list.html`, `number.html`, `chapter.html`, `product.html`, `tiles.html`, `wheel.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py product out/product`. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `nr.ttf`, `pj.ttf`, `in.ttf` | Newsreader, Plus Jakarta Sans and Inter (Open Font License, texts in `OFL-*.txt`) |

All pages except `product` and `close` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`loadFace` in `fw.js` stops at frame 345 (11.5 seconds). Raise that number to match your footage. `F0` in each page is the second it starts from, and `FX` in `fw.js` is where the face sits across the picture, in pixels.
