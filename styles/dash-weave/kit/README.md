# Kit

| File | What it is |
|------|------------|
| `film.html` | Every scene. `render(t)` draws the film at any second. Scene starts are in `S` at the top; words and objects for the paper scenes are in `A1`, `A2`, `A3` |
| `field.js` | The colour field, the woven dashes and the square blocks (WebGL). The colours are in `PAL` |
| `common.js` | Easing helpers |
| `obj.py` | Blender: the 18 small objects, plus the till and the printer models |
| `hero.py` | Blender: every frame of the till or the printer turning |
| `receipt.py` | Draws the printed receipt (`receipt.png`) |
| `img/` | The finished small objects, cut out |
| `InterTight.woff2` | The font (Open Font License) |
| `shot.py` | Films the page to JPEG frames |
| `assemble.py` | Encodes a loop per move and the joined film with music |

Run it from this folder (BLENDER_PY is the Python that has `bpy`):

```
$BLENDER_PY obj.py all 760 48 img                   # the small objects
python3 receipt.py
$BLENDER_PY hero.py till 1000 26 img/till           # 78 frames each, about 8 s a frame
$BLENDER_PY hero.py printer 1000 26 img/printer
python3 shot.py 5.7,6.3,7.4 stills                  # three test stills
python3 shot.py all frames                          # every frame, 1920x1080
python3 assemble.py frames ../sounds/music.ogg out
```

To film faster, run `shot.py` twice at once with `PART=0/2` and `PART=1/2`. `shot.py` expects Chrome at `/usr/bin/google-chrome`; change the path if yours is elsewhere. The big objects' frames are not in this folder, so render them once before you film.
