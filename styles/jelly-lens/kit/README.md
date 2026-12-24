# Kit

| File | What it is |
|------|------------|
| `jl.js` | The glass lens, the lit card, the frosted card and the mesh of dots, in one shader, plus the word and card helpers |
| `film.html` | The ten scenes. Each one is a function of time |
| `cap.py` | Films a scene frame by frame in Chrome |
| `plane.py`, `scenes.py` | Blender: the red plane and the pictures that go inside the glass |
| `grade.py` | Colour, sun rays and falling snow for the Blender pictures |
| `assemble.py` | Joins the scenes, adds the music, and makes the loops and stills |
| `fonts/` | Figtree, with its Open Font License file |

Run it from inside this folder. The Blender step needs a Python that has `bpy`. The rest needs `playwright`, `numpy` and `opencv-python`.

```
for s in lake winter reef wool candy china donut cactus light shroom boat; do python scenes.py $s renders/$s; done
python grade.py renders pics
python cap.py lens test 1 1.5,2.5,4.0          # quick look: three stills of the melt
for s in open drop lens looks words2 seasons words3 wall burst close; do python cap.py $s frames/$s; done
python assemble.py frames ../sounds/music.ogg out
```

`cap.py` looks for Chrome at `/usr/bin/google-chrome`. Set `CHROME` to its path on your computer.

`assemble.py` is set up for our example. For your own film, change the scene names and lengths in `LEN`, and the lists `MOVES`, `KF` and `REF` under it. Set `SIZE=1920:1080` for a full HD film. It has no voice step.

To use your own pictures, skip the first two steps. Put numbered JPEGs, 1280x720, in `pics/<name>/0000.jpg` and so on. `film.html` expects these folders and numbers of frames, so match them or change the names and numbers there:

| Folder | Frames |
|--------|--------|
| `reef` | 120 |
| `lake`, `winter` (the same shot, frame for frame) | 84 each |
| `china` | 50 |
| `wool`, `candy` | 42 each |
| `donut`, `cactus`, `light`, `shroom`, `boat` | 1 each |
| `reefstill`, `snowstill` (the small pictures on the card) | 1 each |
