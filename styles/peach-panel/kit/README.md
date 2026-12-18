# Kit

Working code for every Peach Panel building block. Our own code, written for this style; nothing in it comes from the inspiration video.

| File | What it is |
|------|------------|
| `peach.html` | Draws one frame of one shot at a time (HTML and CSS, Poppins). Boards: `panel` (peach panel, dark pill rows, a padlock row that unlocks), `fill` (a line drawing that draws on, then fills with coloured blocks as each part is named), `flow` (icons joined by arrows, an orange return arrow with a travelling dot), `table` (huge price, dark-header table filling column by column, orange highlights), `chart` (lines drawing on), `splitbar` (grey and orange bar, steps with orange arrows, a dark question pill). Over the face: `bullets`, `checklist`, `tiles`, `chips`, `lowerbars`, `stack`, `segments`, `caption`, `popcard`, `object`. Plus `section` cards. Lays out 16:9, 9:16 and 4:5 from the size. Open `peach.html?demo=1` in a browser (from a local server) to scrub the demo with a slider |
| `demo.json` | A 62 second demo shot list with one of every block, on a made-up topic (three ways to fund a small shop). Copy its shape for your own `shots.json`: each shot has a `type` (`board`, `overlay`, `section`), a `dur`, the face card (`rect`, `circle`, `none`) and the time each part lands (`at`) |
| `render.py` | Renders every frame in headless Chrome, lays the face inside the card (or under the over-the-face blocks) with ffmpeg, and writes `video.mp4` plus `cues.json` (where each sound lands). `--stills` gives one still per shot for the storyboard; `--only 2,7` and `--size 1080x1920` for quick checks |
| `facetrack.py` | Puts your HeyGen face spots on one track the length of the voice-over, black between them, so you only render the face you use |
| `mix.py` | Voice at -16 LUFS, the four effects from `../sounds/` on every cue at their levels, the music about 26 LU under and ducked while the voice talks, then -14 LUFS and true peak -1.5 dB. Writes `final.mp4` |
| `fonts/` | Poppins 400 to 800 (SIL Open Font License, `OFL.txt`) |
| `demo-sheet.jpg` | One frame of each demo shot, rendered with the placeholder face, to check the kit works |

## Run it

```
pip install playwright pillow numpy
npx playwright install chromium        # or pass --chrome /path/to/chrome to render.py
python3 render.py demo.json out/        # about 3 minutes for the 62 s demo
python3 mix.py out/                     # out/final.mp4
```

For a real video: `python3 facetrack.py spans.json voice.wav face.mp4`, then `python3 render.py shots.json out/ --face face.mp4`, then `python3 mix.py out/ --voice voice.wav`. For the light and no-face plans, give overlay shots a `"plate": "room.jpg"` (an empty room) and boards `"card": "none"`.

The face in `demo-sheet.jpg` is a placeholder silhouette; with `--face` it is your HeyGen render.
