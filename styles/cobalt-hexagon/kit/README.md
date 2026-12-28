# Kit

All the scenes are drawn on one HTML canvas. Each scene draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `paper.py` | Makes the four paper sheets and the blurred picture behind the quote. Run it once first: `python3 paper.py` |
| `ch.js` | The colours, paper, hexagons, outlines, lines, dots and type |
| `scenes.js` | One function per move: `tag`, `chart`, `network`, `list`, `quote`, `snap`, and the end card `close`. Names, words and figures are inside each one |
| `cap.py` | Films the scenes: `python3 cap.py frames` for all, or `python3 cap.py frames chart` for one. Set `CHROME` if Chrome is not at `/usr/bin/google-chrome` |
| `assemble.py` | Makes the loops and joins the scenes: `python3 assemble.py frames film` |
| `fonts/` | Inter Tight, Nunito Sans, Outfit and Newsreader (Open Font License, texts in `OFL-*.txt`) |

`tag` and `quote` show the presenter. Put your footage in `face/` as frames at 30 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf "fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -q:v 2 face/%04d.jpg
```

`tag` uses frames 1 to 132 and `quote` uses frames 136 to 270, so you need 9 seconds. To use more, change 135 and 269 in `scenes.js`.
