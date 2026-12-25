# Kit

Every scene in `moves/film.js` is a function of its own time, so every render comes out the same.

| File | What it is |
|------|------------|
| `moves/mc.js` | The painted stage, torn paper, props, grid, labels, typing window, and the two characters: Hum and Dot. Swap them for your own |
| `moves/film.js` | The eight scenes: hello, title, search, loop, inside, sky, tags, close. Timings are at the top of each |
| `moves/index.html`, `cap.py` | Films one scene as 12 drawings a second |
| `run.sh` | Films every scene: `bash run.sh "$PWD/frames"` |
| `assemble.py` | Makes the loops and joins the film with the music: `python3 assemble.py frames out` |
| `tex/` | The painted backgrounds, paper, and nine finished props |
| `textures.py` | How the backgrounds and paper were painted, and how props get their grain: `python3 textures.py props-raw tex` |
| `blender/` | How the props were modelled: `python3 blender/objects.py trumpet props-raw` |
| `fonts/` | Tomorrow, free on Google Fonts (Open Font License) |

`cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
