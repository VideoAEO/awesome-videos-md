# Kit

Everything is Python. The 3D scenes run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `dev.py` | Blender: the folding product (body, spine, bendy screen, lens), its materials, lights and camera. `Device.fold(angle)` opens it from 0 to 180 |
| `tex.py` | Draws the screen pictures: layered contour maps with a route and labels |
| `field.py`, `grade.py` | Blender: the flower valley and its pull-back, then richer colour |
| `shots.py` | The seven 3D shots, each with a clear background |
| `comp.py` | Puts each shot on the lavender stage with the giant word, the text and the spark |
| `assemble.py` | Cuts on the half beat, one loop per move, and the joined film with music and effects |

Put the kit files in a folder such as `kit/`, with `fonts/Outfit.ttf` (the variable font) and `fonts/Outfit-600.ttf` (one fixed weight, for the engraving) beside that folder. Then, from inside `kit/` (BLENDER_PY is the Python that has `bpy`):

```
python3 tex.py ../out/tex
SPP=9 $BLENDER_PY field.py ../out/field 0-54 && python3 grade.py ../out/field ../out/fieldg
PCT=38 SPP=12 $BLENDER_PY shots.py unfold ../out/test 24,60,100              # quick look at a few frames
for s in word thin unfold lens dive valley pair; do PCT=125 SPP=18 $BLENDER_PY shots.py $s ../out/r/$s; done
python3 comp.py all ../out/r ../out/c
python3 assemble.py ../out/c ../sounds ../out/final
```

`PCT` is the size (100 is 1280x720), `SPP` the quality. To make the fixed weight: `fonttools varLib.instancer Outfit.ttf wght=600 -o Outfit-600.ttf`.
