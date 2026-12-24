# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `tg.js` | Shared parts: easing, the bottom glow in each colour, the word wave, typing, the cursor, icons, app badges, avatars and the fonts |
| `dawn.html` | The night opening: dark cards land one by one, a two-line headline waves in, then light rises into the white page |
| `wave.html` | A two-line title rising in word by word over the sky glow |
| `iso.html` | The tile floor: badges drop onto tiles, side titles swap, three frosted plates lift off |
| `ask.html` | A request types in and is sent, a ring of dots thinks, the answer arrives in rows |
| `meter.html` | A spend card: the cursor flips a switch, the gauge sweeps down, a chip counts up the saving |
| `approve.html` | An approval card rises in, a named cursor presses the button, a toast lands |
| `close.html` | The logo's bars slide in, the name waves in, then the end line and web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `fonts/` | Inter Tight and Inter, with their Open Font License |

Render and join:

```
python3 cap.py wave 3.0 check 15,30,60        # a quick look at three frames
for m in "dawn 4.8" "wave 3.0" "iso 4.4" "ask 6.4" "meter 3.2" "approve 3.4" "close 3.8"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
