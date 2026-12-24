# Kit

Everything is Python, with one shell script to join the film. No 3D program and no image model.

| File | What it is |
|------|------------|
| `textures.py` | Draws the 46 paper, charcoal and print textures, three takes of each, into `tex/` |
| `draw.py` | The drawing tools: rough-edged shapes, pencil lines, a small camera, `solid()` for blocks, and `Card` for clean app cards |
| `scenes.py` | The seven scenes: `steps`, `letters`, `gather`, `window`, `coats`, `street`, `unfold`, and `WARP`, which puts their big moments on the beat |
| `sheet.py` | Quick stills of one scene, to check a change |
| `render.py` | Renders every frame into `fr/` |
| `film.sh` | Joins the film with the music and cuts a loop per move, key frames and card files |
| `fonts/` | Newsreader and Hanken Grotesk (Open Font License) |

Render it, from this style's folder:

```
pip install numpy opencv-python-headless pillow
python3 kit/textures.py                          # once, about 15 seconds
python3 kit/sheet.py street 1.5,3.5                 # quick look at two moments
python3 kit/render.py                            # every scene, about a minute on four cores
bash kit/film.sh sounds/music.ogg 0 out          # out/analysis/hero.mp4 is the film
```
