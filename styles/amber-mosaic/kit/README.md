# Kit

| File | What it is |
|------|------------|
| `mill.py` | Blender: builds and lights our made-up weaving mill and renders its five shots (`vats`, `cones`, `loom`, `spindles`, `cloth`). Swap in your own place, or skip it and use your own clips |
| `mosaic.py` | Everything else: the pattern, the window, the patch, the smear, the big blocks, the word tags, the icons, the wires, the name and the close. One function per scene |
| `fill.sh` | Makes the frames between every second Blender frame |
| `assemble.py` | Runs every scene, then makes a loop per move and the joined silent film |
| `fonts/` | Arimo and JetBrains Mono (Open Font License) |

Render it (BLENDER_PY is the Python that has `bpy`):

```
RW=960 SPP=8 $BLENDER_PY mill.py loom t/loom 1            # quick look: one frame
RW=1152 SPP=10 $BLENDER_PY mill.py loom r/loom 0:66:2     # every second frame
sh fill.sh r/loom full/loom                               # makes the frames between them
MILL=full python3 mosaic.py film sheet.jpg 0.3 1.2 2.6    # a sheet of stills of one scene
MILL=full python3 assemble.py out                            # loops and film
```

Do the same for the other four shots (`cones` starts at frame 4: `sh fill.sh r/cones full/cones 4`). `mosaic.py` wants one numbered PNG for every frame: `full/loom/000.png`, `001.png` and so on. `fill.sh` works well on slow camera moves. Fast machinery tears, so we rendered every frame of the loom (`0:66`, then copy the folder). To use your own clip: `ffmpeg -i clip.mp4 -vf fps=30,scale=1920:1080 -start_number 0 full/loom/%03d.png`.

The most useful pieces to reuse are `smear()`, `patch()` and `chunk()`, which break any picture into blocks, and `art()`, which draws a pixel icon from text and moves its pixels one by one.
