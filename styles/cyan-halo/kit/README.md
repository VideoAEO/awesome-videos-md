# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `ch.js` | Shared parts: easing, the halo, the white stage, words that drift in from a blur, typing, the cursor, icons, round faces and the mark |
| `lockup.html` | White stage: the big word lands, the icon tile pops, the pill of faces unrolls, the check badge flips in |
| `ask.html` | The question types in a huge close-up, cuts out to the box, is sent, and the answer grows out of the button |
| `pixels.html` | The answer breaks into square pixels that stack into a phone screen |
| `flow.html` | Cards drop onto a tilted plane and lines join them |
| `count.html` | A glowing line on the dark and a white counter card |
| `close.html` | The mark spins in, the halo breathes, the name, tagline and web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `Manrope.ttf`, `Inter-*.otf` | The fonts, with their Open Font Licenses |

Render and join:

```
python3 cap.py ask 4.2 check 15,45,75          # a quick look at three frames
for m in "lockup 2.3" "ask 4.2" "pixels 3.2" "flow 3.4" "count 3.4" "close 4.0"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out/analysis out/card
python3 assemble.py "$PWD/frames" ../sounds out
```

The film is `out/analysis/hero.mp4`. The order and the sound cues are at the top of `assemble.py`.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
