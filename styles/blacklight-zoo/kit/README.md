# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `bz.js` | The drawing kit: Nib and the other creatures, glow, sparks, typed words, tags |
| `wake.html`, `title.html`, `rollcall.html`, `lure.html`, `alarm.html`, `bloom.html` | One page per move |
| `close.html` | The end card |
| `cap.py` | Films a scene, or saves one still |
| `run.sh`, `assemble.py` | Film every scene, four at a time, then join them: `bash run.sh "$PWD/out"`, then `python3 assemble.py out film` |
| `fonts/` | Sometype Mono and Montserrat (Open Font License, text included) |

Run everything from this folder. Film one scene: `python3 cap.py wake 5 out/wake`. Save one still: `python3 cap.py wake 5 stills 226`.

Needs: `pip install playwright`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
