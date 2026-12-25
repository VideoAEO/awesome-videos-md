# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `pt.js` | The camera, motion blur, highlighter, pencil, tools and presenter shapes |
| `clip.html`, `case.html`, `notebook.html`, `label.html`, `archive.html`, `bubble.html`, `close.html` | One page per move, plus the ending. Words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py archive 4.6 out/archive` |
| `run.sh` | Films every page: `bash run.sh out` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `art/` | The papers, photos and tools the pages use |
| `tex/` | How the papers were made: `shot.py` prints a page (`news`, `arch`, `note`, `label`), `age.py` turns it into old paper |
| `blender/` | How the tools, paint tins and street were made (Blender, Python) |
| `fonts/` | The fonts, all free on Google Fonts |

Put your presenter footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`faceImg` in `pt.js` stops at frame 371 (12.4 seconds). Raise that number to match your footage. `FACE_AT` in each page sets where in the footage that move starts.

Lengths used in our example, in seconds: clip 4.6, case 3.4, notebook 4.3, label 4.2, archive 4.6, bubble 3.8, close 5.
