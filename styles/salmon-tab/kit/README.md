# Kit

| File | What it is |
|------|------------|
| `moves/st.js` | The drawing kit: colours, easing, `tab()` (salmon heading), `rich()` (a line with coloured words), `pill()`, `card()`, `box()` (tick box), `loop()` (red loop by hand), `fade()`, `face()` |
| `moves/caption.html`, `sheet.html`, `type.html`, `table.html`, `blanks.html`, `checks.html`, `notes.html`, `talkb.html`, `close.html` | The nine scenes. Each sets its length (`DUR`) and draws any second of itself (`SCENE(t)`) |
| `moves/cap.py` | Films one scene: 1920x1080, 30 frames a second |
| `moves/desk.jpg`, `moves/pen.png` | The desk and the marker, made in Blender with `desk.py` |
| `desk.py` | The Blender scene behind them. Only needed if you want a different desk |
| `assemble.py` | Adds the whip pans, joins the scenes into one silent film, and makes the loops, stills and preview GIF. Edit the lists at its top for your own scenes |
| `moves/*.woff2` | The fonts (Open Font License) |

Run it:

```
cd moves
for m in caption sheet type table blanks checks notes talkb close; do python3 cap.py $m ../frames/$m; done     # needs Playwright, Pillow and Chrome
cd .. && python3 assemble.py frames out
```

**Your presenter.** Turn your clip into numbered frames, so scenes can draw it:

```
mkdir -p moves/face && ffmpeg -i me.mp4 -vf "fps=30,scale=1920:1080" -q:v 2 moves/face/%04d.jpg
```

Set `FN` in `st.js` to the number of frames, and `FT0` at the top of each scene to the second of the clip that scene starts on. With no frames, a plain purple card stands in for the face. We don't include our presenter's frames.

To look at single moments, add the seconds: `python3 cap.py table test 1.3,3.6`. `cap.py` looks for Chrome at `/usr/bin/google-chrome`; on a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
