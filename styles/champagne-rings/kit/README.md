# Kit

Everything is Python. The shots render in Blender's Python module, the join runs in normal Python.

| File | What it is |
|------|------------|
| `model.py` | The product, built from code: body, dial, turned ring, switch and keys, and the metals |
| `stage.py` | Camera with real depth of field, soft lights with feathered edges, the glowing backdrop, render settings |
| `shots.py` | The seven shots: where the camera and each light are at any time |
| `finish.py` | The white flash, the words, a touch of grain, the music, one loop per move and the joined film |

Render it (BLENDER_PY is the Python that has `bpy`):

```
$BLENDER_PY shots.py still collar 640 0.6 1.4 2.4     # test frames at 0.6, 1.4 and 2.4 s
for s in collar edge rack first floaty swap white; do $BLENDER_PY shots.py film $s 26; done
python3 finish.py frames ../sounds/music.ogg fonts out
```

`finish.py` expects `Manrope-500.ttf` and `Manrope-600.ttf` in the fonts folder. Frames that already exist are skipped, so a stopped render carries on where it left off.

To use your own product, replace `build()` in `model.py`. Keep it lying flat, about 8 to 10 units across, with its top at `TOP`, and the lights will fit.
