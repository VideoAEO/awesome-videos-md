# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ba.js` | The drawing kit: Mabel and her poses, price tags, shelves, easing |
| `shelf.html`, `callout.html`, `ripple.html`, `decoy.html`, `banners.html`, `cart.html` | One page per move |
| `row.html`, `close.html` | The line-up and the ending |
| `rig.html` | Four test poses of the character, for designing your own |
| `props.py`, `kettle.png`, `duck.png` | The real-looking objects: the Blender script and the two finished pictures |
| `cap.py` | Films a scene, or saves one still |
| `run.sh`, `assemble.py` | Film every scene, four at a time, then join them: `bash run.sh "$PWD/out"`, then `python3 assemble.py out film` |
| `fonts/` | Archivo and Outfit (Open Font License, text included) |

Run everything from this folder. Film one scene: `python3 cap.py shelf 4.6 out/shelf`. Save one still: `python3 cap.py shelf 4.6 stills 100`.

Needs: `pip install playwright`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
