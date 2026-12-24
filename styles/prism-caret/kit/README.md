# Kit

Every scene is one web page. It defines `DUR` (seconds) and `render(t)`, which draws that exact moment. Timings sit in `T` at the top.

| File | What it is |
|------|------------|
| `caret.html` | The cursor, the four lights, the typed line |
| `pill.html` | The ask box, the wide lens, the phone |
| `dial.html` | The dial and the solid letters (three.js) |
| `reveal.html` | Lights off, glowing layers, the page filling in |
| `dots.html` | The dot planet and the tunnel |
| `skies.html` | The swelling line and the picture race |
| `close.html` | The last line and the made-up logo |
| `pc.css`, `pc.js` | The stage, the four colours, the typing and the light that runs round a box |
| `skies.py` | Paints the eight sky pictures into `sky/` |
| `cap.py` | Films a scene at 1920x1080, with motion blur where the page asks for it |
| `lib/`, `fonts/` | three.js and opentype.js (MIT), Figtree (Open Font License) |

```
python3 skies.py all                          # once
python3 cap.py caret stills 40,98             # test frames 40 and 98
for s in caret pill dial reveal dots skies close; do python3 cap.py $s frames/$s; done
```

Then join `frames/*/*.jpg` in that order with ffmpeg at 30 fps and add `../sounds/music.ogg`. `cap.py` expects Chrome at `/usr/bin/google-chrome`; on a Mac, change that path to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.

To change the colours, edit `P` at the top of `pc.js` and the two blues in `pc.css`.
