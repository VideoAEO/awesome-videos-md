# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080). The presenter footage goes under the code layers, used exactly as filmed.

| File | What it is |
|------|------------|
| `ob.js` | Shared parts: easing, the presenter footage (`faceFull`, `faceInto`), the presenter card, the grid board, words that wipe in, and the Poppins font |
| `checks.html` | The presenter punched in, a heading and four rows that each pop an orange check |
| `board-list.html` | The presenter card and an oat panel where dark rows drop in, each with an orange dot |
| `fill.html` | A label pill, a line drawing that fills with colour bands, labels on leader lines and a running total |
| `table.html` | A counted total in the corner and a table that fills cell by cell, the best row in orange |
| `chapter.html` | The cream chapter card pushing over the footage, the title and its orange underline |
| `meter.html` | The presenter punched in, three small bars filling in the lower corner and a price tag |
| `close.html` | The end card with the name and web address |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them with hard cuts, the music and effects |
| `fonts/` | Poppins (weights 400 to 700), with its Open Font License |

**Presenter footage first.** The pages read the presenter from `face/0001.jpg`, `face/0002.jpg` and so on, 1920x1080 at 30 fps. Make them from your clip, with no colour change:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=30,scale=1920:1080 -q:v 2 face/%04d.jpg
```

If your clip has more than 988 frames, set `window.FACE_FRAMES` to the count at the top of each page. `SRC` at the top of each page sets which second of the footage that scene starts on; `s` and `dx` in `faceFull` set the punch-in and shift.

Render and join:

```
python3 cap.py checks 3.6 check 30,60,90        # a quick look at three frames
for m in "chapter 2.8" "checks 3.6" "board-list 3.6" "fill 4" "table 4" "meter 3.6" "close 2.6"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" ../sounds out
```

The film comes out as `out/analysis/hero.mp4`. Change `ORDER` at the top of `assemble.py` for a different scene order, and `CUES` for where the effects land. With a voice, mix the presenter's audio in as the lead and keep the music about 18 dB under it.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
