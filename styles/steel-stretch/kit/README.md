# Kit

| File | What it is |
|------|------------|
| `grinder.py` | Blender: builds and lights our made-up product, and renders its three shots (`turn`, `macro`, `tilt`). Swap the shapes for your product and keep the lights and cameras |
| `renderall.sh` | The three render commands we used |
| `steel.py` | Everything else: the stretching words, the steel light, the letter roll, the lit drawing, the dial, the tunnel, the wall of facts and the close. One function per scene |
| `assemble.py` | Runs every scene, then makes a loop per move and the joined film with music |
| `fonts/` | Roboto Flex and Roboto Mono (Open Font License) |

Render it (BLENDER_PY is the Python that has `bpy`):

```
$BLENDER_PY grinder.py turn  t/turn  0 0 60 24     # quick look: one frame at 60 % size
$BLENDER_PY grinder.py turn  r/turn  0 71 85 28    # full turn, clear background
$BLENDER_PY grinder.py macro r/macro 0 71 100 28   # close-up flight
$BLENDER_PY grinder.py tilt  r/tilt  0 47 100 32   # top view to front
python3 steel.py stretch sheet.jpg 0.3 1.2 2.6     # a sheet of stills of one scene
python3 assemble.py ../sounds/music.ogg out        # loops and film
```

The most useful pieces to reuse are `word()`, which stretches any word to fill a box exactly, and `steel()`, which lights it.
