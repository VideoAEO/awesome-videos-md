# Kit

Every scene in `scenes.js` is a function of its own time, so every render comes out the same.

| File | What it is |
|------|------------|
| `ln.js` | The pen line, the brush shading, the painted border, the drawn capitals, speech bubbles, sketch-in |
| `cast.js` | The characters: anteater, tortoise, hare, hedgehog, mouse, mole. Swap these for your own |
| `scenes.js` | The eight scenes: wait, count, loom, split, jolt, sketch, snake, end |
| `scene.html`, `snap.py` | Films one scene as 12 drawings a second |
| `run.sh` | Films every scene: `bash run.sh "$PWD/frames"` |
| `assemble.py` | Makes the loops and joins the film with the music: `python3 assemble.py frames out` |

`snap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
