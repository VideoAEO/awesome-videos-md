# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ps.js` | The drawing kit: stipple shading, rough edges, paint dabs, brush swatches |
| `tolly.js` | Tolly: body, ears, face, walk. Swap these shapes for your own character |
| `scenes.js` | The scenes: dabs, mind, nine, walk, fall, radio, finish, end |
| `scenes.html` | Loads the scenes for filming |
| `encode.sh` | Makes the loops and joins the film (needs ImageMagick as well as ffmpeg) |
| `Jost.ttf` | The font (Open Font License, text in `OFL-jost.txt`) |
| `cap.py` | Films a scene, or saves one still |
| `run.sh` | Films every scene: `bash run.sh "$PWD/out"`, then `bash encode.sh "$PWD/out" film` |

Run everything from this folder. Film one scene: `python3 cap.py dabs 0 4.75 out/dabs`. Save one still: `python3 cap.py dabs 3.9 4 stills`.

Needs: `pip install playwright`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
