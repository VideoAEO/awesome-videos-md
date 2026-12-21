# Kit

| File | What it is |
|------|------------|
| `frost.py` | Python drawing kit: gradient stages (`stage()`), frosted glass windows that blur the stage behind them (`frosted_card()`), soft glossy icon stand-ins (`blob()`), sub-pixel `place()` for floats and push-ins. `python3 frost.py out/` renders a 3 second demo (aqua shifting to lime behind a floating glass document). Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
