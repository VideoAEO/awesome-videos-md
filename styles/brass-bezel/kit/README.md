# Kit

| File | What it is |
|------|------------|
| `moves/demos.js`, `demos.html`, `demos.py` | The 3D demos. `demos.js` holds the scenes (van, packing box, balance, belt, route, boxes, street, blueprint, cargo bay) and their colour sets. `demos.py` films one or more to frames |
| `moves/demos.sh` | Films every demo the example uses |
| `moves/bb.js` | The drawing kit: `stage()`, `face()`, `demo()`, `panel()`, `coin()`, `plate()`, `beam()`, `said()` (words that light up as they are spoken), colours and easing |
| `moves/windows.html`, `dock.html`, `plate.html`, `build.html`, `sync.html`, `wall.html`, `close.html` | The seven scenes. Each sets its length (`DUR`) and draws any second of itself (`SCENE(t)`). `NEED` lists the demo frames it uses |
| `moves/cap.py` | Films one scene: 1920x1080, 30 frames a second |
| `assemble.py` | Joins the scenes into one silent film, and makes the loops, stills and preview GIF. Edit the lists at its top for your own scenes |
| `moves/three.js`, `rbox.js` | three.js r170 and its rounded box (MIT licence) |
| `moves/*.woff2` | The fonts (Open Font License) |

Run it (needs Playwright and Chrome):

```
cd moves
python3 -m http.server 8099 --bind 127.0.0.1 &     # the scenes load from this address
bash demos.sh                                      # draws the 3D demos into d/
for m in windows dock plate build sync wall close; do python3 cap.py $m ../frames/$m; done
cd .. && python3 assemble.py frames out
```

**Your presenter.** Turn your clip into numbered frames, so scenes can draw it:

```
mkdir -p moves/face && ffmpeg -i me.mp4 -vf "fps=30,scale=1920:1080" -q:v 2 moves/face/f%04d.jpg
```

Set `FN` at the top of `bb.js` to the number of frames, and `FT0` at the top of each scene to the second of the clip that scene starts on. With no frames, a plain blue figure stands in for the face. We don't include our presenter's frames.

To look at single moments, add the seconds: `python3 cap.py dock test 1.3,3.6`. `cap.py` and `demos.py` look for Chrome at `/usr/bin/google-chrome`; on a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
