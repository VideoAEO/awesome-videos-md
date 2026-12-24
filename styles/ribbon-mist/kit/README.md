# Kit

Everything is Python. The 3D shots run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `shape.py` | The car as one smooth shape: long rounded volumes blended together, meshed, then snapped to the exact surface |
| `masks.py` | Flat drawings of the panel lines, lamps and black parts, projected on to the shape |
| `car.py` | Blender: builds the car, its wheels, paint, glass and lights, plus lights and camera helpers |
| `stage.py` | Blender: the horizon glow, the dark floor that melts into it, and the track with teal streaks |
| `shots.py` | Blender: all ten shots, with their timings |
| `ribbon.py` | The dust that gathers into ribbons over the shape |
| `type.py` | The dial, the name in the sky and the closing mark |
| `post.py` | Glow, colour, vignette and grain |
| `compose.py` | Joins everything, cuts the music to fit, and makes a loop per move |

Put the files in a folder called `tools/`, with `fonts/` (Michroma-Regular.ttf, and the variable Inter saved as Inter.ttf) and `music/outworld.mp3` (or `../sounds/music.ogg`, with the path changed in `compose.py`) beside it, and run from the parent folder. PY is the Python that has `bpy` and the packages in `../tools.md`.

```
mkdir -p out exr film
$PY tools/shape.py .012 out/car-lo.npz; $PY tools/shape.py .006 out/car.npz; $PY tools/masks.py masks
$PY tools/shots.py lamp out/car-lo.npz test 448 5 ::3        # quick look: small, every third frame
$PY tools/trimfin.py out/car.npz                             # ends the tail fin at the bodywork
for s in lamp outline vent wheel tail unveil side chase front close; do $PY tools/shots.py $s out/car.npz exr 1280 8 ::1; done
$PY tools/ribbon.py film/ribbon 1280 ::1
$PY tools/compose.py frames; $PY tools/compose.py out delivery
```

To use your own product, load your 3D file in `car.py` in place of the car, keep the lamp controls you need, and change the camera points in `shots.py`. For the ribbons, `hull()` in `ribbon.py` needs the outline of your product at each step along its length.
