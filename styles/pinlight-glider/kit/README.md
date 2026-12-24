# Kit

The whole film is one web page that draws any exact moment with `render(t)`, at 1920x1080.

| File | What it is |
|------|------------|
| `engine.js` | Shared parts: colours, the beat length `B`, soft light, glow, type that clears from a blur, light trails, the folded paper dart, motion blur, grain |
| `scenes.js` | The eight scenes, `open` to `close`. Every word is in `COPY` at the top, every length in `DUR` |
| `icons.js` | Icon outlines from Lucide (ISC licence, see `LICENSE-lucide.txt`) |
| `film.html` | The page that loads them. Needs `fonts/figtree.woff2` beside it |
| `render.py` | Saves frames as JPEG, with four browsers side by side |
| `sheet.py` | A contact sheet of a folder of frames, for the storyboard |
| `assemble.py` | Joins the frames with the music, and cuts a loop per scene |
| `fonts/` | Figtree, with its Open Font License |

```
pip install playwright pillow && playwright install chromium
python3 render.py check 1.2,5.8,9.4,13.3,18.5,24.6,30.6,34.6     # a quick look at eight moments
python3 sheet.py check check.jpg 4
python3 render.py frames all 1074
python3 assemble.py frames ../sounds/music.ogg out
```

`render.py` uses the browser that `playwright install chromium` downloads. To use another one, set the `CHROME` variable to its path.
