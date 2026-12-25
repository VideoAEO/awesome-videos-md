# Kit

One page draws every scene on a 1920x1080 canvas. `draw(scene, frame)` paints that frame exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `pl.js` | All seven scenes, the chart parts, the strips, the wall and the board. Colours are at the top; words, numbers and timings are in each scene |
| `index.html` | The page that loads it |
| `cap.py` | Films scenes: `python3 cap.py face out stat` (or `stat:20,60` for two frames) |
| `assemble.sh` | Makes the loops and joins the scenes: `bash assemble.sh out film` |
| `wall.png` | The powder blue plaster, made in code |
| `photo-39.jpg` | "Light trails near Paris", Wikimedia Commons, public domain (CC0) |
| `*.ttf` | Overpass, Source Serif 4 and Montserrat (Open Font License) |

Put your presenter footage in `face/` as frames at 25 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`need` in `pl.js` stops at frame 375 (15 seconds). Raise that number to match your footage.

Scenes: open 5.6 s, wall 5, board 4.8, stat 4.9, lines 5, columns 4, close 2.6.
