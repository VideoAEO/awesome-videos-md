# Kit

Everything is Python. The 3D runs in Blender's Python module.

| File | What it is |
|------|------------|
| `cast.py` | Characters: body shapes, clay and wood and soap materials, eyes, lids, lips, brows, pipe-cleaner limbs, and the light, camera and render settings. `Char(...).pose({...})` sets one pose |
| `kitchen.py` | The warm set: tile wall, oak counter, props, slate, posters and sun |
| `film.py` | The seven shots: acting, camera and the cold pan. Each pose is a list of times and values |
| `sheet.py` | Puts frames on one contact sheet, for checking |
| `assemble.py` | Subtitles, a loop per move and the joined film with music |
| `fonts/` | Baloo 2 and Gaegu, both Open Font License |

Run it from this folder with the Python that has `bpy`:

```
python3 film.py talk 24 25 1 640 360 10                  # one test still
python3 film.py talk 0 200 2 384 216 4                   # rough pass, every second frame
for s in open talk klass train pan ring end; do python3 film.py $s 0 200 1 1280 720 6; done
cp ../sounds/music.ogg . && python3 assemble.py fr out 1280 720
```

`film.py` takes the shot, first frame, last frame, step, width, height, samples and, if you want, the number of processor threads. It skips frames that already exist, so delete a shot's folder in `fr/` after you change it. For another size, change the width and height in both commands. The cameras are framed for 16:9, so a tall or square video needs its own camera positions in `film.py`. On four cores, two shots at a time with two threads each is quickest.
