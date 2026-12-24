# Kit

Every move is a web page that draws one exact moment with `render(t)` on a 1920x1080 canvas.

| File | What it is |
|------|------------|
| `cd.js` | Shared parts: the palette, easing, the liquid orb texture and orb drawing, word lines that blur in, the 3D dot cloud, rings, pills and gradient bars |
| `head.html` | The top of every move page (font and background), for new moves |
| `line.html` | One tiny line arrives word by word, low on the left; its coral full stop slides to the centre and swells into an orb |
| `cloud.html` | A dot sphere that turns and ripples while the transcript beside it lights word by word, then opens into a ring |
| `meter.html` | The orb shrinks, spills into nine dots on an arc, rises into bars on a travelling wave, then rolls into a row |
| `slider.html` | Four white pills slide open; an orb glides along each to a level, the pills fade and the orbs drop into a row |
| `orbit.html` | Three orbs ride a tilted ring and spiral into one large orb |
| `wash.html` | The orb floods the frame, thirteen rays of white dots rise and pulse, then it folds back to the product name |
| `cap.py` | Renders a move to JPEG frames at 30 fps |
| `assemble.py` | Joins all the moves with crossfades and lays the music (and any effects you add to `FX`) |
| `fonts/` | Inter, with its Open Font License |

Render and join:

```
python3 cap.py cloud 5.4 check 30,90,150        # a quick look at three frames
for m in "line 3.6" "cloud 5.4" "meter 3.6" "slider 3.4" "orbit 4.0" "wash 6.0"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out.mp4
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
