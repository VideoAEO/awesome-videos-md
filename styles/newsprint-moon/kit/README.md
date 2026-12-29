# Kit

| File | What it is |
|------|------------|
| `nm.js` | Every move on one 1080x1920 canvas. Scene lengths are in `TIME`, words in each scene, the circle in `MOON` |
| `index.html` | The page that loads it |
| `tex/` | Our finished pages and pictures, and `pos.js` with the place of every marked word, so the film runs before you make your own |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `page.py`, `ink.py`, `tex.py` | How we made the pages: set the type, spread the ink, add dots, age the photos. They use the folder names from our own machine, so change the paths at the top |
| `blender/` | How we built the shop, the tool wall and the drill |
| `fonts/` | The fonts (Open Font License, texts included. Yellowtail, used in the advert, is under the Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0) |

We don't include our speaker footage. Put yours in `kit/face/`, about 11 seconds (273 frames, 1920x1080, face in the middle), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -frames:v 273 -q:v 2 kit/face/%04d.jpg
for m in ask title moon reel punch dots ad lamps twice close end; do python3 kit/cap.py frames $m; done
bash kit/as.sh frames out
```

To see one frame only: `python3 kit/cap.py test reel:80`. In `nm.js`, 945 in `full()` and `moon()` is where your face sits across the 1920 px frame.
