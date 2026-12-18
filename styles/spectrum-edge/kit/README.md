# Kit

Working code for every piece of the style. Tested at 1920x1080 with Python 3.13, Pillow 13, NumPy 2 and Chrome.

| File | What it is |
|------|------------|
| `spectrum.py` | The drawing library. Palette (`PRISM`, swap in the brand's colours), `stage()` (black with dither noise), `band()` (the travelling prism band and halo round a rounded field), `field()`, `neon_text()` (outline letters with a palette gradient, lit letter by letter), `reveal_text()` (words fading in left to right with a tinted leading edge), `tilt()` (any layer on a plane turned in 3D, with depth blur), `motion_blur()`, `streaks()`, `orb()`, `add()` and `over()` for compositing, and `answer_page_py()` as a fallback answer page. `python3 spectrum.py demo out/ [W H] [answer_frames/]` renders a 10 second run of every move (about 3 minutes at 1080p); join it with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p -crf 16 demo.mp4` |
| `answer.html` | The dark answer page: tabs, question, status lines, the answer streaming with one lit phrase, side cards, a glowing palette line on the top edge, its own 3D tilt. Edit `DATA` at the bottom for each video |
| `render_answer.py` | Renders `answer.html` to transparent PNG frames with headless Chrome: `python3 render_answer.py answer_frames/ 2.0 30`. Needs `pip install playwright`, then `python3 -m playwright install chromium`, or an installed Google Chrome |
| `mix.py` | The sound mix: `python3 mix.py cues.json mix.wav [voice.wav]`. Lands each effect's loudest point on its cue, sets the levels from `VIDEO.md` "Sound" (with or without a voice), then -14 LUFS, true peak -1.5 dB |

Needs `pip install pillow numpy`, ffmpeg and the Inter font. `../reference/frames/` holds frames from the demo.
