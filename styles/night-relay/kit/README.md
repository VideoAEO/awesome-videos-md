# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `nr.js` | Shared parts: easing, the navy night and blue light, twinkling stars, the comet ring, the glossy cursor, the product tile |
| `hub.html` | Two rings round a product tile, three glass cards dock, dots flow in, the core pulses |
| `name.html` | The ring sweeps round, the name swings in, the second word draws, fills and turns pink to blue |
| `ask.html` | The ask bar slides in, the question types, the cursor presses the button |
| `cards.html` | A summary line types, six cards rise, light runs round each and they fill |
| `chapter.html` | The pale stage, the number tile drops and flips, the title sweeps |
| `toggle.html` | A glass panel, three switches turn on in turn, a result pill rises |
| `close.html` | The tile, the name, the ring and the web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `fonts/` | Montserrat and Inter, with their Open Font Licenses |

Render and join:

```
python3 cap.py name 3.6 check 20,60,90        # a quick look at three frames
for m in "hub 4.0" "name 3.6" "ask 3.8" "cards 3.4" "chapter 2.8" "toggle 3.4" "close 3.2"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" ../sounds out
```

`assemble.py` writes the joined film to `out/analysis/hero.mp4`, plus a loop and poster per move. The order and the sound cues are at its top.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
