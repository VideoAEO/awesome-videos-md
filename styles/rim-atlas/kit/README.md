# Kit

Everything is Python. The 3D worlds run in Blender's Python module, the rest in normal Python.

| File | What it is |
|------|------------|
| `noise.py` | Noise, colour ramps and cell patterns used by every world |
| `rim.py` | The one 3D stage: the ball, the camera, lights and materials. Change the curve here |
| `plates3d.py` | Thirteen 3D worlds, one function each: dune, moss, honey, yarn, coral, kintsugi, lava, scales, mosaic, crystal, marble, knit, pappus |
| `flat.py` | Nine flat worlds on the same curve: planet, citrus, vinyl, glass, rings, contour, halftone, chalk, wash |
| `film.py` | Grounds, the bent word, the cut list and the ending |
| `assemble.py` | Cuts the loops for each move, joins the film and adds the music |

Render it (BLENDER_PY is the Python that has `bpy`, SciPy and Pillow):

```
mkdir -p ../pl ../t ../out
$BLENDER_PY plates3d.py dune ../t/dune.png 640 24        # quick draft of one world
for p in dune moss honey yarn coral kintsugi lava scales mosaic crystal marble knit pappus; do $BLENDER_PY plates3d.py $p ../pl/$p.png 2112 72; done
for p in citrus vinyl glass rings contour halftone chalk wash; do python3 flat.py $p ../pl/$p.png 2112; done
python3 film.py stills 0 5.3 12                         # check a few moments
python3 film.py part 0 1                                # the picture, all of it
python3 assemble.py ../sounds/music.ogg
```

If you change the ball in `rim.py`, measure the new curve and put its top and radius in `flat.py` (`AP` and `RC`), so the flat worlds match. The font is expected at `~/.fonts/SourceSerif4.ttf`; change `FONT` in `film.py` if yours is elsewhere.
