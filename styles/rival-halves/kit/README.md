# Kit

Every scene in `scenes.js` is a function of its own time, so every render comes out the same.

| File | What it is |
|------|------------|
| `rh.js` | Colours, timing helpers, titles and paper squares, the uneven edges, and the two characters with their hands, mouths, eyebrows and hair |
| `scenes.js` | The seven scenes: pair, stamp, toss, seat, world, numbers, face |
| `index.html`, `cap.py` | Films one scene, 24 frames a second. `python3 cap.py sheet out.jpg pair:1,2 toss:.5` makes a quick contact sheet |
| `run.sh` | Films every scene: `bash run.sh "$PWD/frames"` |
| `assemble.py` | Makes the loops and joins the silent film: `python3 assemble.py frames out` |
| `fonts/` | Titan One and Bebas Neue (SIL Open Font License) |

`cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
