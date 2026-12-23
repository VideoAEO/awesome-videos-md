# Kit

Working code for every graphic in Callout Walkthrough. Pillow and NumPy only; no browser needed.

| File | What it is |
|------|------------|
| `callout.py` | Draws the style's parts, one frame for a time `t` in seconds since the move started: `hook_split` (option words with ticks, crosses and question marks beside the presenter), `numbered_cards`, `bar_compare`, `counter_circles` (dark title cards), `chapter_opener` (wedge wipe, outlined title sweeping in, blue sub-line), `screen_window` (recording as a rounded window on the dotted dark stage, optional lens bulge), `push_in` (sub-pixel crop-zoom), `callout` (dim and soften, yellow box trace, dot, line, caption card typing in), `pills`, `face_card`, `fast_forward`, `rgb_glitch`, `lower_third`, plus `ease`, `ease_out`, `back_out`. Run it on its own for a smoke test that writes one still per part to `/tmp/cw-*.png` |
| `demo.py` | A 14 s demo made only from code: a made-up unbranded file app (`generic_app`, also the general-vibe screen) and a flat stand-in figure where a real video puts your HeyGen face. Shows how to map a callout box through a push-in. `python3 demo.py still 9.0 out.png`, `python3 demo.py range 0 420 frames/`, `python3 demo.py cues` |
| `mix.py` | Music bed plus each effect on its cue time, then -14 LUFS and true peak -1.5 dB. `python3 mix.py out.wav 14` |
| `demo.mp4` | The demo, 1280x720, 14 s, with the style's own sounds |
| `example/` | The code for our example in `../examples/preview.mp4`: one HTML page per move (`hook`, `opener-hero`, `callout`, `facecard`, `cards`, `counter`, `close`), each with `render(t)`, filmed frame by frame with `python3 cap.py <move> <seconds> <outdir>` (Playwright and Chrome), then joined and mixed by `assemble.py`. The presenter frames are not included: extract your own HeyGen or camera clip at 30 fps into `example/face/all/0001.jpg...` (1920x1080), used as filmed |
| `Oswald.ttf`, `Oswald-OFL.txt` | Oswald (Google Fonts), SIL Open Font License, for chapter openers and lower thirds |

Render the demo (about a minute with four processes), then encode:

```
for r in "0 105" "105 210" "210 315" "315 420"; do python3 demo.py range $r frames/ & done; wait
python3 mix.py mix.wav 14
ffmpeg -framerate 30 -i frames/%04d.png -i mix.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest demo.mp4
```

In a real video, read each screen recording frame by frame with ffmpeg and pass it to `screen_window()`, and pass a HeyGen frame to `hook_split()` and `face_card()`.
