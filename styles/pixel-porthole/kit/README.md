# Kit

| File | What it is |
|------|------------|
| `recorder.py` | Blender: the made-up recorder, its materials, the pixel window, the studio light and the camera |
| `glyphs.py` | The 17 by 17 pixel pictures: bird, sound meter, moon, dial level |
| `shots.py` | Blender: the eight shots, each a set of functions of time, rendered on a transparent background |
| `comp.py` | The page, the light bloom, the typed captions and the end card |
| `assemble.py` | Joins the shots on the beat, adds the music, and makes the loops and stills |
| `fonts/` | Cutive Mono, Doto and Besley, with their Open Font License files |

Run it with a Python that has `bpy`, `numpy` and `pillow`, from inside this folder:

```
python shots.py window /tmp/test 0 91 45 6                       # quick look: three frames, 6 samples
for s in window dial grille key capsule light thin trio; do python shots.py $s renders/$s; done
for s in window dial grille key capsule light thin trio close; do python comp.py renders frames $s; done
python assemble.py frames ../sounds/music.ogg out
```

Our four-core computer needed about 10 to 20 seconds a frame. To use your own product, replace `build()` in `recorder.py` and keep the names it returns (`root`, `win`, `lamp`, `dial`, `key`), or remove the lines in `shots.py` that move them.
