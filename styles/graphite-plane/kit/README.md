# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `gp.js` | Shared parts: easing, the palette, the tilted plane, the low light, the blurred and sharp copies with the focus band, sharpen-out-of-blur, typing, the ring mark |
| `drift.html` | The app window fades up on the plane; header, three tiles and rows sharpen in turn |
| `map.html` | A hub card, five curved lines run out to small cards |
| `type.html` | The request box, the request types, the send key lights, the box lifts away |
| `answer.html` | A big count and a sentence, then a grid of six tiles falls into place |
| `plan.html` | A title, two lines and a timeline of four bars growing |
| `mark.html` | The ring draws, the name sharpens and slides to centre, the lilac glint, the closing line |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music |
| `sheet.py` | A contact sheet of chosen frames, for the storyboard |
| `fonts/` | Inter, with its Open Font License |

Render and join:

```
python3 cap.py answer 3.8 check 20,60,100      # a quick look at three frames
for m in "drift 3.6" "map 4.4" "type 4.2" "answer 3.8" "plan 4.4" "mark 4.2"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" ../sounds out
```

`assemble.py` writes the joined film to `out/analysis/hero.mp4`, plus a loop and poster per move. The order is at its top.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
