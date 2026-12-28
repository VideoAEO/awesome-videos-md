# Kit

Everything is drawn on one canvas. `render(name, t)` draws second `t` of a scene exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `tw.js` | The engine: glass cards, tiny cards, walls, captions, the big number |
| `scenes.js` | One block per scene: face, split, night, open, wall, rows, end. Words and timings are inside each block |
| `page.html` | Loads the fonts and both scripts |
| `cap.py` | Films the scenes: `python3 cap.py all`, or stills: `python3 cap.py stills wall:3 open:4 out.jpg` |
| `assemble.py` | Joins the scenes and makes the loops: `python3 assemble.py` |
| `fonts/` | Montserrat, Inter and Outfit (Open Font License, https://openfontlicense.org) |

`cap.py` expects Google Chrome at `/usr/bin/google-chrome`. Change that path near the top if yours is somewhere else. Frames go to `../frames` and films to `../out`.

Put your presenter footage in `../face/` as frames at 30 fps first (the example needs 12 seconds):

```
mkdir -p ../face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920 -q:v 2 ../face/%04d.jpg
```

No presenter? Take `face1` and `face2` out of `ORDER` in both `scenes.js` and `assemble.py`, along with the files made from them.
