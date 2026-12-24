# Kit

| File | What it is |
|------|------------|
| `moves/pm.js` | Shared code: easing, the WebGL gradient helper with grain, the dots, the orb, the crystals, the report cards, the fonts, and `B`, the length of one beat |
| `moves/*.html` | One page per scene: `lens` (framed prompt), `gather` (collage and meridian), `brief` (crystals, giant number, finished pages), `wall` (poster and columns), `hello` (chat), `rings` (pearl shapes), `night` (strips of time), `close` (morning note, orb, montage, logo). Each has a `render(t)` function |
| `moves/*.woff2` | The three fonts (Open Font License) |
| `moves/*.jpg`, `moves/mask_*.png` | Our finished Blender pictures, so you can run the scenes before installing Blender |
| `cap.py` | Renders a scene to JPEG frames in headless Chrome |
| `assemble.py` | Joins the frames into one loop per move and the full film with music |
| `blender/pans.py` | Blender: the salt works. `dusk` renders the landscape at one moment of the night (0 is dusk, 1 is dawn); `aerial`, `cones` and `mill` render the photos; `mask_sky` and `mask_water` render masks for the stars and reflections |
| `blender/crystals.py` | Blender: the heap of salt crystals |
| `blender/all.sh` | Renders everything above |

Render it (skip the first line to use our pictures; `BLENDER_PY` is the Python that has `bpy`):

```
cd kit/blender && BLENDER_PY=/path/to/python bash all.sh ../moves && cd ../moves
for m in "lens 4.1538" "gather 4.1538" "brief 4.6154" "wall 4.1538" "hello 3.6923" "rings 3.6923" "night 4.6154" "close 6.9231"; do
  set -- $m; python3 ../cap.py $1 $2 ../../fr/$1
done
cd ../.. && python3 kit/assemble.py fr sounds/music.ogg out
```

`cap.py` expects Google Chrome at `/usr/bin/google-chrome`; set `CHROME` to use another path. `assemble.py` starts the music at 0 because `sounds/music.ogg` already starts on a downbeat.
