# Kit

Working code for every graphic beat in Dusk Lounge. All of it is HTML and CSS rendered in headless Chrome, so the frosted glass is a real backdrop blur and every frame is exact and repeatable (no CSS animations or timers: each frame is computed from its time).

| File | What it is |
|---|---|
| `dusk.html` | The beats, each with a `setup(params)` and a `frame(t)`: `caption` (word-by-word lower-third caption, one word in a blue key box), `bigword` (a big word beside the face), `sidelabels` (frosted chips in the top corners with short lists), `icontile` (one frosted icon tile in the empty third), `acronym` (giant frosted letter tiles sliding sideways), `versus` (two icon tiles, a dotted line, "vs"), `prompt` (a frosted chat box that types), `iconlist` (three icon tiles, dotted lines to glowing teal dots), `ring` (letter circles on a ring), `pillcard` (a magenta pill joined to a frosted card), `network` (teal worker circles around a glowing chip on a circuit gradient), `stack` (the 3D chapter stack on white, current chapter lit teal), `strike` (a red bar strikes the wrong words), `quote` (a two-line quote with key words boxed). Also the four gradient stages, the glass recipe, the icon set and the one entrance move (`arrive`) |
| `dusk.py` | Opens `dusk.html` with Playwright and renders a beat to numbered PNGs at any size and frame rate. Holds example params for every beat (generic words: replace them with the script's). `demo` writes one still per beat for a storyboard |
| `mix.py` | The style's mix: voice to -16 LUFS, music bed 18 LU under (+6 dB lifts under stock montages), each effect's loudest point on its cue at its level, then -14 LUFS and a true peak of -1.5 dB |
| `fonts/` | Manrope (variable weight) and its SIL Open Font License |

## Use

```
pip install playwright numpy && playwright install chromium
python3 dusk.py demo out/                            # one still per beat, 1920x1080
python3 dusk.py demo out/ --bg face.jpg              # overlay beats drawn over a frame of the face
python3 dusk.py beat network 3 frames/ --fps 30      # every frame of one beat
python3 dusk.py beat caption 2.5 cap/ --alpha        # transparent frames for an overlay
python3 dusk.py beat stack 2.5 s/ --size 1080x1920   # 9:16
```

Add `--chrome /path/to/chrome` to use an installed Chrome instead of Playwright's.

A full-frame beat to video, and an overlay on a face shot:

```
ffmpeg -framerate 30 -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 network.mp4
ffmpeg -i face.mp4 -framerate 30 -i cap/%04d.png -filter_complex "[0][1]overlay=0:0:shortest=1" -c:v libx264 -crf 16 face_cap.mp4
```

In a real build, import `render()` from `dusk.py` in your own script and pass each beat's params from the storyboard. For a caption, pass `at`: the start time of each word, taken from the voice's word timings, so every word lands on the voice. A beat renders at about 3 frames a second on a laptop; split long beats over several processes.

The mix:

```
python3 mix.py voice.wav cues.json mix.wav
```

with `cues.json` like `{"effects": [{"sound": "whoosh", "t": 12.4}, {"sound": "tap", "t": 13.1}], "lifts": [[40.0, 46.5]]}`.

`../examples/kit-beats.jpg` shows one still of every beat as the kit draws it.
