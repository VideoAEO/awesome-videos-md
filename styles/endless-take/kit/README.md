# Kit

Everything is Python. The 3D scenes run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `noise.py` | Fast noise used by every scene |
| `planet_tex.py` | Bakes the made-up planet: land, sea, clouds and city lights |
| `planet.py`, `mesh.py` | Draw the planet, its air, the sun, the stars and the triangle mesh from any camera |
| `cloud.py` | The flight through cloud |
| `space.py` | Scene 1: sunrise orbit, the mesh edge, the start of the dive |
| `terrain.py`, `ground_tex.py` | Make the valley: eroded mountains, a lake, ground colours and tree positions |
| `path.py` | The one camera path, the turbines and the balloon's place |
| `valley.py` | Blender: renders the valley in one of four modes: `real`, `wire`, `paper`, `blocks` |
| `balloon.py`, `toy.py` | The balloon in every look, the brick burst, and the paper and brick worlds |
| `exr.py`, `grade.py` | Read Blender's frames and add haze, high cloud and sun glow |
| `words.py` | Easing, captions and the prompt bar |
| `valley_film.py` | Scene 2: cloud break, twin sweep, labels, prompts, look changes, burst |
| `close.py` | Scene 3: bricks to app window, the button press, tiles to city lights, the logo |
| `assemble.py` | Encodes a loop per move and the joined film with music and effects |

Render it (BLENDER_PY is the Python that has `bpy`):

```
mkdir -p tex r f
python3 planet_tex.py; python3 terrain.py; python3 ground_tex.py
RX=480 RY=270 SAMP=6 $BLENDER_PY valley.py -- real r/test 0 240 24          # quick look along the path
SAMP=8  $BLENDER_PY valley.py -- wire   r/wire   72 192 1
SAMP=10 $BLENDER_PY valley.py -- paper  r/paper  234 300 1
SAMP=10 $BLENDER_PY valley.py -- blocks r/blocks 286 384 1
SAMP=8  $BLENDER_PY valley.py -- real   r/real   178 246 1
SAMP=8  $BLENDER_PY valley.py -- real   r/real   -26 92 1
python3 space.py 0 253 1 f/a; python3 valley_film.py 254 661 1 f/a; python3 close.py 662 856 1 f/a
python3 assemble.py f/a ../sounds out
```

The scripts look for `tex/` and `r/` one folder above themselves: put the kit files in a folder such as `tools/` and run them from its parent. Inter is expected in `/usr/share/fonts/opentype/inter/`; change `INT` in `words.py` if yours is elsewhere.
