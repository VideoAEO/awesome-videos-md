# Kit

| File | What it is |
|------|------------|
| `pp.js` | The whole film on one 1080x1920 canvas. One function per scene (`s1` to `s7`), captions in `CAPS`, scene order in `ORDER`, the fast stretches that get blur in `FAST` |
| `film.html` | The page that loads it |
| `cap.py` | Films it frame by frame in Chrome, 25 fps |
| `matte.py`, `prep.py` | Cut the speaker out of each frame |
| `tex.py`, `props.py`, `stick.py` | Print the papers, build the props and rooms in Blender, and give the stickers their crumpled edge |
| `st/`, `r3/`, `tex/` | Our finished props, rooms and papers, so the film runs before you build your own |
| `coast.json` | Coastlines for the globe (Natural Earth, public domain) |
| `as.sh` | A loop per move, key frames and the joined film |
| `fonts/` | Lexend, Instrument Serif and Playfair Display (Open Font License, https://openfontlicense.org) |

We don't include our speaker footage. Put 8 seconds of yours in as below (200 frames, 1920x1080, face in the middle), and run everything inside `kit/`:

```
mkdir -p f/src f/al f/fg
ffmpeg -i you.mp4 -t 8 -vf fps=25 -q:v 2 -start_number 0 f/src/%04d.jpg
curl -L -o rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
python3 matte.py && python3 prep.py
python3 cap.py frames 0 565
bash as.sh frames out ../sounds/music.mp3
```

To make your own prop, add it to `props.py` and run `BLENDER_PY props.py clock 8` for a quick test, or `64` for the final. BLENDER_PY is a Python that has `bpy` (`pip install bpy`). Render the whole set once, then `python3 stick.py` gives the stickers their paper edge. To see one frame only: `python3 cap.py test 183 184`.
