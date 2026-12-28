# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ct.js` | The drawing kit: paper, dry-brush ink, the thread, chalk, watercolour, typed labels |
| `bear.js`, `cast.js` | Bruna, and the other animals |
| `turn.js`, `pass.js`, `lens.js`, `down.js`, `dusk.js`, `quilt.js` | One file per move |
| `tex.py` | Makes the textures: run `python3 tex.py tex` once, first |
| `page.sh` | Makes one web page per move: run `bash page.sh turn pass lens down dusk quilt` once |
| `SpecialElite.ttf` | The typewriter font (Apache License 2.0, text in `LICENSE-SpecialElite.txt`) |
| `cap.py` | Films a scene at 16 drawings a second, or saves one still |
| `assemble.py` | Makes the loops and joins the film: `python3 assemble.py out film` |

Run everything from this folder. Film one scene: `python3 cap.py turn 6 out/turn`. Save one still: `python3 cap.py turn 6 stills 4.7`.

Needs: `pip install playwright numpy scipy pillow`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
