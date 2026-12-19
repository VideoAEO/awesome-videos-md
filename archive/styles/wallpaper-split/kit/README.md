# Kit

Working code for every part of Wallpaper Split. Pillow and NumPy only (`pip install pillow numpy`), plus ffmpeg and the Inter font. Tuned at 1920x1080; every size scales with the frame height.

| File | What it is |
|------|------------|
| `wallsplit.py` | Draws the style's parts: `wallpaper` (the glossy gradient in code, colours measured from the reference frames), `layout_boxes` (where the card, face and screen sit in the `split`, `white`, `screen`, `face` and `noface` layouts, for 16:9 and 9:16), `lerp_boxes` (the 0.4 s layout move), `compose` (one finished frame), `icon_tile` (white tile, grey outline, black glyph: ring, orb, cube, spark, play, chat, plus, store, doc), `icon_row_card` (icons popping in one by one, then flying into a stack with the title), `table` (the comparison table with ticks and crosses popping in column by column), `branches` (thin curved or dashed lines growing from one point to several), `sketch` (browser, phone, laptop and box wireframes drawing on), `pop_scale` and `ease`, `presenter_placeholder` (a stand-in for the HeyGen face in storyboards). Run it on its own for a smoke test that writes six frames to `/tmp/ws-*.png` |
| `demo.py` | A 10 second motion test at 30 fps that drives `wallsplit.py` over time: face full frame, the move into the split, four icons popping in and flying into a title, the move to a white slide with the corner card, the table build, branching lines, the move to a screen. Copy its timeline pattern for a real video. `python3 demo.py frames /tmp/ws-frames` (add a width such as `960` for a quick look, and `--face DIR` for real HeyGen frames) or `python3 demo.py still 3.1 out.png` |
| `mix.py` | Voice to -16 LUFS, the style's effects from `../sounds/` placed on a cue list at their levels, optional music 26 LU under, then -14 LUFS and true peak -1.5 dB. `python3 mix.py voice.wav cues.json mix.wav [--music]` |

Things the kit already takes care of:

- Text that holds still is drawn at whole-pixel positions, so it is pixel-identical frame to frame (checked: settled frames 0.4 s apart differ by 0).
- Anything that scales (icon pops, the stack, ticks) is drawn once at 3x and resized per frame, and lines are drawn at 3x and scaled down, so edges stay smooth while they move.
- The wallpaper is drawn once per video and reused.

`demo.py` renders 300 frames at 1280x720 in about 40 seconds on one core. Split the frame range across processes for a full video, then:

```
ffmpeg -framerate 30 -i frames/%04d.png -i mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest video.mp4
```

Screen recordings are read frame by frame with ffmpeg and passed to `compose(..., screen=frame)`; HeyGen face renders the same way with `face=frame`.
