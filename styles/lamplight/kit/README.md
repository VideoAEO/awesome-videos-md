# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `lp.js` | Shared parts: easing, the app shell (top bar, tabs), the Penrow mark, the cursor, the answer page and sheet, the presenter frames, and the Figtree font |
| `title.html` | The presenter, with the mark popping in and the name sliding out lower left |
| `prompt.html` | The greeting and prompt box in the blue glow; the ask types in, the cursor sends it, a working line appears |
| `connect.html` | A list of tools; three switches flip on and a counter goes up while the camera leans in |
| `swing.html` | A sheet swings in on a hinge over the blurred answer, then a row is clicked |
| `split.html` | The answer slides left, a drafted note rises on the right, a sentence lights up, a saved toast pops |
| `wipe.html` | Slanted blue and lilac bands sweep across and bring the presenter back |
| `close.html` | The end card: the mark and the name on the glow |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them with hard cuts into one silent film |
| `fonts/` | Figtree, with its Open Font License |

**Presenter frames.** `title.html` and `wipe.html` read the presenter from `face/<scene>/0001.jpg` and on (30 fps, 1920x1080). Make them from your own talking-head clip, a stretch where you talk and move your hands:

```
mkdir -p face/title face/wipe
ffmpeg -ss 12 -i me.mp4 -t 3.6 -an -vf fps=30 -q:v 3 face/title/%04d.jpg
ffmpeg -ss 40 -i me.mp4 -t 3.6 -an -vf fps=30 -q:v 3 face/wipe/%04d.jpg
```

Use the footage as filmed: no grade or filter.

Render and join:

```
python3 cap.py prompt 3.6 check 30,60,90        # a quick look at three frames
for m in "title 3.0" "prompt 3.6" "connect 3.6" "swing 2.6" "split 3.2" "wipe 2.4" "close 2.0"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" out
```

The film comes out as `out/analysis/hero.mp4`. Change `ORDER` at the top of `assemble.py` for a different scene order. Add the voice, music and effects on top with ffmpeg.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
