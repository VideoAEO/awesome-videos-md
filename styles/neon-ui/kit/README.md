# Kit

| File | What it is |
|------|------------|
| `neon.py` | Draws the style in code with Pillow and NumPy: `stage` (near-black with one pool of accent light and grain), `add_glow`, `light_ring`, `glow_card` (dark card with a rim bright at the top), `perspective` (3D tilt), `place` (paste with rim glow), `pill_button`, `cursor`, `words` (one line, accent words, word-by-word reveal), `vignette`. Set the brand colour with `Palette("#hex")` |
| `storyboard.py` | Draws the four sample shots in `../examples/storyboard.jpg` at 1920x1080. Run `python3 storyboard.py out/`. Replace `fake_screen()` with the person's screenshot |
| `inspiration-1.mp4`, `inspiration-2.mp4` | The inspiration videos, kept beside the code so the build can be compared with them frame by frame. Copy their look, never their brands, screens, words, footage or sounds |

For the final video, call the same functions once per frame at 30 fps and animate their numbers (reveal, scale, tilt, cursor position, glow strength) over time.
