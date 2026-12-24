# Kit

| File | What it is |
|------|------------|
| `base.py` | Blender helpers: render settings, materials, lights, camera, easing |
| `penguin.py` | The penguin: body, feathers, bill, feet, flippers, and a pose function (lean, head turn, flippers, steps) |
| `hall.py` | The museum hall, the block number (`seven()` holds its shape) and the picture frames |
| `art.py` | Paints the pictures on the walls: small scenes with the penguin, then a brush filter |
| `art/` | The finished pictures, ready to hang |
| `config.py` | Size, shot lengths, the hit, the line and the name: the numbers the other files share |
| `shots.py` | The five shots, each a function of time |
| `comp.py` | Colour, dust, the words, the pixel icon |
| `assemble.py` | Joins the shots, mixes the sound, makes the loops and stills |
| `fonts/` | Hanken Grotesk, with its Open Font License file |

Run it with a Python that has `bpy`, `numpy`, `scipy` and `pillow`, from inside this folder:

```
PCT=50 python shots.py topple /tmp/test 0 60 10 4          # quick look: every tenth frame, half size, 4 samples
python shots.py arrive renders/arrive 0 95 1 5
python shots.py lookup renders/lookup 0 70 1 5
python shots.py nudge  renders/nudge  0 66 1 5
python shots.py lean   renders/lean   0 64 1 5
python shots.py topple renders/topple 0 240 1 5
python comp.py renders frames
python assemble.py frames ../sounds out
```

Our four-core computer needed 9 to 15 seconds a frame at 1280x720 with 5 samples. Frames that already exist are skipped, so a stopped render carries on where it left off. In the last shot, once the room is still, only the patch around the penguin is rendered again.
