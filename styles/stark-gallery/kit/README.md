# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080). The pictures come from Blender.

| File | What it is |
|------|------------|
| `sg.js` | Shared parts: easing, typing and caret, icons, picture tiles, the interface font |
| `prompt.html` | The question, the prompt bar opening, pictures dealt in, the typed close-up and the key press |
| `think.html` | The shimmering "Thinking...", reply lines, the checklist and the queued tiles sharpening |
| `grid.html` | A grid of mixed shapes over one line that breaks up into one sliding strip |
| `type.html` | Two typed lines, the huge word that shrinks, and the ticker of job titles |
| `localize.html` | One ad three times, its headline wiping from language to language |
| `poster.html` | The drift back along the wall of posters, then the end card |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with hard cuts, music and effects |
| `makesounds.py` | Makes the five sound effects from nothing |
| `img/` | The finished pictures the moves use |
| `fonts/` | The Open Font License for each font |
| `blender/art.py`, `label.html` | Draws the bottle labels and the lime slice |
| `blender/words.py` | Draws the headlines that Blender hangs on the walls |
| `blender/ads.py` | The bottle, chillies, limes, sauce and box, and the nine ad scenes |
| `blender/sets.py` | The poster wall and the return key |
| `blender/run.sh`, `run2.sh` | Every picture in the example, in order |

Make the pictures (from `kit/blender/`):

```
pip install bpy playwright opencv-python-headless
python3 art.py && python3 words.py
W=480 H=600 SPP=20 python3 ads.py burst test.png      # a small, quick look
bash run.sh && bash run2.sh                           # everything, full size
```

Then save the ones you use as JPEGs in `img/`, render and join (from `kit/`):

```
python3 cap.py prompt 5.7 check 85,122,148            # a quick look at three frames
for m in "prompt 5.7" "type 6.9" "think 6.5" "grid 5.4" "localize 4.2" "poster 6.0"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" "$PWD/../sounds" out
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
