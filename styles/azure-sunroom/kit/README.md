# Kit

| File | What it is |
|------|------------|
| `textures.py` | Draws the blurred garden and the wooden floor used by the 3D room |
| `ride.py` | Blender: the sunny room, the toy cable car with the logo, the glowing cable and four camera shots (`climb`, `close`, `down`, `home`) |
| `film.html` | The whole film in one page. `render(t)` draws the moment `t` seconds in, and shows the ride frames from `out/` |
| `common.js` | Easing helpers |
| `cap.py` | Films the page frame by frame |
| `assemble.py` | Cuts the clips and joins the film with its music |

From inside this folder (BLENDER_PY is the Python that has `bpy`):

```
python3 textures.py
$BLENDER_PY ride.py close out/test 40 50                  # one test frame at half size
for s in climb close down home; do $BLENDER_PY ride.py $s out/$s "" 75; done
python3 cap.py out/film 0 858
python3 assemble.py out/film ../sounds/music.ogg out/final
```

`75` is the size in percent (100 is 1280x720). The room is soft on purpose, so 75 is enough. A stopped render carries on where it left off.
