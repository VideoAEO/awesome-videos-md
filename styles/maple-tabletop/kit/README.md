# Kit

Every scene is worked out from the time alone, so each render comes out the same. 1 Blender unit is 100 px of a 1920x1080 frame.

| File | What it is |
|------|------------|
| `mt.py` | The table, light, camera, paper, coins, candle, pens, and `run()`, which draws only the parts of the frame that change |
| `ink.py`, `glyphs.json` | Marker lettering: Patrick Hand SC as pen strokes, drawn in writing order. `trace_font.py` made the strokes |
| `wood.py`, `wood.jpg` | The maple table picture, drawn in code |
| `coins.py`, `marker.py`, `doc.py`, `dial.py` | One table scene each. Words, places and times are near the top |
| `desk.py`, `board.py`, `photo.py` | The desk edge with its props, the chalkboard, and the candle photo |
| `flat.py` | Puts the presenter behind the desk or beside the board, draws the chalk, and makes the end card |
| `fixcoins.py` | Evens out a faint edge round the candle's shadow in `coins.py` |
| `all.sh` | Runs everything, then joins the film. Set `PY` to your Blender Python and `O` to an output folder with your `face/` frames in it |
| `assemble.py` | Makes the loops and joins the scenes: `python3 assemble.py <frames> <out>` |
| `phsc.ttf`, `serif.ttf` | Patrick Hand SC and Source Serif 4 (Open Font License, texts in `OFL-*.txt`) |

Put your presenter footage in `<frames>/face/` first:

```
mkdir -p frames/face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:1080 frames/face/%04d.png
```

Our example uses 7.5 seconds of footage: 4 at the desk and 3.4 beside the board. With less, the last frame is held.

Test one moment at half size before a full render: `SC=.5 SPP=12 python coins.py test 1.5,4.8`
