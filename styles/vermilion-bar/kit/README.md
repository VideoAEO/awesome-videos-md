# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `vb.js` | The colours, bars, typing, panel wipe, page whip, dark and orange backgrounds, and presenter crop |
| `stack.html`, `open.html`, `split.html`, `tip.html`, `email.html`, `page.html`, `close.html` | One page per move, plus the end card. The words and timings are inside each one |
| `cap.py` | Films one page: `python3 cap.py tip out/tip`. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `card.py` | Makes a still of three frames floating at an angle, used by `assemble.py` |
| `k400.ttf` to `k700.ttf` | Kumbh Sans (Open Font License, text in `OFL-kumbhsans.txt`) |

`open`, `stack`, `split` and `page` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

The pages use the first 11 seconds (328 frames). To use more, raise `NF` in `vb.js`. `F0` in each page sets where in your footage it starts.
