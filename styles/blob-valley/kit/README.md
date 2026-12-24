# Kit

| File | What it is |
|------|------------|
| `film.html` | Every scene: words, characters, cards, clouds and the glass card. `render(t)` draws the film at any second. Open it with `?s=crowd` (or `hop`, `wheel`, `chain`, `cloud`, `glass`, `close`) for one scene |
| `common.js` | Easing helpers |
| `pile.py`, `pile.js` | The crowd: physics that works out where each character falls, and its result |
| `noise.py`, `ground.py` | Shape the two valleys |
| `land.py` | Blender: renders a valley to one large still |
| `grade.py` | Final colour for the stills |
| `img/` | The two finished valleys |
| `shot.py` | Films the page to JPEG frames |
| `assemble.py` | Encodes a loop per move and the joined film with music |

Run it from this folder (BLENDER_PY is the Python that has `bpy`):

```
mkdir -p tex out
python3 ground.py
RX=2048 RY=1152 SAMP=36 $BLENDER_PY land.py pools out/pools.png; python3 grade.py out/pools.png img/pools.jpg
RX=2048 RY=1152 SAMP=36 $BLENDER_PY land.py flat  out/flat.png;  python3 grade.py out/flat.png  img/flat.jpg
python3 pile.py
python3 shot.py chain 1.2,3.9 stills 1.5            # two test stills
python3 shot.py film all frames 1.5                 # every frame, 1920x1080
python3 assemble.py frames ../sounds/music.ogg out
```

Scene order, lengths in beats and the tempo are at the top of `film.html`; keep `BEATS` in `assemble.py` the same. To film faster, run `shot.py` four times at once with `PART=0/4` to `PART=3/4`. `shot.py` expects Chrome at `/usr/bin/google-chrome`; change the path if yours is elsewhere. Install the Inter font first.
