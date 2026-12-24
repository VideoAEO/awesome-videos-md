# Kit

Everything is Python. The 3D scenes run in Blender's Python module, the rest in the same Python.

| File | What it is |
|------|------------|
| `die.py` | Draws the four engraved chip pieces and the relief for the clear body |
| `sky.py` | The sky and mist backdrops |
| `screens.py` | Three made-up product screens |
| `frost.py` | The branching growth used for the case and the skin |
| `lib.py` | Blender parts: materials, clear plastic, the chip, the sampler, lights and camera |
| `scenes.py` | Blender shots: `launch`, `inside` (glass or solid), `pose`, `dawn` |
| `fx.py` | Light, words and the moving sky |
| `flat.py` | Shots drawn without Blender: `fuse`, `spot`, `shell` |
| `shots.py` | Adds light, lines and words over the Blender frames |
| `assemble.py` | Encodes a loop per move and the joined film with music |

Render it from this folder (BLENDER_PY is a Python 3.13 that has `bpy`, `numpy`, `scipy`, `opencv-python-headless` and `pillow`). Put Barlow Bold, SemiBold, Medium and Regular in `fonts/` first.

```
mkdir -p tex fr cp
$BLENDER_PY die.py; $BLENDER_PY sky.py; $BLENDER_PY screens.py; $BLENDER_PY frost.py
$BLENDER_PY scenes.py launch - fr/launch 0 119
SPP=16 $BLENDER_PY scenes.py inside glass fr/glass 0 118 2      # every second frame; shots.py fills the gaps
$BLENDER_PY scenes.py inside solid fr/solid 82 166 2
$BLENDER_PY scenes.py pose - fr/pose 0 158
$BLENDER_PY scenes.py dawn - fr/dawn 0 128 2
for s in fuse spot shell; do $BLENDER_PY flat.py $s; done
for s in launch inside pose dawn; do $BLENDER_PY shots.py $s; done
$BLENDER_PY assemble.py ../sounds out
```

To look at one frame, give the two shot scripts a frame number, for example `flat.py shell 46`.
