# Kit

`S.<scene>.draw(t)` in `scenes.js` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `bc.js` | The broken pen line, the three-drawing wobble, the white edge, the black walls, easing |
| `hound.js` | The hound: front head, side head, body, limbs. Swap these shapes for your own character |
| `scenes.js` | The seven scenes: grow, flood, fill, drop, lid, beam, end |
| `page.html`, `cap.py` | Films a scene: `python3 cap.py film grow out/grow.mp4`. Stills: `python3 cap.py sheet grow 8 sheet.jpg` |
| `run.sh`, `assemble.py` | `bash run.sh` renders everything and joins it with the music |
| `fonts/` | Delius (Open Font License, https://openfontlicense.org) |

`cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path near the top on a Mac.
