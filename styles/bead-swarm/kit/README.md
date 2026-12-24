# Kit

| File | What it is |
|------|------------|
| `scene.html`, `scene.js` | The whole film as one web page. `render(t)` draws the frame at time `t`. Scene times and words are at the top; each scene is one function in `S` |
| `lamp.js` | The outline the beads draw, as a list of points. Replace it with points along your own object's edge |
| `blender/lib.py` | Materials, lights, camera and the six lamp shapes |
| `blender/pics.py` | The 16 finished pictures |
| `blender/film.py` | The moving scenes, the shelf, and the shapes the drawings are made from |
| `blender/sketch.py` | Turns those shapes into pencil drawings |
| `blender/shelf_lights.py` | Switches the lamps on one by one by adding light from six stills |
| `blender/clean.py` | Lifts the plain product shots to near white |
| `render.sh` | Runs all the Blender work in order |
| `shot.py` | Films the page in headless Chrome |
| `assemble.py` | Joins the frames with the music, and cuts the loops, stills and card files. Times are at the top |
| `fonts/` | Hanken Grotesk and Caveat (Open Font License) |

```
# 1. the 3D pictures and scenes. Try "quick" first
BLENDER_PY=/full/path/to/python sh render.sh quick

# 2. a quick look at a few moments, in seconds
python3 shot.py look 2.9,8.1,14.0,15.8,20.0,26.4

# 3. the whole film: 864 frames at 1920x1080
python3 shot.py fr range 0 864
python3 assemble.py fr ../sounds/music.ogg out    # the film is out/analysis/hero.mp4
```

Run the commands from inside `kit/`. Frames that already exist are skipped, so delete `f/` after a quick run before you render the real thing. To go faster, split the frame range in step 3 over several terminals. Set `CHROME=/path/to/chrome` if Chrome is not found.

For another frame size, change `W,H` in `scene.js`, the canvas in `scene.html` and the page size in `shot.py`, then re-lay the scenes: positions are for 1920x1080.
