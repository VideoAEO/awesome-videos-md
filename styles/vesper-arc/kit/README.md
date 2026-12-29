# Kit

| File | What it is |
|------|------------|
| `arcs.js` | Draws the arcs with WebGL: the made-up data (`makeData`), the colours, the ring, the split, the fall and the glow |
| `scene.js` | The film: one timeline, no cuts. `K` at the top holds every camera move and brightness as [seconds, value] |
| `index.html` | The page that loads both |
| `cap.py` | Films it frame by frame in Chrome, 30 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Cinzel and Cormorant Garamond (Open Font License, texts included) |

Run from the folder that holds `kit/`:

```
python3 kit/cap.py frames 0 1620
bash kit/as.sh frames out
```

To see single moments only, give seconds: `python3 kit/cap.py test at 14.4 27.8 34.2`. To go faster, run four copies at once: `cap.py frames 0 1620 4`, `cap.py frames 1 1620 4` and so on.
