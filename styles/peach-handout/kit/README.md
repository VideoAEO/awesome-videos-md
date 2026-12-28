# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ph.js` | The page, sheet, type, boxes, arrows, ticks and crosses, and the circle face |
| `handout.html`, `part.html`, `steps.html`, `verdict.html`, `pick.html`, `slip.html`, `talk.html`, `close.html` | One page per move, plus the opening shot and the end card. The words and timings are near the top |
| `cap.py` | Films one page: `python3 cap.py steps out/steps`. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `in.ttf`, `ini.ttf`, `ns.ttf` | Inter, Inter Italic and Noto Serif (Open Font License, texts in `OFL-*.txt`) |

`close`, `handout`, `slip` and `talk` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`loadFace` in `ph.js` stops at frame 346 (11.5 seconds). Raise that number to match your footage. `F0` in each page is the second it starts from.
