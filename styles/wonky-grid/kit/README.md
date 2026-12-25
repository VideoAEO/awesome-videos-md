# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `wg.js` | The pen, the chart, the stickers, the typed captions, the presenter |
| `art.js` | The sketchbook drawings and the brush lettering page |
| `typed.html`, `chart.html`, `stickers.html`, `labels.html`, `sketch.html`, `slice.html`, `lettering.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py chart 5.2 out/chart` |
| `run.sh` | Films every page, four at a time: `bash run.sh "$PWD/out"` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `fonts/` | The fonts, with their licences (`OFL.txt`, and `Apache-2.0.txt` for Rock Salt) |

Put your presenter footage in `face/` as frames at 25 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`READY` in `wg.js` stops at frame 274 (11 seconds). Raise that number to match your footage.
