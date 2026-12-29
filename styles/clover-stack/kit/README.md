# Kit

| File | What it is |
|------|------------|
| `cs.js` | The whole film on one 1920x1080 canvas. Your numbers are at the top, the times of each part are in `T` |
| `index.html` | The page that loads it |
| `cap.py` | Films it frame by frame in Chrome, 30 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `engrave.py` | Draws the objects in `art/` in the engraved look |
| `art/` | Pencil, magnifying glass, balloon, three clouds and the parts of the balance |
| `fonts/` | Montserrat (Open Font License, text included) |

Run from this folder:

```
python3 cap.py frames all
bash as.sh frames out music.mp3
```

To see a few moments only, give the times in seconds: `python3 cap.py test 8.8,24,39`. To render faster, run several at once: `python3 cap.py frames all 0/4`, `1/4`, `2/4` and `3/4`. The numbers in `as.sh` are frame numbers, so change them if you change `T`.

`HOPE`, `GUESS` and `REAL` are lists of 100 heights in blocks. Each must add up to `TOTAL`, with the biggest first.
