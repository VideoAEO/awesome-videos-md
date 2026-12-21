# Kit

The code that drew `../examples/preview.mp4`. Each move is an HTML page rendered frame by frame in headless Chrome.

| File | What it is |
|------|------------|
| `rdp.js` | The scenes: grey poster and black page, red circle and block, print labels, barcode and code blocks, huge blurred word, dim-then-lit word stacks, and the three moving transitions (scroll up, zoom through the words, side slide). Timings sit in a `T` block at the top of each scene |
| `common.js` | Easing helpers |
| `page.tpl` | The page each move renders in (720x1280). Replace `__M__` with a scene name (`circle`, `block`, `zoom`, `plinth`, `slide`, `ghost`, `end`) and save it as `<scene>.html` |
| `capture.py` | `python3 capture.py <scene> <seconds> <outdir>` renders 30 fps PNG frames (needs Playwright and Chrome) |

Put the Inter Tight font file beside the pages as `InterTight.ttf`, and the cut-out subjects (transparent PNGs, black and white) in `subjects/`. Then join the frames with ffmpeg.
