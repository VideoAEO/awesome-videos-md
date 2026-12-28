# Kit

| File | What it is |
|------|------------|
| `dc.js` | Every move on one 1080x1920 canvas. The numbers are in `T` and `MEET`, the years in `Y0` and `Y1`, scene lengths in `TIME`, words in each scene |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Barlow and Newsreader (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 7 seconds (172 frames), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 kit/face/%04d.jpg
for m in ask draw band split spot mid cross close end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test cross:145`. In `dc.js`, `cx` in `face()` is where your face sits across the frame (0 to 1), and the first number each scene passes to it is the frame it starts on. If your break is not in 2019, change the years inside `gap`, `pageOne` and `cross` too.
