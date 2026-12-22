# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `cc.js` | Shared parts: easing, the blue light pools, word-by-word lines, glass cards, icons, the comet and its glow, and the Poppins fonts |
| `words.html` | The opening line word by word, the swapped word, corner brackets and the full stop that glides to the centre |
| `prompt.html` | The comet draws the prompt bar, the bar lights up and the request types in while the camera follows |
| `strip.html` | The feature line sliding on the beat, one glass card at a time above it |
| `grid.html` | A label in a faint grid, blocks popping into cells and turning into cards, three labels in turn |
| `launch.html` | The button press, rings and flood of light, cards fanning over a tilted floor, the app on a turning phone |
| `close.html` | Two big lines, the comet's orbit into the logo ring, the name and web address over a blue floor |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `fonts/` | Poppins, with its Open Font License |

Render and join:

```
python3 cap.py words 3.9 check 30,60,90        # a quick look at three frames
for m in "words 3.9" "prompt 4.8" "strip 4.6" "grid 3.6" "launch 4.8" "close 4.2"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
