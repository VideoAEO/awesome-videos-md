# Kit

Everything is Python. The scenes run in Blender's Python module, the rest in normal Python. Put this folder in a working folder (called WORK below) as `WORK/k/`, but keep `film.py`, `mist.py`, `draw_all.py`, `palettes.py`, the three `.sh` files in `WORK/` itself. Set `WORK` in your shell first: `export WORK=$PWD`.

| File | What it is |
|------|------------|
| `core.py` | Shapes, materials, camera paths, and the two ways to render: `real` (lifelike) and `data` (position, direction and part number per pixel) |
| `lens.py`, `board.py`, `wheel.py`, `valley.py`, `loop.py` | The five scenes. Each has a small `_path.py` beside it with its camera and timing |
| `page_shapes.py` | Gears, shell, twisted glass ring, text |
| `erode.py`, `noise.py`, `terrain.py` | Make the mountains for the valley. Run `terrain.py` once |
| `ink.py` | Turns a data frame into a two-ink drawing |
| `palettes.py` | Ink pairs and extra lines for each scene |
| `draw_all.py` | Draws every data frame as soon as it is finished, then deletes the big data file |
| `mist.py` | Moving mist for the valley |
| `film.py` | The change between drawn and real, the words, and the joined film |
| `data.sh`, `real.sh`, `assemble.sh` | The render lists, then the loops, stills and music |

```
export WORK=$PWD
mkdir -p tex fonts fr && cp ../sounds/music.ogg .  # music.ogg from this style's sounds/ folder
python3 k/terrain.py tex                         # once
$BLENDER_PY k/wheel.py data look 0 240 24 .4   # quick look at one scene: mode, folder, first, last, step, size, samples
bash data.sh & python3 draw_all.py 0 1 & bash real.sh; wait
python3 film.py film.mp4 && bash assemble.sh
```

Put `AS-500.ttf`, `AS-600.ttf` and `AS-700.ttf` (Albert Sans) in `WORK/fonts/`. BLENDER_PY is the Python that has `bpy`.
