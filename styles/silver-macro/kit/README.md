# Kit

| File | What it is |
|------|------------|
| `dial.py` | Blender: models the Orvane D4 part by part, plus materials, camera and render settings |
| `shots.py` | The camera, light and movement for each shot. Read by `dial.py` |
| `film.html` | Everything drawn over the 3D frames: type, ruler, labels, ring scan, outline word, lines of light, logo. `render(scene, frame)` draws one exact frame |
| `film.py` | Saves those frames through Chrome, 1920x1080 at 30 fps |
| `assemble.py` | Encodes a loop per move and the joined film with the music |
| `fonts/` | Outfit and JetBrains Mono (Open Font License) |

Render it (BLENDER_PY is the Python that has `bpy`):

```
SPP=24 W=640 H=360 $BLENDER_PY dial.py band r-test/band 5,25,45                    # quick look at three frames of a shot
export SPP=24 MB=4
for s in band knurl rim field stat parts core word wmask; do $BLENDER_PY dial.py $s r/$s; done
W=1800 H=1800 SPP=48 $BLENDER_PY dial.py top r/top                           # three stills, one per light, mixed in film.html
for m in open join sweep lockup stat core word close; do python3 film.py $m f/$m; done
python3 assemble.py f ../sounds/music.ogg out
```

These commands render the 3D at 1280x720 and `film.html` enlarges it to 1920x1080 under sharp type, as in the example. For sharper metal add `W=1920 H=1080`, which takes about twice as long.

Everything is laid out for 16:9. For 9:16 or 4:5, change `W` and `H` for the 3D, change the canvas size in `film.html`, `film.py` and `assemble.py`, move the type to fit, and move the cameras in `shots.py`.

`film.html` reads the 3D frames from `r/` beside it. `wmask` is the product on its own, so the outline word knows where to hide.

To use your own product, replace the block between `# ---- the dial` and `# ---- lights and camera` in `dial.py`. Keep one group per part.
