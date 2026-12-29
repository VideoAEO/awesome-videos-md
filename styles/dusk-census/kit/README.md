# Kit

| File | What it is |
|------|------------|
| `dc.js` | Every scene on one 1920x1080 canvas. The people are drawn in `person()` from the poses in `POSE`, the customers are made in `INIT0()`, scene lengths are in `LEN` |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 24 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Schibsted Grotesk, Inter and Pixelify Sans (Open Font License, texts included) |

Run from this folder:

```
for m in open out fill dark sort line rings stairs home end; do python3 cap.py frames $m; done
bash as.sh frames out
```

To see a few frames only: `python3 cap.py test sort:60,150`. `cap.py` looks for Chrome at `/usr/bin/google-chrome`, so change that path on a Mac. The numbers in `as.sh` are frame numbers, so change them if you change `LEN`.

The numbers in the charts are typed in each scene. If you change `need` or the group sizes in `INIT0()`, change them there too.
