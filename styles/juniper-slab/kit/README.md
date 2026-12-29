# Kit

| File | What it is |
|------|------------|
| `js.js` | Every move on one 1080x1920 canvas. Scene lengths are in `TIME`, motion blur windows in `FAST`, the words inside each scene in `D`, the slab in `slab`, the character in `octo`, the lens in `lens` |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Vollkorn and Instrument Sans (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 10 seconds (240 frames), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 kit/face/%04d.jpg
for m in grab stack unroll ask say pack fork end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test pack:60`. A whole scene takes 2 to 5 minutes, most of it motion blur, so run a few scenes at once. In `js.js`, `fr` is the footage frame each speaker scene starts on.
