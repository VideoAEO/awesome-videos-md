# Kit

| File | What it is |
|------|------------|
| `vf.js` | Every move on one 1080x1920 canvas. Scene lengths are in `TIME`, words and timings in each scene (`D`), icons in `SVG`, palm positions in `HAND` |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Instrument Serif, Newsreader and Gupter (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 15 seconds (380 frames), numbered from 0000, then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -start_number 0 -q:v 2 kit/face/%04d.jpg
for m in title flow carry tray weigh close end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test flow:118`. Set `NFACE` in `vf.js` to your number of frames. In `face()`, `x` and `y` are the left and top of the crop in your footage and `z` is the zoom. The number each scene passes to it is the frame it starts on. `HAND` fits our footage only: change it for yours, or drop the `carry` scene.
