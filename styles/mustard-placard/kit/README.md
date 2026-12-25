# Kit

| File | What it is |
|------|------------|
| `moves/mp.js` | The drawing kit: colours, easing, `placard()`, `badge()`, `wave()` (letters that swing in), `pennant()` (list arrow), `mustard()` and `paper()` (grounds), `rounds()` (striped corner), `faceCard()`, `slant()` and `stripes()` (wipes) |
| `moves/note.html`, `chapter.html`, `board.html`, `steps.html`, `cost.html`, `stamps.html`, `close.html` | The seven scenes. Each sets its length (`DUR`) and draws any second of itself (`SCENE(t)`) |
| `moves/cap.py` | Films one scene: 1920x1080, 30 frames a second |
| `assemble.py` | Joins the scenes into one silent film, and makes the loops, stills and preview GIF. Edit the lists at its top for your own scenes |
| `moves/Outfit.woff2` | The font (Open Font License) |

Run it:

```
cd moves
for m in note chapter board steps cost stamps close; do python3 cap.py $m ../frames/$m; done     # needs Playwright and Chrome
cd .. && python3 assemble.py frames out
```

**Your presenter.** Turn your clip into numbered frames, so scenes can draw it:

```
mkdir -p moves/face && ffmpeg -i me.mp4 -vf "fps=25,scale=1920:1080" -q:v 2 moves/face/%04d.jpg
```

Set `FN` in `mp.js` to the number of frames, and `FT0` at the top of each scene to the second of the clip that scene starts on. With no frames, a plain blue card stands in for the face. We don't include our presenter's frames.

To look at single moments, add the seconds: `python3 cap.py note test 0.4,3`. `cap.py` looks for Chrome at `/usr/bin/google-chrome`; on a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
