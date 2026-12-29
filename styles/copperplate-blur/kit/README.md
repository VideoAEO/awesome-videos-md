# Kit

| File | What it is |
|------|------------|
| `film.js` | Every scene on one 1920x1080 canvas. Scene lengths are in `SC` at the bottom, guests in `G`, birds in `BR` |
| `film.html` | The page that loads it |
| `cap.py` | Films it frame by frame in Chrome, 30 fps, with four browsers at once |
| `as.sh` | Joins the frames into the film and one loop per move |
| `prep.py` | Turns a scan into black ink on clear. Put scans in `eng/raw/`, add a name for each to `M`, and list edges to fade in `EDGE` |
| `paper.py`, `plate.py` | Draw the paper, the black page, and the hill plate with its red line |
| `tex/` | Our finished paper, plate and nine engravings, so the film runs right away |
| `fonts/` | Source Serif 4 and Hanken Grotesk (Open Font License, texts included) |

Run it from this folder:

```
python3 cap.py frames          # the whole film
python3 cap.py test 15.0       # one moment, at 15 seconds
bash as.sh frames out
```

`cap.py` looks for Chrome at `/usr/bin/google-chrome`. Change `executable_path` if yours is somewhere else. After you change `plate.py`, run `python3 plate.py tex && echo "window.ROUTE=$(cat tex/route.json)" > tex/route.js`.

The engravings are from The American Cyclopædia (1870s), in the public domain, from Wikimedia Commons.
