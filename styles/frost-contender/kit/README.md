# Kit

| File | What it is |
|------|------------|
| `cast.js` | The four characters and the trophy, drawn cell by cell. Change these first |
| `fc.js` | Every page and move on one 1080x1920 canvas. Names in `NAME`, lines in `SAY`, scores in `SCORE`, chart numbers in `DAILY`, scene lengths in `TIME` |
| `index.html` | The page that loads them |
| `footage.py` | Makes the two lower-half scenes in Blender: an inbox on a screen, and envelopes landing on a desk |
| `music.py` | Fits the 31 s track to the film, joined on the beat |
| `cap.py` | Films a scene frame by frame in Chrome, 25 fps |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Libre Caslon Condensed and Fira Sans (Open Font License, texts included) |

We don't include our speaker footage. Put yours in `kit/face/`, about 16 seconds (400 frames), then run from the folder that holds `kit/`:

```
mkdir -p kit/face
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 kit/face/%04d.jpg
python3.13 kit/footage.py A kit/clipA
python3.13 kit/footage.py B kit/clipB
for m in splitA storm roll c1 c2 splitB c3 c4 stat chart score close end; do python3 kit/cap.py frames $m; done
python3 kit/music.py sounds/music.m4a 42.6 bed.m4a
bash kit/as.sh frames out bed.m4a
```

To see one frame only: `python3 kit/cap.py test score:130`. In `fc.js`, `cx` in `face()` is where your face sits across the frame (0 to 1), and `FACEAT` is the footage frame each speaker scene starts on.
