# Kit

| File | What it is |
|------|------------|
| `eclipse.py` | Python drawing kit for the style's signature move. `python3 eclipse.py out/` renders a 3 second demo as PNG frames; join them with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |
| `scene.html` | The scene that made `../examples/preview.mp4`: one canvas page with `render(t)` (t in seconds) that draws every moment of the example. Open it in Chrome and call `render(5)` in the console, or render frames with headless Chrome at 30 fps. Change the words in `TXT` and the timings in `T` per video |
| `outfit.woff2`, `outfit.css` | Outfit Regular (SIL Open Font License), used by `scene.html` |

Needs Python 3 with Pillow and NumPy. Words, UI and cards are best built in HTML and CSS and composited as transparent layers (see `VIDEO.md`, "Build steps").
