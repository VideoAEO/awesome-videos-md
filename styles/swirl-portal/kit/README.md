# Kit

The 3D scenes run in Blender's Python module, the rest in normal Python and a web page.

| File | What it is |
|------|------------|
| `lib3.py` | Shared Blender helpers: materials, lights, shapes, render settings |
| `house.py` | The coast and lighthouse in one locked camera, with a look per run: `real`, `snow`, `paper`, `neon`, `clay`, `ink` |
| `ink.py` | Turns the `ink` render's depth, edges and light into a pen drawing |
| `plane.py` | The paper plane: `cut` for the cut-out, `world` for the flight over the dunes. Also writes `path.json`, the line that both follow |
| `chair.py` | The armchair and its five materials |
| `match.py` | The six round things and the lens that shuts (`iris`) |
| `imgs.py` | Makes the small pictures for the tiles and the drum from finished frames |
| `film.html` | Tiles, words, drum, name and smear. `render(f)` draws one frame |
| `shoot.py` | Films `film.html` frame by frame in Chrome |
| `lens.py` | The glass window |
| `assemble.py` | A loop per move, key frames, and the joined film with music |

`film.html` reads finished 3D frames from `../fr/` and pictures from `img/`, so keep the kit in a folder next to `fr/`, and put `Figtree-400.ttf`, `-500` and `-600` in `kit/fonts/`. BLENDER_PY is the Python that has `bpy`. The numbers are the first frame, the frame to stop before, the output folder, the samples and the size in percent. `STEP=9` renders every ninth frame.

Everything here is set up for 1280x720. For another size, change the two numbers in `reset()` in `lib3.py`, the page size in `film.html` and `shoot.py`, and `W,H` in `lens.py`, and scale the pixel sizes by the same amount. For a tall or square video, also move the camera back in `house.py`, `plane.py` and `chair.py`.

```
# 3D frames (start small: STEP=9 and size 30 to check the moves)
$BLENDER_PY kit/house.py real 0 81 fr/real 22
$BLENDER_PY kit/house.py snow 81 108 fr/snow 20
STEP=3 $BLENDER_PY kit/house.py paper 108 135 fr/paper 40
$BLENDER_PY kit/house.py neon 135 162 fr/neon 24
STEP=3 $BLENDER_PY kit/house.py clay 162 189 fr/clay 40
STEP=3 $BLENDER_PY kit/house.py ink 189 225 fr/ink 24
for f in fr/ink/*.exr; do n=$(basename $f .exr); python3 kit/ink.py $f fr/ink/$n.png $((10#$n)) $((10#$n)); done
$BLENDER_PY kit/plane.py cut 0 1 fr/plane 64 100
$BLENDER_PY kit/plane.py world 0 63 fr/plane 16 100
i=0; for m in velvet cardboard balloon china disco; do $BLENDER_PY kit/chair.py $m $((i*27)) $((i*27+27)) fr/chair 12 100; i=$((i+1)); done
for m in dahlia succulent stairs turbine umbrella basket; do $BLENDER_PY kit/match.py $m fr/m/$m.png 40 80; done
$BLENDER_PY kit/match.py iris fr/iris 16 100 0 48

# tiles, page, glass window, film
mkdir -p kit/img && python3 kit/imgs.py
python3 kit/shoot.py film 0 135
python3 kit/shoot.py stage 135 180
python3 kit/lens.py stage fr/real film 135
python3 kit/shoot.py film 180 900
python3 kit/assemble.py film sounds/music.ogg out
```
