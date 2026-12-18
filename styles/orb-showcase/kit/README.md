# Kit

| File | What it is |
|------|------------|
| `orb.py` | Draws the style in code with Pillow and NumPy: `stage` (deep stage tinted with the accent, grain), `orb` (giant sphere of light with a bright rim, cut by the frame), `icon_bubble`, `screen_frame` (light-mode screenshot in a thick glowing frame), `perspective` (3D tilt), `place` (paste with rim glow), `url_pill` (the closing address typing in), `words` (one line, accent word, word-by-word reveal), `vignette`. Set the brand colour with `Palette("#hex")` |
| `inspiration.mp4` | The inspiration video, kept beside the code so the build can be compared with it frame by frame. Copy its look, never its brand, screens, words, footage or sounds |

For the final video, call the functions once per frame at 30 fps and animate their numbers (orb centre and radius, bubble scale, screen tilt and position, word and URL reveal) over time.
