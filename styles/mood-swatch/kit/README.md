# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ms.js` | The drawing kit: rough ink line, painted rooms, brush swatches, easing |
| `gus.js` | Gus: body, face, arms and expressions. Swap these shapes for your own character |
| `scenes.js` | The scenes: tower, yes, tangle, panels, tips, boulder, end |
| `move.html` | Loads a scene for filming |
| `cap.py` | Films a scene, or saves one still |
| `run.sh`, `assemble.py` | Film every scene, four at a time, then join them: `bash run.sh "$PWD/out"`, then `python3 assemble.py out film` |
| `fonts/` | Pangolin (Open Font License, text included) |

Run everything from this folder. Film one scene: `python3 cap.py "move?tower" 5 out/tower`. Save one still: `python3 cap.py "move?tower" 5 stills 110`.

Needs: `pip install playwright`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
