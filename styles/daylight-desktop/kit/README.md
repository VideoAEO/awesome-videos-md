# Kit

| File | What it is |
|------|------------|
| `daylight.py` | Draws the style's parts with Pillow and NumPy: `type_card` (off-white page, words revealed one at a time, optional typing caret), `wallpaper_code` (free fallback wallpaper), `desktop` (a screenshot as a window with a soft shadow on the wallpaper), `camera` (push in on a point), `cursor`, `status_pill` ("Working..." / "Done"), `dock` (frosted tray of app tiles, one lifting out), `ease` / `ease_out`. Run it on its own for a smoke test that writes five frames to `/tmp` |
| `preview.py` | The example video, frame by frame. Its desktop shots draw a made-up light-mode app once at 3x for each screen state (a letter typed, a box ticked), then crop and scale that picture per frame with sub-pixel precision, so text stays sharp and steady through the push in to white. Adapt this for general-vibe videos; for your own screenshots use `desktop()` with a large screenshot instead. `python3 preview.py still 3.3 out.png` or `python3 preview.py range 0 474 frames/` |
| `storyboard.py` | Builds the storyboard sheet from `preview.py` stills |
| `mix.py` | Music bed from `../sounds/music.ogg`, two typing runs and nine quiet effects on their cue times, then -14 LUFS and true peak -1.5 dB |

Call the drawing functions once per frame at 30 fps, animating their numbers over time. The example renders 474 frames in about 40 seconds with four processes (split the frame range), then:

```
ffmpeg -framerate 30 -i frames/%04d.png -i /tmp/dd-mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest preview.mp4
```

A screen recording is read frame by frame with ffmpeg and passed to `desktop()` as the screen.
