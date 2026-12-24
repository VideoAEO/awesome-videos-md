# Kit

The whole film is one web page. `render(t)` in `pp.js` draws the frame at time `t`, and `cap.py` photographs every frame in Chrome.

| File | What it is |
|------|------------|
| `pp.js` | Every scene, with its words, photos and timings. `FILM` near the end is the running order |
| `pp.css`, `pp.html` | Notes, tags and paper, and the filter that breaks up the headlines like real print |
| `cap.py` | Films the page to JPEG frames, four at a time |
| `prep.py` | How we prepared the photos and made the textures. The file paths in it are ours; use it as a pattern |
| `finish.sh` | Joins the frames and the music |
| `img/` | Photos (see its README for sources and the six you need to supply) |
| `tex/`, `fonts/` | Paper textures and free fonts |

```
python3 cap.py film out 1.5,4,8        # three test frames
python3 cap.py film frames             # the whole film
sh finish.sh frames ../sounds/music.ogg film.mp4
```

`cap.py` expects Chrome at `/usr/bin/google-chrome`. On a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.

To change the timing to new music, set `BT` in `pp.js` to the length of one beat in seconds.
