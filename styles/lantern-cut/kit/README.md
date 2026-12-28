# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `lc.js` | The light table, the knife (snipped shapes and slits), see-through paper, tissue leaves, painted water, the camera |
| `bram.js` | The badger: a big front portrait with swap-in eyes and mouths, and a jointed side-view puppet |
| `reveal.html`, `orchard.html`, `stall.html`, `lake.html`, `word.html`, `door.html`, `close.html` | One page per move, plus the end card. Poses and timings are at the top or in `render` |
| `bake.py` | Makes the paper, tissue and paint textures in `tex/` (already made) |
| `cap.py` | Films one page at 1920x1080: `python3 cap.py reveal 4.6 out/reveal` |
| `run.sh` | Films every page, four at a time: `bash run.sh "$PWD/out"` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `fonts/` | The two fonts, with their licence |

Needs: `pip install playwright numpy scipy pillow`, Google Chrome and ffmpeg.
