# Kit

| File | What it is |
|------|------------|
| `daylight.py` | Draws one frame of the style with Pillow and NumPy: `type_card` (off-white page, words revealed one at a time, optional typing caret), `wallpaper_code` (free fallback wallpaper), `desktop` (a screenshot as a window with a soft shadow on the wallpaper), `camera` (push in on a point), `cursor`, `status_pill` ("Working..." / "Done"), `dock` (frosted tray of app tiles, one lifting out), `ease` / `ease_out`. Run it on its own for a smoke test that writes five frames to `/tmp` |
| `inspiration.mp4` | The inspiration video this style was drawn from, kept beside the code so the build can be compared with it frame by frame. Copy its look, never its brand, words, screens or sounds |

Call the functions once per frame at 30 fps, animating their numbers over time (words shown, cursor position, zoom and focus, remove_t). A screen recording is read frame by frame with ffmpeg and passed to `desktop()` as the screen.
