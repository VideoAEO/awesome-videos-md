# Kit

`render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ij.js` | The drawing kit: Bartle and the other characters, faces, jumpers, the wall, the paper grain |
| `props.js` | Furniture and objects |
| `s_stack.js`, `s_queue.js`, `s_hatch.js`, `s_peg.js`, `s_roar.js`, `s_bath.js` | One file per move |
| `page.html` | Loads a scene for filming |
| `cap.py` | Films a scene, or saves one still |
| `assemble.py` | Joins the scenes in `out/` and adds the music: `python3 assemble.py ../sounds/music.mp3` |
| `fonts/` | Amatic SC (Open Font License, text included) |

Run everything from this folder. Film one scene: `python3 cap.py peg 4.5 out/peg`. Save one still: `python3 cap.py peg 4.5 stills 3.7`.

Needs: `pip install playwright`, Google Chrome and ffmpeg. `cap.py` expects Chrome at `/usr/bin/google-chrome`. Change that path on a Mac.
