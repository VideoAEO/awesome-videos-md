# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `sp.js` | The page, the typed line, the presenter and the arrow |
| `plants.js` | The example's drawings. Swap in your own objects |
| `type.html`, `photo.html`, `phones.html`, `pixels.html`, `mark.html`, `button.html`, `close.html` | One page per move, plus the end card. The words and timings are near the top |
| `sill/`, `sill.py`, `leaf.py` | The black-and-white picture (26 frames), the Blender script that made it, and the step that brightens the leaves |
| `cap.py`, `run.sh` | Film one page (`python3 cap.py type 5.4 out/type`) or all of them (`bash run.sh out`) |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `*.woff2` | IBM Plex Mono, Source Serif 4 and Inter (Open Font License, texts in `OFL-*.txt`) |

Put your presenter footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```
