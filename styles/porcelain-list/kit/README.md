# Kit

| File | What it is |
|------|------------|
| `pl.js` | Every move on one 1080x1920 canvas. The list is in `TITLE` and `ITEMS`, scene lengths in `TIME`, other words in each scene |
| `index.html` | The page that loads it |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `pics/` | The two public domain portraits |
| `fonts/` | DM Serif Text, Newsreader, Source Serif 4 and Inter (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 17 seconds (425 frames), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 kit/face/%04d.jpg
for m in ask blind half two frame quote list frame2 close end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test list:110`. In `pl.js`, `cx` in `face()` is where your face sits across the frame (0 to 1), and the first number each scene passes to it is the frame it starts on. If your pictures have other names, change them in `INIT` and in the scenes `frame`, `quote` and `frame2`.
