# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ft.js` | The pen, the handwriting, the green loop, the presenter window |
| `title.html`, `around.html`, `define.html`, `chart.html`, `margins.html`, `note.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py chart 5 out/chart` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `*.woff2` | Shantell Sans, Inter and Archivo (Open Font License, texts in `OFL-*.txt`) |

Put your presenter footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`faceAt` in `ft.js` stops at frame 451 (15 seconds). Raise that number to match your footage.

Lengths used in our example, in seconds: title 3.6, around 5.4, define 3.8, chart 5, margins 5.6, note 4.6, close 3.4.
