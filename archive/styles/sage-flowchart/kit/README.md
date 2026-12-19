# Kit

Working code for every Sage Flowchart beat. Python 3 with Pillow and NumPy, plus ffmpeg. Our own code (MIT), nothing from the inspiration video.

| File | What it is |
|------|------------|
| `sage.py` | The drawing kit. `title_page` (serif title writing on word by word), `flowchart` with `Node` and `Edge` (warm grey boxes, sage diamonds, thick arrows with rounded elbows, nodes rising in one at a time, a hot branch turning terracotta, a `zoom` for wide charts), `card_layer` + `card_stage` (code and terminal cards sliding up and overlapping on the sage wavy-line stage, line by line reveal, a highlighted line), `wavy_bg`, `chart_page` (titled bar chart on a white card, bars growing while figures count), `pills` and `side_bars` (overlays on a presenter frame), `crossfade`, `placeholder_room` (a stand-in for the face when testing), `ease` / `ease_out` / `prog`. Run it alone for a smoke test that writes six stills to `/tmp/sage-*.png` |
| `demo.py` | A 14 second demo of every beat in order (face with bars, title, flowchart, cards, chart, face with pills), with 0.4 s crossfades between the face and pages. The pattern for a real render script: a beat list, each beat drawn from its local time. `python3 demo.py frames/ [face.mp4]` or `python3 demo.py still 6.5 out.png`. Writes `demo-cues.json` for the mixer |
| `mix.py` | Voice, a ducked music bed and the effects from `../sounds/` on their cue times, at the levels in `VIDEO.md` "Sound", then -14 LUFS and true peak -1.5 dB. `python3 mix.py cues.json out.wav [voice.wav]` |
| `fonts/` | Put Source Serif 4, Inter and JetBrains Mono .ttf files here (free, Google Fonts). Without them the kit falls back to system fonts |

Every function draws one frame; call it once per frame at 30 fps with the time, and it animates by itself. Static parts (the wavy stage, a settled node) are drawn the same way every frame, so nothing shimmers.

Render the demo in about a minute with four processes:

```
for r in "0 105" "105 210" "210 315" "315 420"; do RANGE="$r" python3 demo.py frames & done; wait
python3 mix.py demo-cues.json /tmp/sage-mix.wav
ffmpeg -framerate 30 -i frames/%04d.png -i /tmp/sage-mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest demo.mp4
```

For a real video, pass a HeyGen clip as `face.mp4` (or read each face spot's clip in your own script), take the beat times from the voice's word timings, and replace the demo's words, nodes, cards and figures with the script's.
