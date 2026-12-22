# Kit

| File | What it is |
|------|------------|
| `sk.py` | The engine: curves, `Scene` (shapes described once), `ink()` (wobbly outlines and hatching), `paint()` (brush strokes), `paper()`, the camera and blending |
| `scenes.py` | Our four example scenes: `boat`, `lighthouse`, `washing`, `hill`. Replace them with yours |
| `bake.py` | Draws one scene's ink and paint layers and saves them in `cache/` (up to about a minute each) |
| `anim.py` | The moves, each a function of time |
| `assemble.py` | Encodes a loop per move, then joins them all with the sounds |
| `fonts/` | Edu NSW ACT Foundation, with its Open Font License |

```
for s in boat light wash hill; do python3 bake.py $s; done
python3 anim.py mural                      # once: joins the four pages into one picture
python3 anim.py bloom 0.5 1.0 1.5          # a quick look at three times: check-bloom.jpg
for m in erase draw bloom dusk burn join book end; do python3 anim.py render $m frames/$m 0 1; done
python3 assemble.py frames ../sounds out hero
```

To use several CPU cores, run `anim.py render <move> <folder> <i> <n>` once for each `i` from 0 to `n-1`: each one renders every `n`th frame.
