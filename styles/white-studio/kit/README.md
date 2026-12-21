# Kit

The code that drew and rendered the example in `../examples/preview.mp4`. Start from it rather than writing a renderer from scratch.

| File | What it is |
|------|------------|
| `ws.py` | The drawing kit: fit a 2752x1536 still or clip to 1920x1080, slow camera push (one smooth affine per frame), the typed lines with caret and soft shadow, words *behind* the person (studio, then words, then the person cut out on top), the centred closing line, the made-up wordmark, and the shop page mapped onto the laptop screen in perspective |
| `render.py` | Renders every frame of the example at 24 fps: `python3 render.py out/ [start end]` (run four ranges in parallel). Scene times are at the top |
| `storyboard.py` | Draws the storyboard sheet from the OpenArt stills |
| `matte.py` | Cuts the person out of every frame of the wide clip with `rembg` (model `isnet-general-use`) |
| `fixmatte.py` | Cleans those mattes: keeps the person only, and adds the laptop lid as a solid shape (it is close to the studio grey, so the matting model only half finds it, and letters would show through it) |
| `track.py` | Finds the laptop's blank white screen in every frame of the over-the-shoulder clip and smooths its four corners over time; writes `quads.json` |
| `quads.json` | The tracked screen corners for the example's clip |
| `studio.py` | The first, simpler type-layer demo: `python3 studio.py out/ [background.jpg]` renders 3 seconds on a plain studio grey |

Setup: `pip install pillow numpy rembg onnxruntime opencv-python-headless`, the Inter font, ffmpeg. Set `WS_OBJ` to the folder with the stills. Paths for the extracted clip frames (`/tmp/ws/...`) are at the top of `render.py`; change them for your own run.

The generated clips from Veo carry a 4 px black bar at the top and bottom: every camera push starts at 1.02 so they never show.
