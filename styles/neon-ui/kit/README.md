# Kit

| File | What it is |
|------|------------|
| `neon.py` | Draws the style in code with Pillow and NumPy: `stage` (near-black with one pool of accent light and grain), `add_glow`, `light_ring`, `glow_card` (dark card with a rim bright at the top), `pixel_reveal` (the glowing block build-in), `place` (paste with rim glow), `pill_button`, `cursor`, `words` (one line, accent words, word-by-word reveal), `vignette`. Set the brand colour with `Palette("#hex")` |
| `storyboard.py` | Draws the four sample shots in `../examples/storyboard.jpg` at 1920x1080. Run `python3 storyboard.py out/`. Replace `fake_screen()` with the person's screenshot |
| `inspiration.mp4` | The inspiration video, kept beside the code so the build can be compared with it frame by frame. Copy its look, never its brand, screens, words, footage or sounds |

For the final video, call the same functions once per frame at 30 fps and animate their numbers (word reveal, block reveal, page scroll, cursor position, glow strength) over time.
