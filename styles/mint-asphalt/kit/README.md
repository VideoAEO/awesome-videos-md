# Kit

One page draws every scene on a 1920x1080 canvas. `draw(scene, frame)` paints that frame exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `ma.js` | All seven scenes, the street, the cook, the cart, the truck, the bar, the slate pages and the pen numbers. Colours are at the top; words, numbers and timings are in each scene |
| `index.html` | The page that loads it |
| `cap.py` | Films scenes: `python3 cap.py face out swap` (or `swap:20,60` for two frames) |
| `assemble.sh` | Makes the loops and joins the scenes: `bash assemble.sh out film` |
| `RHD.ttf` | Red Hat Display (Open Font License) |

Put your presenter footage in `face/` as frames at 25 fps first:

```
mkdir -p face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 face/%04d.jpg
```

`need` in `ma.js` stops at frame 325 (13 seconds). Raise that number to match your footage.

Scenes: host 5.6 s, reveal 5.7, swap 4.5, count 5.6, under 6.9, docket 6, close 5.8.
