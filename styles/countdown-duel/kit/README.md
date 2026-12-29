# Kit

| File | What it is |
|------|------------|
| `duel.py` | The room, table and two wooden contestants, in Blender (`pip install bpy`). Poses are in `person()`, cameras near the end |
| `all.sh` | Renders every plate, moving part and cut-out the film needs |
| `standa.py` | Makes the picture of contestant one alone |
| `tex/` | Four made-up receipts |
| `duel.js` | Every move on one 1080x1920 canvas. Scene lengths are in `TIME`, words in each scene, panels in `PANELS`, table rows in `ROWS` |
| `index.html`, `cap.py` | The page, and the script that films it in Chrome at 25 fps |
| `matte.py`, `cut.py` | Cut the host out with Robust Video Matting |
| `as.sh` | Makes a loop per move, key frames and the joined film |
| `fonts/` | Anton, Montserrat, Inter and JetBrains Mono (Open Font License) |

We don't include our host footage. Put yours in `kit/face/` (16:9, 1920x1080, about 15 seconds), then:

```
cd kit; mkdir -p face al cut
ffmpeg -i you.mp4 -vf fps=25 -q:v 2 face/%04d.jpg
curl -LO https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx && mv rvm_*.onnx rvm.onnx
python3 matte.py && python3 cut.py
bash all.sh
python3 cap.py frames hook line glass start macro sheet snap up score verdict end
bash as.sh frames out
```

To see one frame only: `python3 cap.py test score:55`. In `duel.js`, `FACE0` is the first host frame each scene uses, and `cx` in `face()` is where your face sits across the frame, in pixels.
