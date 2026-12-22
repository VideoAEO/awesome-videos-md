# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `cg.js` | Shared parts: easing, the two-sided glass light, words that blur in, chips with their comet edge, line icons, the orb, and the Inter font |
| `lens.html` | The big glass ring, a line blurring in word by word, the ring tipping flat |
| `crew.html` | The orb blinking beside a chain of chips joined by lit threads |
| `branch.html` | Threads bursting out from one chip on a tilted floor |
| `stack.html` | Glass tiles hinging down beside a big number that counts up, then a second set |
| `screen.html` | The light app screen swinging flat: a live map, a count, a timeline and the cursor |
| `ground.html` | Ember glass fins, a word in a frosted pill, a light card with a slider |
| `close.html` | The orb returns, shrinks into the mark, and the name writes on with the web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with blur dissolves, the music and effects |
| `fonts/` | Inter (weights 300 to 700), with its Open Font License |

Render and join:

```
python3 cap.py lens 3.4 check 30,60,90        # a quick look at three frames
for m in "lens 3.4" "crew 4" "branch 3.4" "stack 3.8" "screen 3.8" "ground 4.4" "close 4"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" ../sounds out
```

The film comes out as `out/analysis/hero.mp4`. Change `ORDER` at the top of `assemble.py` for a different scene order, and the `cue` list for where the effects land.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
