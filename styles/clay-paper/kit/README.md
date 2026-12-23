# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `cp.js` | Shared parts: easing, colours, the mint stage, the soft fade-up, the fonts, and `faceAt()` for the presenter frames |
| `stat.html` | The presenter with a paper card: a clay bar fills while a number counts |
| `chips.html` | The presenter with four step pills building along the bottom |
| `title.html` | A chapter title on paper: clay number, words from pale to ink, a rule drawing under |
| `composer.html` | A settings window on mint: shown whole, pushed in, one switch flips to clay |
| `flow.html` | A left-to-right flow: box, arrow, sage diamond, three branches, one turns clay |
| `sort.html` | A list where each row gets a check or a cross and the odd one moves to a tray |
| `close.html` | The mark, the name and the web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with soft dissolves, and the voice if you pass it |
| `fonts/` | Source Serif 4, DM Sans, JetBrains Mono, with their Open Font Licenses |

The presenter: `stat.html` and `chips.html` read frames from `face/stat/` and `face/chips/`. Cut them from your talking-head clip, as filmed (no filter):

```
mkdir -p face/stat face/chips
ffmpeg -ss 12 -t 4.2 -i my-clip.mp4 -vf fps=30,scale=1920:1080 -q:v 2 face/stat/%04d.jpg
ffmpeg -ss 40 -t 4.6 -i my-clip.mp4 -vf fps=30,scale=1920:1080 -q:v 2 face/chips/%04d.jpg
```

Without frames, those scenes render on plain paper, so you can check the cards first.

Render and join:

```
python3 cap.py stat 4 check 30,60,90        # a quick look at three frames
for m in "stat 4" "title 3" "composer 3.6" "flow 4" "sort 4" "chips 4.4" "close 2.6"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" out voice.wav     # leave out voice.wav for a silent film
```

The film comes out as `out/analysis/hero.mp4`. Change `ORDER` at the top of `assemble.py` for a different scene order.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
