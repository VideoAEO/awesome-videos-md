# Kit

| File | What it is |
|------|------------|
| `ps.js` | The kaleidoscope: three mirrors, picture swaps, the lens, and the words folded by the same mirrors |
| `moves/<move>.html` | One page per scene: `eyepiece`, `mirrorline`, `foldslide`, `beatswap`, `pollenring`, `foldmark`, `endcard`. Timings and words are at the top of each; put your own name and mark in `foldmark` and `endcard` |
| `tex/` | The eight specimen pictures, and `tex/title/`, the frames of the pollen title |
| `specimens/spec.py` | Blender: models and renders the specimens |
| `specimens/recolour.py` | Recolours the renders (feathers, petals, caps, shell, title) to the colours in `tex/`, and saves the others as JPEG |
| `specimens/title.py` | Blender: renders the pollen ring for the title |
| `cap.py` | Films a scene to JPEG frames in headless Chrome |
| `assemble.py` | Joins the scenes and adds the music |
| `fonts/` | Source Serif 4 (Open Font License) |

```
# a quick look: every 10th frame, into its own folder
python3 cap.py mirrorline 3.1333 look/mirrorline 10

# the whole film: seven scenes, 30 frames a second, no graphics card needed
python3 cap.py eyepiece 3.1333 f/eyepiece
python3 cap.py mirrorline 3.1333 f/mirrorline
python3 cap.py foldslide 3.1333 f/foldslide
python3 cap.py beatswap 3.3 f/beatswap
python3 cap.py pollenring 3.4 f/pollenring
python3 cap.py foldmark 2.9333 f/foldmark
python3 cap.py endcard 1.7 f/endcard
python3 assemble.py f ../sounds/music.ogg out    # the film is out/analysis/hero.mp4

# new pictures or a new title. BLENDER_PY is the Python that has bpy, such as ~/bl/bin/python
GRID=1500 $BLENDER_PY specimens/spec.py petals,leaf 1300 20 specimens-out
$BLENDER_PY specimens/recolour.py petals specimens-out/petals.png tex/petals.jpg
$BLENDER_PY specimens/recolour.py leaf specimens-out/leaf.png tex/leaf.jpg
$BLENDER_PY specimens/title.py 0 101 1 title-out 20 1280
$BLENDER_PY specimens/recolour.py title title-out tex/title     # makes the pollen gold
```

Put `SIZE=1080x1920` in front of `cap.py` for another size (the default is 1280x720), and `CHROME=/path/to/chrome` if Chrome is not found. `assemble.py` holds the scene list and the still times at the top, and scales loops and cards to 16:9: change them there if you add, drop or shorten a scene, or use another shape.

To use your own photo, save it in `tex/` as a JPEG and use its name in a scene's `win('name', x, y, size, turn)`: the centre and size (0 to 1) of the small window the mirrors look through.
