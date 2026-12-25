# Kit

| File | What it is |
|------|------------|
| `cr.js` | Every move on one canvas: words, prints, doodle, film look and film burn. `HERE` at the end holds each move's length, words and timings |
| `film.html` | The page that loads it |
| `cap.py` | Films a move frame by frame in Chrome, 1920x1080, 25 fps |
| `matte.py` | Cuts the presenter out of each frame and tracks the top of the head for the doodle |
| `hall.py`, `tex.py` | The theatre, ticket counter and coat hook, built in Blender |
| `assemble.py` | A loop per move, key frames and the joined film |
| `abril.ttf` | Abril Fatface (Open Font License) |

We don't include our presenter footage. Put yours next to `kit/` like this, and run everything from the folder that holds `kit/`:

```
mkdir -p face model
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 -start_number 0 face/%04d.jpg     # 1920x1080
curl -L -o model/rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
python3 kit/matte.py 90 232                                            # first and last frame that need a cut-out
python3 kit/tex.py
for s in seats stage counter full; do BLENDER_PY kit/hall.py $s r3d/$s 14 75; done
BLENDER_PY kit/hall.py hooks r3d/hooks 48 100
for m in behind punch pinned list burn crown close; do python3 kit/cap.py fr $m; done
python3 kit/assemble.py fr out
```

BLENDER_PY is a Python that has `bpy` (`pip install bpy`). `HX, HY` in `cr.js` is where the middle of your face sits in the frame, in pixels. Change it first, or the crops will miss.
