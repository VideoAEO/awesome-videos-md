# Kit

Every drawing is a full 3D scene, built from scratch for that moment, so every render comes out the same.

| File | What it is |
|------|------------|
| `clay.py` | The clay: turns a flat shape into a rounded piece, the slab, the light and the camera |
| `cast.py` | The characters and props: sloth, Dozer, Jitter, armchair, mug, eyes, mouths |
| `scenes.py` | The clay scenes. `python scenes.py sip t 1 0,20,44` renders small tests, `python scenes.py sip f` renders the whole scene |
| `night.py` | The real-looking bedroom. `python night.py f` |
| `assemble.py` | Joins the drawings into loops and one film: `python assemble.py f out ../sounds/music.ogg` |
| `fonts/` | Fredoka, free on Google Fonts |

Scenes: `sip`, `dive`, `pile`, `split`, `seats`, `crash`, `end`, plus `night`. Drawings land in `f/<scene>/` (or `t/<scene>/` for tests), 12 for each second of film.
