# Kit

Everything is Python. The 3D scenes run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `tex.py` | Draws the circuit board's traces, pads and tiny printing |
| `puck.py` | The object: every part as real geometry, each hanging from its own handle so shots can move it |
| `studio.py`, `stage.py` | Camera, soft lamps, render settings, and the teal stage |
| `shots.py` | Every 3D shot: `rim`, `turn`, `whip`, `burst`, `coil`, `pins`, `cell`, `seat`, `front`, `push`, and `away` (a spare pull-back that our film doesn't use) |
| `ocean.py` | The open sea behind the gold window |
| `film.py` | Words, gold shapes, word roll and logo, laid over the 3D frames |
| `assemble.py` | A loop per move, key frames, and the joined film with music |

Render it (BLENDER_PY is the Python that has `bpy`; put the kit in a folder such as `kit/` and run from its parent):

```
mkdir -p tex fr fonts && python3 kit/tex.py tex
$BLENDER_PY kit/shots.py turn look/turn --tex tex --every 9 --scale .3 --samples 12     # quick look at one shot
for s in rim turn whip burst coil pins cell seat front push; do $BLENDER_PY kit/shots.py $s fr/$s --tex tex; done
$BLENDER_PY kit/ocean.py fr/ocean
python3 kit/film.py fr film
python3 kit/assemble.py film fr sounds/music.ogg out
```

`film.py` wants `OpenSans-400.ttf`, `-500`, `-600` and `-700` in `fonts/` beside the kit folder. `puck.py` reads Inter from `/usr/share/fonts/opentype/inter/`: change the path in `label()` and in `tex.py` if yours is elsewhere.
