# Kit

| File | What it is |
|------|------------|
| `moves/pd.js` | The page kit: colours, easing, the wave, words that fade up, the face card, icons |
| `moves/domino.js` | The 3D dominoes. Set your steps in `SET`: letter, words, number of dots, colour |
| `moves/talk.html`, `rows.html`, `pick.html`, `chart.html`, `note.html`, `stack.html`, `close.html` | The seven scenes. Each draws any second of itself with `SCENE(t)`. The times are at the top |
| `moves/cap.py` | Films one scene: 1920x1080, 30 frames a second |
| `assemble.py` | Makes the loops and stills, and joins the scenes with the music. Edit the lists at its top for your own scenes |
| `moves/*.woff2`, `moves/three.module.js` | The fonts (Open Font License) and three.js (MIT) |

Run it:

```
cd moves
for m in "talk 3.7" "rows 4.7" "pick 3.7" "chart 4.4" "note 4.3" "stack 4.1" "close 3.8"; do set -- $m; python3 cap.py $1 $2 ../frames/$1; done     # needs Playwright and Chrome
cd .. && python3 assemble.py frames out ../sounds/music.ogg
```

In zsh (the Mac default), run the loop with `bash -c '...'`, because zsh does not split "$m" into two words.

**Your presenter.** Turn your clip into numbered frames, so scenes can draw it:

```
mkdir -p moves/face/a && ffmpeg -i me.mp4 -vf "fps=30,scale=1920:1080" -q:v 2 moves/face/a/%04d.jpg
```

In `pd.js`, `faceAt` holds the number of frames (450), and `faceCard` holds the crop for the small card. `FROM` at the top of each scene is the second of the clip it starts on. With no frames, a plain purple card stands in for the face. We don't include our presenter's frames.

To look at single moments, add frame numbers: `python3 cap.py rows 4.7 test 40,100`. `cap.py` looks for Chrome at `/usr/bin/google-chrome`; on a Mac, change that line to `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
