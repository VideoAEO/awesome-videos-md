# Kit

| File | What it is |
|------|------------|
| `brand.js` | your logo, name, tagline, address and colours |
| `common.js` | shared helpers for the finish |
| `scene.js` | the finish: flat logo and words |
| `page.html` | the page the finish is drawn on |
| `film.py` | joins everything into a video |
| `film.json` | lengths and sound cues |
| `logo.svg` | the example logo |
| `fonts/` | Bricolage Grotesque and Hanken Grotesk (SIL Open Font License) |
| `scene3d.py` | the 3D scene |
| `lib.py` | shared Blender helpers |

Set it up first: the steps are in `../tools.md`. Then run it from this folder.

```
python3 film.py still intro 0.05,0.8,1.2,1.5   # pictures first
python3 film.py intro
python3 film.py outro
python3 film.py join
```

The 3D frames can stop and start again: finished ones are kept. Add `--silent` to leave the sounds out. For another size, change `W` and `H` in `common.js`, the canvas in `page.html`, the viewport in `film.py` and `reset()` in `scene3d.py`.
