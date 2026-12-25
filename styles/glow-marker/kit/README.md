# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same. 25 frames a second, 1920x1080.

| File | What it is |
|------|------------|
| `gm.js` | The pen, the inks and glow, words that write or fade in, lines and arrows, the presenter window |
| `glyphs.js` | Shadows Into Light, already turned into pen strokes |
| `write.html`, `punch.html`, `loop.html`, `thread.html`, `shelf.html`, `lists.html`, `close.html` | One page per move, plus the end card |
| `cap.py` | Films one page: `python3 cap.py loop 4.2 out/loop` |
| `run.sh` | Films every page: `bash run.sh out` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `trace_font.py` | Turns another thin handwriting font into strokes: `python3 trace_font.py font.ttf glyphs.js` |
| `fonts/` | Shadows Into Light, with its Open Font License |

Put your presenter footage in `face/` as frames at 25 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`READY` in `gm.js` stops at frame 400 (16 seconds). Raise that number to match your footage.
