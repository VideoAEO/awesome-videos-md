# Kit

Every move is drawn by `lc.js`. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `lc.js` | The big words, colour blocks, cards, strips, tints and presenter crops, then one entry per move in `MOVES`. Words and timings are easy to find there |
| `lc.html` | The page that loads it |
| `cap.py` | Films one move: `python3 cap.py title out/title`. Moves: words, slats, title, tint, rule, hold, close. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the moves: `python3 assemble.py out film` |
| `blender/scenes.py` | The four scenes: `python scenes.py pencils out 20 2112 64` renders frame 20 at 2112 px wide |
| `scenes/` | Our finished stills, and the frames of the falling page |
| `Archivo.ttf`, `LibreFranklin.ttf` | The fonts (Open Font License, texts in `*-OFL.txt`) |

`words`, `slats`, `title`, `rule`, `hold` and `close` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`loadFace` in `lc.js` stops at frame 480 (16 seconds). Raise that number to match your footage. To re-render the falling page only:

```
LOCK=48 CROP=.26,.76,0,.44 python scenes.py stack page 6-62 2112 20
```
