# Kit

Everything is Python. The product shots run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `sky.py` | The 3D clouds: piles up cloud shapes, then draws them with sunlight. No photos |
| `skyfilm.py` | The opening flight, the sky printed on the product, the soft background clouds and the cloud bank at the end |
| `product.py` | Blender: the speaker, its materials and light, and the landing, turn, dial and edge shots |
| `film_shots.py` | Blender: the water, the see-through cells and the closing shot |
| `film.py` | Puts the sky behind each shot, adds glow, flashes, rain and the name, and joins everything on the beat |
| `assemble.py` | Encodes a loop per move and the joined film with music and the splash |

Render it from this folder (BLENDER_PY is the Python that has `bpy`; `PCT=25 SPP=6` gives a quick look):

```
python3 skyfilm.py print print.png; python3 skyfilm.py soft soft.png
python3 skyfilm.py flight f/flight; python3 skyfilm.py bed f/bed
for s in land turn dial edge close; do SPP=18 PCT=100 $BLENDER_PY product.py $s f/$s; done
for s in splash shut; do SPP=26 PCT=75 $BLENDER_PY product.py $s f/$s; done
SPP=44 PCT=75 $BLENDER_PY product.py cells f/cells
python3 film.py f film; python3 assemble.py film ../sounds out
```

`print.png` must exist before the Blender shots, because it is the picture on the glass. The Sora font file (Open Font License) is included.
