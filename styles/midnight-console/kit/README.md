# Kit

Everything is Python. The 3D shots run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `boardtex.py` | Draws the circuit-board and chip textures into `../tex/` |
| `lib.py` | Blender helpers (materials, rounded shapes, lights, camera, render loop) and the made-up projector, `device()` |
| `shots_product.py` | The outside: `iris`, `reveal`, `vent`, `edge`, `lid`, `front` |
| `shots_inside.py` | The inside: `explode`, `fly`, and the big stills the x-ray and heat map are drawn from |
| `comp.py` | Everything on top: terminal type, block glitches, x-ray, heat map, chip, end mark |
| `assemble.py` | Encodes a loop per move and the joined film with music and effects |
| `fonts/` | Kode Mono Medium (Open Font License) |

Render it (BLENDER_PY is the Python that has `bpy`). Run from inside this folder:

```
mkdir -p ../tex ../out
$BLENDER_PY shots_product.py edge 10,40 ../out/test 24 50      # quick look: two frames at half size
python3 boardtex.py
for s in body fan chip; do $BLENDER_PY shots_inside.py still $s ../out/st 24; done
$BLENDER_PY shots_product.py iris   0:150 ../out/frames/iris 14 80
$BLENDER_PY shots_inside.py  explode 0:84 ../out/frames/explode 16 100
$BLENDER_PY shots_inside.py  fly    0:126 ../out/frames/fly 14 80
$BLENDER_PY shots_product.py reveal 0:57  ../out/frames/reveal 18 100
$BLENDER_PY shots_product.py vent   0:48  ../out/frames/vent 18 90
$BLENDER_PY shots_product.py edge   0:66  ../out/frames/edge 16 90
$BLENDER_PY shots_product.py lid    0:66  ../out/frames/lid 16 100
$BLENDER_PY shots_product.py front  0:165 ../out/frames/front 18 100
for m in boot xray flight heat edges close; do python3 comp.py $m ../out/comp/$m; done
python3 assemble.py ../out/comp ../sounds ../out/final
```

The numbers after the folder are samples and size in percent. Shots that are already rendered are skipped, so you can stop and start again.

To use your own product, replace `device()` and `insides()` in `lib.py` and `shots_inside.py`, and the words in `comp.py`.
