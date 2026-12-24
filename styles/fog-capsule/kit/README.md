# Kit

| File | What it is |
|------|------------|
| `scene.html` | The whole film as one web page. `render(t)` draws the frame at time `t`. Words, bands, cards, tickets, the panel art and the mark (`PICK`) are near the top; timings are inside `render` |
| `common.js` | Easing helpers |
| `shot.py` | Films frames in headless Chrome |
| `lens.py` | Adds the coloured edge. Times where it is on are in `on` |
| `assemble.py` | Joins the frames into the film, and cuts the loops, stills and card files. Times are at the top |
| `fonts/` | DM Sans (Open Font License) |

```
# a quick look at a few moments, in seconds
python3 shot.py look 3.2,10.1,16.3,21.6,29.9,34.4

# the whole film: 1158 frames at 1920x1080
python3 shot.py raw range 0 1158
python3 lens.py raw fr 0 1158
python3 assemble.py fr out    # the film is out/analysis/hero.mp4
```

Run the commands from inside `kit/`. To go faster, split the frame range over several terminals. Set `CHROME=/path/to/chrome` if Chrome is not found. Open `scene.html?play` in Chrome to watch it live, without the edge.

For another frame size, change the page size in `shot.py`, `W,H` in `lens.py`, and re-lay the scenes: positions in `scene.html` are for 1280x720.
