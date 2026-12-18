# Kit

| File | What it is |
|------|------------|
| `sky.py` | Python drawing kit: the near-white stage with its sky-blue wash, feature lines with blue gradient words that fade and rise word by word, and a hero object gliding up with a soft shadow. `python3 sky.py out/ [product.png]` renders a 3 second demo; join the frames with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4`. Adapt it per video |

The inspiration video is in `../examples/preview.mp4`: compare your frames with it side by side. Copy its look, never it.
