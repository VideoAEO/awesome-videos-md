# Kit

| File | What it is |
|------|------------|
| `pt.js` | Every move on one 1080x1920 canvas. The chart numbers are in `TOT` and `URG`, the months in `MON`, the contract in `DOCL`, scene lengths in `TIME`, tags and captions in each scene |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Libre Franklin, Source Serif 4 and Besley (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 10 seconds (245 frames), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 kit/face/%04d.jpg
for m in tags title law tree bars drain quote close end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test tree:185`. In `pt.js`, `cx` in `face()` is where your face sits across the frame (0 to 1), and the first number each scene passes to it is the frame it starts on. If your change is not in the fourth bar, change `R0`.
