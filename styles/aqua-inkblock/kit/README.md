# Kit

| File | What it is |
|------|------------|
| `ai.js` | Every move on one 1920x1080 canvas. Scene lengths are in `BASE`, extra reading time in `HOLD`, the order of the film in `CUT`, colours at the top |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 30 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Libre Franklin (Open Font License, text included) |

Run from the folder that holds `kit/`:

```
pip install playwright
for m in line pop depth route key crowd count film; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test pop:100`. `cap.py` looks for Chrome at `/usr/bin/google-chrome`. On a Mac, change that to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
