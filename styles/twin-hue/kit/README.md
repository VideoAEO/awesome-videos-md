# Kit

Everything is Python. The 3D runs in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `product.py` | Builds the made-up projector: body, brushed rail, ridged ring, glass, words set into the metal, both finishes |
| `rig.py` | Stage, soft boxes, camera, plain backdrop colour, key baker and render settings |
| `scenes.py` | The seven scenes: A rail light, B dusk to day, C flip and pair, D three-quarter turn, E lens dive, F name, G end card. In the film they run A B C D F E G |
| `sheet_bg.py` | The backdrop colours on their own, for `comp.py` |
| `comp.py` | Lays the products on the backdrop with smooth edges, adds the end card words, lamp glow and light grain, joins the frames |
| `assemble.py` | Encodes a loop per move and the joined film with music |

Set up (once):

```
python3.13 -m venv bl && bl/bin/pip install bpy numpy pillow fonttools
mkdir -p fonts && cd fonts   # put Manrope[wght].ttf from Google Fonts here as Manrope.ttf
../bl/bin/python -m fontTools.varLib.instancer Manrope.ttf wght=600 -o Manrope-600.ttf
../bl/bin/python -m fontTools.varLib.instancer Manrope.ttf wght=500 -o Manrope-500.ttf
```

Run from the style folder (`kit/`, `fonts/` and `sounds/` sit side by side; frames land in `out/` and `fin/`):

```
bl/bin/python kit/scenes.py B 0.5,1.1,3 50        # three stills of scene B at half size
for s in A B C D E F G; do bl/bin/python kit/scenes.py $s full; done
python3 kit/comp.py ABCDEFG && python3 kit/assemble.py
```

For Full HD, run `export TH_SIZE=1920x1080` first; every script reads it. The default is 1280x720.

To film your own product, import it in place of `product()` and return its root object. Keep it about 2 by 2.9 units so the cameras and lights still fit.
